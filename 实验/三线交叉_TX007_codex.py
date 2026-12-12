"""TX007: what can be recovered from the selected ruler alone? No chart predictions."""
import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re

from 三线交叉复核_codex import BRANCHES as B, ROOT, require, read_sources
from 三线交叉_TX004_codex import STEMS, read_blob

DIR = ROOT / "研究整理" / "三线交叉_codex" / "TX007"


def load():
    raw = (DIR / "sources.json").read_bytes()
    m = json.loads(raw)
    s, blobs = read_sources(ROOT, m["pins"])
    tx = m["pins"]["TX"]
    for key, name in tx["files"].items():
        s[key] = read_blob(tx["commit"], name).decode("utf-8-sig")
    for key, windows in m["windows"].items():
        for n, *phrases in windows:
            require(all(p in s[key].splitlines()[n-1] for p in phrases), f"{key}:{n}")
    crops = {name: sha256((DIR / "witness" / (name + ".jpg")).read_bytes()).hexdigest()
             for name in m["crop_page_long_px_x_y_w_h"]}
    return m, s, dict(sources_sha256=sha256(raw).hexdigest(), crops=crops, blobs=blobs,
                      commits={k: v["commit"] for k, v in m["pins"].items()})


def line(s, key, n):
    return s[key].splitlines()[n-1]


def one(pattern, text):
    matches = re.findall(pattern, text)
    require(len(matches) == 1, pattern)
    return matches[0]


def hour(starts, day, h):
    d, b = STEMS.index(day[0]), B.index(day[1])
    require(d % 2 == b % 2, "日干支阴阳")
    return STEMS[(starts[d] + B.index(h)) % 10] + h


def selector(s):
    rulers = dict(zip(B, s["rulers"]["d"], strict=True))
    require(all(rulers[b] == r for b, r in zip("子丑寅亥巳申", "土土木木水水", strict=True)),
            "卷一/十三归属")
    examples = []
    for section in ("vol4", "qintang"):
        for row in s["ir"][section]:
            if row["role"] in ("日", "时"):
                r = rulers[row["pillar"][1]]
                require(row["text"] == row["palace"] == r, "IR125")
                examples.append([section, row["role"], row["pillar"], r])
    require(len(examples) == 4, "缺日时")
    fields = s["hours"]["fieldRows"]
    starts = {x["d"]: x["s"] for x in fields if x["role"] == "midnight" and x["h"] == 0}
    require(starts[1] == 2 and starts[3] == 6, "乙庚丙作初、丁壬庚子居")
    require(any(x["role"] == "six jia" and x["d"] == 1 and x["h"] == 8
                and x["H"] == hour(starts, "乙巳", "申") for x in fields), "乙日甲申")
    control = dict(re.findall(r"(.)克(.)", line(s, "y58", 7).split("：")[1]))
    parent = {v: k for k, v in control.items()}
    require(len(parent) == len(control) == 5, "相克环")
    rows = []
    for stem, branch, h in product("乙丁", "巳丑", "巳申"):
        day = stem + branch
        elem = one(stem + "(.)属", line(s, "y6", 5))
        rows.append(dict(day=day, hour=hour(starts, day, h),
                         wife_ruler=rulers[branch], wealth_element=control[elem],
                         child_ruler=rulers[h], male_officer_element=parent[elem]))
    return examples, rows, rulers


def splits(rows, key, value):
    mapping = {}
    for row in rows:
        mapping.setdefault(row[key], set()).add(row[value])
    return {k: sorted(v) for k, v in mapping.items() if len(v) > 1}


