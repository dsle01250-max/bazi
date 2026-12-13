"""TX008. Test the scope of historical terms, not the truth of a prediction."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

from 三线交叉复核_codex import ROOT, HERE, BRANCHES as B, read_sources, require
from 三线交叉_TX004_codex import read_blob
from 三线交叉_TX007_codex import line, one

DIR = HERE / "TX008"
STAGES = ("长生", "沐浴", "冠带", "建禄", "帝旺", "衰", "病", "死", "墓", "绝", "胎", "养")


def load():
    raw = (DIR / "sources.json").read_bytes()
    m = json.loads(raw)
    s, blobs = read_sources(ROOT, m["pins"])
    tx = m["pins"]["TX"]
    for k, path in tx["files"].items():
        if path.endswith(".txt"):
            s[k] = read_blob(tx["commit"], path).decode("utf-8-sig")
        if path.endswith(".jpg"):
            require(sha256(read_blob(tx["commit"], path)).hexdigest() ==
                    s["previous"]["provenance"]["crops"][k], "旧图 " + k)
    for k, windows in m["windows"].items():
        for n, *texts in windows:
            require(all(t in line(s, k, n) for t in texts), f"{k}:{n}")
    for k in "AB":
        require(m["pdfs"][k] == s["book7"]["pdfs"][k], "旧版变动")
    crops = {k: sha256((DIR / "witness" / (k + ".jpg")).read_bytes()).hexdigest()
             for k in m["crop_page_long_px_x_y_w_h"]}
    return m, s, dict(manifest=sha256(raw).hexdigest(), blobs=blobs, crops=crops,
                      commits={k: v["commit"] for k, v in m["pins"].items()})


def fire(m, s):
    a = m["tables"]["A33"]
    require(a == m["tables"]["B15"], "两影本火表不一")
    table = {}
    for stem in "丙丁":
        seq = a[stem]
        require(len(seq) == len(B) and set(seq) == set(B), "火表支位")
        table[stem] = dict(zip(seq, STAGES, strict=True))
    ir = [r for r in s["ir138"]["stem_rows"] if r["stem"] == "丁"]
    require(len(ir) == 1, "IR138 丁")
    # Only compare the three positions that IR actually provides. The 12 states
    # come from the images, not from filling in the gaps of a three-point series.
    for stem, kind in (("丁", "yin_yang"), ("丙", "element_forward")):
        require(a[stem][::4] == ir[0][kind]["prediction"], "IR138 生旺墓接口")
    months = re.findall(r"(.)月火(?:入|怀)?([死墓绝胎])", line(s, "y75", 33))
    require("".join(k for k, v in months) == "酉戌亥子", "月例")
    labels = "".join(v for k, v in months)
    require(set(m["month_labels"]) == {"A70", "B45+B46", "S113"}
            and set(m["month_labels"].values()) == {labels}, "兄弟月例异读")
    example = one(r"(.)时乃火之分野，(.)火(..)之乡，.*?若生于(.+?)时，则是(..)分野，(..)之地",
                  line(s, "y75", 27))
    require(set(m["hour_readings"]) == {"A68", "B44", "S111"}
            and all(tuple(r) == example for r in m["hour_readings"].values()), "六庚时例异读")
    h, named, stage, group, sector, phrase = example
    candidates = {}
    for stem, t in table.items():
        candidates[stem] = dict(months={b: t[b] for b, v in months},
                                month_match=all(t[b] == v for b, v in months),
                                noon=t[h], noon_stage_match=t[h] == stage,
                                hours={b: t[b] for b in group},
                                literal_matches=[b for b in group if t[b] == phrase[-1]])
    return dict(month_text=dict(months), hour_text=list(example), named_stem=named,
                candidates=candidates, ir_projections={k: v[::4] for k, v in a.items()})


def expand(groups):
    pairs = [(b, e) for group, e in groups for b in group]
    require(len(pairs) == len(B) and set(dict(pairs)) == set(B), "分区重缺")
    return dict(pairs)


def maps(s):
    az = line(s, "y6", 5)
    directions = re.findall(r"(..)([木火金水])(?:属|主)[东南西北]方「(...)之位", az)
    require(len(directions) == 4, "四方")
    by_sector = expand([(group, elem) for stems, elem, group in directions])
    ordinary = expand(re.findall(r"([子丑寅卯辰巳午未申酉戌亥]+)属(.)",
                                 line(s, "y6", 7).split("支元")[1].split("，其理")[0]))
    # GZ875's element names the original triad, NOT the opposite sector.
    gz = s["g875"]["rows"]
    opposite = {r["stems"]: "".join(r["byOpp"]) for r in gz}
    require(len(gz) == 4 and opposite == {k: group for k, e, group in directions}, "GZ875 四方")
    triad = expand([(r["sheng"] + r["wang"] + r["mu"], r["element"]) for r in gz])
    return {"方位": by_sector, "支元": ordinary, "三合": triad}


def run(m, s, provenance):
    contrast = fire(m, s)
    noon, _, _, group, expected, _ = contrast["hour_text"]
    shen = one(r"(.)时乃金之分野", line(s, "y75", 39))
    positions = maps(s)
    sector_tests = {}
    for name, mapping in positions.items():
        picked = "".join(mapping[h] for h in group)
        sector_tests[name] = dict(group=picked, both_and_only=set(picked) == set(expected),
                                  noon=mapping[noon], shen=mapping[shen],
                                  extra="".join(h for h in B if mapping[h] in expected and h not in group))
    raw = s["previous"]["six_yi"]
    printed = one(r"若生(.+?)时，为子息极少", line(s, "sf", 63))
    require(printed == m["s113_few"] == raw["shenfeng_few"], "神峰时例异读")
    seen = {r["branch"]: r for r in raw["explicit"]}
    require("".join(b for b in seen if seen[b]["example"] == "少") ==
            one(r"若生在(.+?)时为子息少断", line(s, "y75", 39)), "旧例分组")
    # Query all twelve addresses for ambiguous labels; never extrapolate 多/少.
    geng = {field[-1]: field[:-1].removesuffix("在").replace("庚金生", "长生")
            for field in line(s, "y16", 13).rstrip("。").split("，")}
    require(set(geng) == set(B) and all(geng[h] == r["stage"] for h, r in seen.items()),
            "庚金原表")
    rows = {h: dict(stage=geng[h], positions={k: a[h] for k, a in positions.items()},
                    yuan=seen[h]["example"] if h in seen else None, sf_few=h in printed)
            for h in B}
    conflicts = raw["conflicts"]
    require(set(conflicts) == {h for h, r in seen.items()
                              if r["general_many"] and r["example"] == "少"}, "旧冲突")
    same_sector = {}
    for name, t in positions.items():
        same_sector[name] = sorted({t[h] for h in seen if seen[h]["example"] == "少"}
                                   & {t[h] for h in seen if seen[h]["example"] == "多"})
    return dict(provenance=provenance, fire=contrast, addressing=sector_tests,
                geng=rows, split_within_yi=same_sector,
                sf_additional=[h for h in printed if h not in seen],
                fire_coverage={k: "".join(h for h in B if a[h] == "火") for k, a in positions.items()},
                conflicts=conflicts)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--check", action="store_true")
    cli.add_argument("--pdfs", nargs=3, type=Path, metavar=("A", "B", "S"))
    args = cli.parse_args()
    m, s, provenance = load()
    if args.pdfs:
        for k, path in zip("ABS", args.pdfs, strict=True):
            spec, data = m["pdfs"][k], path.read_bytes()
            require(len(data) == spec["bytes"] and sha256(data).hexdigest() == spec["sha256"], k)
    result = run(m, s, provenance)
    if args.check:
        require(json.loads((DIR / "actual.json").read_bytes()) == result, "TX008 result changed")
        print("TX008 PASS; full PDFs:", "A+B+S" if args.pdfs else "NOT RUN")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
