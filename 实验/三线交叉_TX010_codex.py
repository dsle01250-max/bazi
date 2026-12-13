"""TX010. Compare typed inputs, not fortunes. Do not infer an observed seat from rulership."""
import argparse
from hashlib import sha256
import json
import re

from 三线交叉复核_codex import BRANCHES as B, ROOT, HERE, read_sources, require
from 三线交叉_TX004_codex import read_blob
from 三线交叉_TX007_codex import hour

DIR = HERE / "TX010"


def read():
    raw = (DIR / "sources.json").read_bytes()
    m = json.loads(raw)
    s, blobs = read_sources(ROOT, m["pins"])
    tx = m["pins"]["TX"]
    for key, name in tx["files"].items():
        if name.endswith(".txt"):
            s[key] = read_blob(tx["commit"], name).decode("utf-8-sig")
    for key, windows in m["windows"].items():
        for n, anchor in windows:
            require(anchor in s[key].splitlines()[n-1], f"{key}:{n}")
    return m, s, blobs, sha256(raw).hexdigest()


def opposite(b):
    return B[(B.index(b) + 6) % 12]


def follow(rulers, address, seats, branches):
    star = rulers[address]
    place = seats.get(star)
    return dict(address=address, star=star, place=place,
                on_four=None if place is None else place in branches)


def wife_cases(rulers, s, m):
    require(rulers["巳"] == "水" and "乙巳日巳乃水垣" in m["readings"]["v4"]["example"], "卷四")
    alt = m["readings"]["v9"]["anchor"]
    anchor, read_star, place = re.search(r"(.)上安命(.)為妻星飛入(.)宫", alt).groups()
    fixed = rulers[opposite(anchor)]
    require(fixed == read_star, "对宫读法不合四库录文，保留异文")
    # The two clauses give a day, not four pillars. False here means no day match.
    days = re.findall(r"如(?:遇)?(..)日则为(实地|虚)", s["x14"].splitlines()[192])
    require(len(days) == 2, "缺换日条件")
    void = dict(re.findall(r"(甲.)旬中无(..)", s["y48"].splitlines()[4]))
    # 癸亥 is the last pair of 甲寅旬, 甲子 the first of the next.
    heads = {"癸亥": "甲寅", "甲子": "甲子"}
    out = []
    for day, phrase in days:
        require(day in ("癸亥", "甲子"), "换日例")
        out.append(dict(day=day, text=phrase, fixed_if_shared=fixed, by_day=rulers[day[1]],
                        hits_day=day[1] == place, in_day_void=place in void[heads[day]]))
    return dict(v4={"乙巳": rulers["巳"]}, v9=dict(anchor=anchor, seat=place, rows=out))


def sj_control(s):
    case, = [r for r in s["sj"]["native_cases"] if r["id"] == "V03-51"]
    require(case["ordinary_passes"] == "寅卯辰" and case["day"] == "乙丑", "三阳例")
    # ch006: use the branch's own element, not regional membership or its planet.
    elements = {"乙": "木", "己": "土", "寅": "木", "卯": "木", "辰": "土"}
    def kin(center):
        shared = {("木", "土"): "妻財", ("土", "木"): "官鬼"}
        a = elements[center]
        return ["兄弟" if elements[b] == a else shared[a, elements[b]]
                for b in case["ordinary_passes"]]
    require(kin("乙") == case["kin_from_yi"] and kin("己") == case["kin_from_ji_negative"],
            "三传关系负控")
    return dict(branches=case["ordinary_passes"], native=kin("乙"), changed_stem_only=kin("己"))


def compare(s, m):
    rulers = dict(zip(B, s["rulers"]["d"], strict=True))
    starts = {r["d"]: r["s"] for r in s["hours"]["fieldRows"] if r["role"] == "midnight"}
    plates = {p["plate"]: p["fields"] for p in s["leaf"]["plates"]}
    tokens = plates["01"]["dateTokens"]
    require(tokens == s["inputs"]["status"]["sourceDate"] == ["庚寅","丙戌月","己巳日","申時"],
            "出生字段")
    year, month, day, time = (v[:2] for v in tokens)
    four = year[1] + month[1] + day[1] + time[0]
    record = m["readings"]["paper"]["recorded"]
    printed = {x["body"]: x["printed"].split("（")[0] for x in s["inputs"]["physical"]}
    require(record == {"金": "天秤", "水": "双女"} and printed["水"] == "室女"
            and printed["金"] == record["金"], "只取录文，室女与双女作同一宫名")
    seat_key = {"双女":"巳", "天秤":"辰"}
    seats = {star:seat_key[sign] for star, sign in record.items()}
    ir_day, = [r for r in s["ir"]["P4071_later_rule_conditional"] if r["role"] == "日"]
    by_day = follow(rulers, day[1], seats, four)
    require([ir_day[k] for k in ("branch","selected","recorded_position")] ==
            [day[1], by_day["star"], record[by_day["star"]]], "IR126")
    require("".join(r["filled"] for r in s["display"]["pillars"]) == "申未戌寅", "IR127 四实")
    rows = []
    for model in ("DAY_LODGE_OPPOSITE", "ASC_DESC"):
        item, = [r for r in s["models"]["rows"] if r["time"] == time[0] and r["model"] == model]
        f = item["fate"]
        other = follow(rulers, opposite(f["branch"]), seats, four)
        rows.append(dict(model=model, fate=f, matches_context=f["conditionalZodiac"]+"宮"
                         in plates["03"]["adjacentLifePalaceContext"], seventh=other,
                         masked=follow(rulers, opposite(f["branch"]), {}, four),
                         same_selector_output=by_day["star"] == other["star"]))

    # A different hour is a symbolic diagnostic only. Do not copy a recorded sky to it.
    times = {}
    for h in (time[0], "辰"):
        when = hour(starts, day, h)
        stem_row = year[0] + month[0] + day[0] + when[0]
        times[h] = dict(derived=when, stems=stem_row, day_ruler=rulers[day[1]],
                        ren_visible="壬" in stem_row, visible_water=[x for x in stem_row if x in "壬癸"])
    return dict(source_date=tokens, four=four, by_day=by_day, masked_day=follow(rulers, day[1], {}, four),
                candidates=rows, time_change=times, native_controls=wife_cases(rulers, s, m),
                sj=sj_control(s))


def run():
    m, s, blobs, digest = read()
    return dict(manifest=digest, blobs=blobs, **compare(s, m))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    result = run()
    if p.parse_args().check:
        require(json.loads((DIR / "actual.json").read_bytes()) == result, "结果不同")
        print("TX010 PASS")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