def audit_cases(s, readings, rulers):
    # Compare explicit labels only. Unlisted hours are never coded as the opposite.
    stages = {}
    for field in line(s, "y16", 13).rstrip("。").split("，"):
        tag = field[:-1].removesuffix("在").replace("庚金生", "长生")
        stages[field[-1]] = tag
    require(set(stages) == set(B) and len(set(stages.values())) == 12, "庚金十二位")
    common = one(r"宫分若在(.+?)之乡，定其多嗣", line(s, "y75", 27)).split("、")
    more, less = one(r"六乙日(.)时生，当有子息多。.*?若生在(.+?)时为子息少断", line(s, "y75", 39))
    require(set(readings) == {"A", "B"}, "两本")
    for k, a in readings.items():
        require((more, less, common) == (a["yi_many"], a["yi_few"], a["general_many"]),
                k + " 分组异文")
        require([stages[a[f]] for f in ("geng_birth", "geng_bath", "geng_lu")]
                == ["长生", "沐浴", "建禄"], k + " 庚金表异文")
    require(more not in less and stages[more] == "建禄", "六乙正例")
    sf = one(r"若生(.+?)时，为子息极少", line(s, "s134", 63))
    rows = []
    for h in more + less:
        # The identification of 建禄 with 临官 is not needed for the two conflicts.
        in_rule = stages[h] in common or (stages[h] == "建禄" and "临官" in common)
        rows.append(dict(branch=h, ruler=rulers[h], stage=stages[h],
                         example="多" if h == more else "少", general_many=in_rule))
    return dict(explicit=rows, unlisted="".join(b for b in B if b not in more+less),
                conflicts=[r["branch"] for r in rows if r["general_many"] and r["example"] == "少"],
                by_ruler=splits(rows, "ruler", "example"), shenfeng_few=sf,
                added_in_shenfeng="".join(b for b in sf if b not in less))


def addresses(s, readings):
    pairs = re.findall(r"(.)与(.)合", line(s, "y8", 5))
    matches = {frozenset(x) for x in pairs}
    require(len(matches) == 6 and set("".join(map("".join, pairs))) == set(B), "六合")
    day, horse = one(r"如(..)日生.*?申子辰马在(.)", line(s, "y46", 5))
    birth = one(day[0] + "木生(.)", line(s, "y16", 5))
    sound = one(day + "乙巳覆灯(.)", line(s, "w4", 47))
    loc = one(sound + "生(.)", line(s, "y68", 5))
    when, peak = one(r"如(..)时，纳音属金，金旺于(.)", line(s, "y47", 5))
    for k, a in readings.items():
        require((a["day_example"], a["jia_birth"], a["jiazi_peak"]) ==
                (day[0] + "日", birth, peak), k + " 垣城帝座")
    # The horse belongs to the long transcription only, not the two print readings.
    choices = {"day_branch": day[1], "stem_birth": birth, "sound_birth": loc}
    return dict(day=day, horse_in_y46_only=horse, day_sound=sound,
                locations={k: [v, frozenset([v, horse]) in matches] for k, v in choices.items()},
                separate_hour=dict(hour=when, direct=when[1], sound_peak=peak))


def run(m, s, provenance):
    examples, rows, rulers = selector(s)
    return dict(provenance=provenance, ir_day_hour=examples, conditional_inputs=rows,
                ruler_to_wealth=splits(rows, "wife_ruler", "wealth_element"),
                wealth_to_ruler=splits(rows, "wealth_element", "wife_ruler"),
                ruler_to_officer=splits(rows, "child_ruler", "male_officer_element"),
                equal_graph_only=[r["day"] for r in rows if r["hour"][1] == "巳"
                                  and r["wife_ruler"] == r["wealth_element"]],
                six_yi=audit_cases(s, m["readings"], rulers),
                exploratory=addresses(s, m["readings"]),
                sj_excluded=one("妻年立亥，亥上得(..)", line(s, "de", 7)))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--pdf-dir", type=Path, help="nlc0.pdf (A) and nlc1.pdf (B)")
    args = p.parse_args()
    m, s, provenance = load()
    if args.pdf_dir:
        for i, name in enumerate("AB"):
            pdf = (args.pdf_dir / f"nlc{i}.pdf").read_bytes()
            spec = m["pdfs"][name]
            require(len(pdf) == spec["bytes"] and sha256(pdf).hexdigest() == spec["sha256"],
                    "PDF " + name)
    result = run(m, s, provenance)
    if args.check:
        require(result == json.loads((DIR / "actual.json").read_bytes()), "TX007 result changed")
        print("TX007 PASS; full PDF hashes:", "A+B" if args.pdf_dir else "NOT RUN")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
