"""TX004: compare manual readings with frozen data. Never infer a reading from a model."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from 三线交叉复核_codex import ROOT, HERE, BRANCHES, require, index, read_sources

FOLDER = HERE / "TX004"
STEMS = "甲乙丙丁戊己庚辛壬癸"
LODGES = "寅辰巳未巳未申戌亥丑"
DAYS = ["乙卯", "丁卯", "己卯", "辛卯", "癸卯"]


def read_blob(commit, path):
    return subprocess.check_output(["git", "-C", str(ROOT), "cat-file", "blob",
                                    commit + ":" + path])


def load():
    raw = (FOLDER / "sources.json").read_bytes()
    m = json.loads(raw)
    pins = json.loads(read_blob(m["parent"], "研究整理/三线交叉_codex/sources.json"))["pins"]
    for line, keys in (("GZ", ["GZ608", "GZ609"]), ("IR", ["IR089"]), ("SJ", ["v03-g"])):
        files = pins[line]["files"]
        pins[line]["files"] = {key: files[key] for key in keys}
    s, blobs = read_sources(ROOT, pins)
    for key, path in m["extra_files"].items():
        source = pins["GZ" if key.startswith("gz") else "SJ"]["commit"]
        b = read_blob(source, path)
        blobs[key] = subprocess.check_output(["git", "hash-object", "--stdin"], input=b).decode().strip()
        s[key] = b.decode("utf-8-sig")
    crops = {k: sha256((FOLDER / "witness" / (k + ".jpg")).read_bytes()).hexdigest()
             for k in m["harvard"]["crop_page_x_y_w_h"]}
    provenance = dict(manifest_sha256=sha256(raw).hexdigest(), crops_sha256=crops, blobs=blobs,
                      commits={k: v["commit"] for k, v in pins.items()})
    return m, s, provenance


def rotate(branch, k):
    return BRANCHES[(BRANCHES.index(branch) + k) % 12]


def lessons(day, k):
    stem, branch = day
    a = rotate(LODGES[STEMS.index(stem)], k)
    b = rotate(branch, k)
    return [stem+a, a+rotate(a, k), branch+b, b+rotate(b, k)]


def printed_lesson(s, line, phrase, day, general, hour, k):
    lines = s.splitlines()
    require(phrase in lines[line-1], f"例句 {line}")
    rows = [x.replace(" ", "") for x in lines[line:line+20] if x.strip()]
    # A four-character general line (元白常空) can precede the branch-only row.
    pairs = [(a, b) for a, b in zip(rows, rows[1:])
             if len(a) == len(b) == 4 and b[-1] == day[0] and set(a+b[:3]) <= set(BRANCHES)]
    require(len(pairs) == 1, f"四课行不唯一 {line}")
    upper, lower = pairs[0]
    four = list(reversed([a+b for a, b in zip(lower, upper, strict=True)]))
    require(rotate(hour, k) == general and four == lessons(day, k), f"原图四课 {line}")
    chain = "".join(r[0] for r in rows[:3])
    require(chain[0] in upper and all(rotate(a, k) == b for a, b in zip(chain, chain[1:])),
            f"传序 {line}")
    return dict(day=day, line=line, general=general, hour=hour, shift=k, lessons=four, chain=chain)


def book_examples(s):
    require("大吉臨卯，下克上為用" in s["v03-g"], "SJ p094")
    require("不发用而临支上者亦是。四仲时占更的" in s["dq10"].splitlines()[82], "订讹")
    require("乙卯日干上寅" in s["dq12"].splitlines()[386], "毕法赋")
    nine = printed_lesson(s["dq10"], 59, "二月将乙卯日子时", "乙卯", "戌", "子", 10)
    nine["general_basis"] = "据二月将名义换算，位移另由图核"
    bi = printed_lesson(s["dq7"], 365, "乙卯日寅时子将", "乙卯", "子", "寅", 10)
    deep = printed_lesson(s["dq7"], 257, "丁卯日丑时亥将", "丁卯", "亥", "丑", 10)
    require(nine["lessons"] == bi["lessons"] and nine["chain"] != bi["chain"], "同四课反例")
    return dict(九丑=nine, 比用=bi, 涉害=deep, SJ_p094_initial_only="丑")


def raw_row(source, name, row):
    # Parse only the literal string array. Never execute material from a source branch.
    a = re.search(r"const\s+" + name + r"\s*=\s*\[(.*?)\]", source, re.S)
    require(a is not None, name)
    rows = json.loads("[" + a[1].rstrip().rstrip(",") + "]")
    require(len(rows) == 10 and len(rows[row].split()) == 12, name)
    return rows[row].split()


def compare(m, s):
    require("亥酉末" in s["gz285"], "异读")
    raw = {"丁卯": raw_row(s["gz280"], "raw", 3),
           "乙卯": raw_row(s["gz284"], "raw2", 1)}
    gz = index(s["GZ609"]["rows"], lambda r: (r["day"], r["k"]))
    old = index(s["GZ608"]["results"], lambda r: (r["day"], r["k"]))
    ir = index(s["IR089"]["compactRows"], lambda r: tuple(r[:2]))
    readings = index([dict(zip(m["columns"], row, strict=True)) for row in m["readings"]],
                     lambda r: (r["day"], (1-r["ju"]) % 12))
    require(set(readings) == {(day, 10) for day in DAYS} | {("乙卯", 7)}, "核影地址")
    roster = set(m["harvard"]["ten_days"].split())
    require(len(roster) == 10 and {x[:1] for x in roster} == set("乙戊己辛壬"), "十日")
    results, gaps, conflicts = [], [], []
    for day, k in [(d, 10) for d in DAYS] + [("乙卯", 7)]:
        r, g = readings[day, k], gz[day, k]
        four = lessons(day, k)
        require(four[0][1] == g["up"] and g["status"] != "OCR", "干上/来源")
        candidates = [[x[n] for n in ("g", "u", "ex", "inc", "rank")] for x in g["c"]]
        require(all(four[x["i"]] == x["g"] + x["u"] for x in g["c"]), "候选课位")
        table = r["harvard_reading"]
        require(table == g["table"], f"{day} {k} 底本与 GZ609 不合")
        entry = raw[day][r["ju"]-1] if day in raw else None
        if entry:
            require(entry.replace("戍", "戌") == table, "旧录与选读")
        predictions = ir[day, k][2:5]
        require([p[0] for p in predictions[:2]] == [g["a"]["winner"], g["z"]["winner"]], "两端点")
        chains = {u: u+rotate(u, k)+rotate(u, 2*k) for _, u, *_ in candidates}
        require(all(x in chains.values() for x in [table, *predictions]), "初传外另有差异")
        if r["tan_page"] is not None:
            require(old[day, k]["expect"] == r["tan_main"], "探原大字")
            require({r["tan_main"], r["tan_rejected"]} == set(chains.values()), "异说配对")
            if r["tan_note_first"] != r["tan_main"][0]:
                conflicts.append(dict(day=day, k=k, main=r["tan_main"], note=r["tan_note_first"],
                                      note_in_candidates=r["tan_note_first"] in chains))
        if k == 10:
            # Deliberately narrow countermodel, not an interpretation of all 九丑 rules.
            guess = chains["丑"] if day in roster else predictions[0]
            if guess != table:
                gaps.append(dict(day=day, predicted=guess, seen=table))
        results.append(dict(day=day, shift=k, four_lower_upper=four, candidates=candidates,
                            chains=chains, table=table, raw_280_284=entry, label=r["harvard_name"],
                            ten_day=day in roster, strict_inclusive_rank=predictions,
                            tan_main=r["tan_main"], tan_rejected=r["tan_rejected"]))
    require(all(r["candidates"] == results[0]["candidates"] for r in results[:5]), "五卯局部字段")
    ding, ji = results[1:3]
    upper = lambda r: "".join(x[1] for x in r["four_lower_upper"])
    require(upper(ding) == upper(ji) and ding["table"] != ji["table"], "丁己对照")
    return dict(rows=results, candidate_fields=["lower", "upper", "exclusive", "inclusive", "rank"],
                ding_ji_upper=upper(ding), ten_day_else_depth_misses=gaps,
                tan_internal_conflicts=conflicts, daquan=book_examples(s))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--pdf", type=Path, help="另核仓外哈佛本第十二册完整文件")
    args = parser.parse_args()
    m, s, provenance = load()
    if args.pdf:
        require(args.pdf.stat().st_size == m["harvard"]["bytes"] and
                sha256(args.pdf.read_bytes()).hexdigest() == m["harvard"]["sha256"], "PDF 哈希")
    result = {**provenance, **compare(m, s)}
    if args.check:
        require(result == json.loads((FOLDER / "actual.json").read_bytes()), "保存结果不符")
        print("TX004 PASS: 6 table entries, 3 diagrams; PDF", "verified" if args.pdf else "not supplied")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
