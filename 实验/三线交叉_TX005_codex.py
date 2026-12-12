"""TX005: matched first transmissions; compare the table, not a reconstruction of it."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from 三线交叉复核_codex import ROOT, BRANCHES as B, index, read_sources, require
from 三线交叉_TX004_codex import read_blob, STEMS, LODGES, lessons, rotate

HERE = Path(__file__).resolve().parents[1] / "研究整理" / "三线交叉_codex" / "TX005"
SHARED = ("丙戊", "丁己")
ELEMENTS = dict(zip(B + STEMS, "水土木木土火火土金金土水木木火火土土金金水水", strict=True))
BEATS = dict(zip("木火土金水", "土金水木火", strict=True))
KNOWN = "丁卯/己卯/3"
DAYS = [STEMS[i % 10] + B[i % 12] for i in range(60)]


def load():
    raw = (HERE / "sources.json").read_bytes()
    m = json.loads(raw)
    prev = json.loads(read_blob(m["parent"], m["original"]))
    pins = json.loads(read_blob(prev["parent"], "研究整理/三线交叉_codex/sources.json"))["pins"]
    for line, fields in (("GZ", "YFG"), ("IR", "I"), ("SJ", "D")):
        pins[line]["files"] = {key: m["files"][key] for key in fields}
    pins["SJ"]["files"]["Bifa"] = m["files"]["Bifa"]
    for part in m["sj"]:
        pins["SJ"]["files"][part] = f"书籍/景祐六壬神定经/十卷影本_codex/逐篇核读/{part}/影本校录.md"
    s, blobs = read_sources(ROOT, pins)
    s["Bifa"] = read_blob(pins["SJ"]["commit"], m["files"]["Bifa"]).decode("utf-8-sig")
    rules = read_blob(pins["SJ"]["commit"], m["files"]["D"]).decode("utf-8-sig")
    require(all(x in rules for x in ("丙戊课巳", "丁己课未", "取课先从下贼呼", "阳日用阳阴用阴")), "起例")
    crops = {key: sha256((HERE / "witness" / (key+".jpg")).read_bytes()).hexdigest()
             for key in ("p33", "p37")}
    meta = dict(manifest=sha256(raw).hexdigest(), pdf_sha256=prev["harvard"]["sha256"], crops=crops,
                commits={k: v["commit"] for k, v in pins.items()}, blobs=blobs)
    return m, s, meta


def depth(g, u, k, direction):
    counts = []
    for j in range(k):
        b = rotate(g, j)
        at = [b] + [x for x, place in zip(STEMS, LODGES) if place == b]
        def beats(x):
            a, z = (x, u) if direction == "下贼" else (u, x)
            return BEATS[ELEMENTS[a]] == ELEMENTS[z]
        counts.append(sum(map(beats, at)))
    return sum(counts[1:]), sum(counts), [1, 0, 2][B.index(g) % 3]


def mechanism(day, k):
    four = lessons(day, k)
    relations = ["贼" if BEATS[ELEMENTS[a]] == ELEMENTS[b] else
                 "克" if BEATS[ELEMENTS[b]] == ELEMENTS[a] else "·" for a, b in four]
    direction = "下贼" if "贼" in relations else "上克" if "克" in relations else ""
    selected = [i for i in range(4) if direction and relations[i] == direction[-1]]
    uppers = "".join(x[1] for x in four)
    pool = "".join(dict.fromkeys(uppers[i] for i in selected))
    yin = STEMS.index(day[0]) % 2
    kept = "".join(u for u in pool if B.index(u) % 2 == yin) or pool
    order = (2, 3, 0, 1) if yin else (0, 1, 2, 3)
    first = "".join(dict.fromkeys(uppers[i] for i in order if uppers[i] in kept))
    scores = []
    if len(kept) > 1 and k not in (0, 6):
        for u in kept:
            g = rotate(u, -k)
            scores.append([g, u, *depth(g, u, k, direction)])
    return dict(upper=uppers, relations="".join(relations), direction=direction,
                slots="".join(str(i+1) for i in selected), pool=pool, parity=yin,
                kept=kept, first=first, depth=scores)


def grid(data):
    key = lambda r: (STEMS[r["d"]] + B[r["b"]], r["k"])
    y = index(data["Y"]["all"], key)
    f = index(data["F"]["rows"], key)
    ir = index(data["I"]["compactRows"], lambda row: tuple(row[:2]))
    gz = index(data["G"]["rows"], lambda r: (r["day"], r["k"]))
    expected = {(STEMS[i % 10] + B[i % 12], k) for i in range(60) for k in range(12)}
    require(set(y) == set(f) == set(ir) == expected, "720 地址")
    require(set(gz) == {a for a in expected if f[a]["kind"] == "涉害"}, "涉害地址")
    for a, row in y.items():
        require(row["j"] == 1 + (-a[1]) % 12, "局序")
        pred = "".join(B[i] for i in f[a]["t"])
        norm = row["raw"].translate(str.maketrans("已戍夘", "巳戌卯"))
        valid = len(norm) == 3 and set(norm) <= set(B)
        status = ("same" if pred == norm else "diff") if valid else "OCR"
        require((row["norm"], row["status"], row["kind"], row["pred"]) ==
                (norm, status, f[a]["kind"], pred), f"旧记录 {a}")
    return y, ir, gz


def side(day, k, initial, tables):
    y, ir, gz = tables
    a = day, k
    r = y[a]
    v = mechanism(day, k)
    if k not in (0, 6) and v["direction"]:
        kind = "涉害" if len(v["kept"]) > 1 else "比用" if len(v["pool"]) > 1 else "贼克"
        require(r["kind"] == kind, f"门类 {a}")
        require(all(p and p[0] in v["kept"] for p in ir[a][2:5]), f"IR 候选 {a}")
        if kind == "涉害":
            ref = [[x[n] for n in ("g", "u", "ex", "inc", "rank")] for x in gz[a]["c"]]
            require(v["depth"] == ref, f"深度 {a}")
        else:
            require(all(p[0] == v["kept"] for p in ir[a][2:5]), f"IR 唯一 {a}")
    return dict(day=day, image=initial, raw=r["raw"], old=r["norm"], status=r["status"],
                kind=r["kind"], ir_first=[p[0] if p else None for p in ir[a][2:5]], **v)


def classify(left, right, k):
    require(left["upper"] == right["upper"] and left["parity"] == right["parity"], "未同寄")
    require(left["relations"][1:] == right["relations"][1:], "非首课改变")
    if k in (0, 6):
        return "伏吟" if k == 0 else "返吟"
    if not left["direction"] or not right["direction"]:
        return "至少一侧无直接克"
    if left["direction"] != right["direction"] or left["pool"] != right["pool"]:
        return "优先方向或候选改变"
    require(all(left[x] == right[x] for x in ("kept", "first", "depth")), "下游字段不合")
    if left["relations"] != right["relations"]:
        return "首课变但候选相同"
    require(left["slots"] == right["slots"], "候选课位")
    return "同条件涉害" if len(left["kept"]) > 1 else "同条件唯一"


def pairs(m, tables):
    readings = index(m["images"], lambda r: r[0])
    days = {s+b for parity, pair in enumerate(SHARED) for s in pair for b in B[parity::2]}
    require(set(readings) == days, "日头覆盖")
    for day, page, text in readings.values():
        require(page and len(text) == 12 and set(text) <= set(B), f"影录 {day}")
    for parity, pair in enumerate(SHARED):
        for b in B[parity::2]:
            for j in range(12):
                k = (-j) % 12
                a, z = [side(stem+b, k, readings[stem+b][2][j], tables) for stem in pair]
                id_ = f"{a['day']}/{z['day']}/{j+1}"
                yield dict(id=id_, shift=k, group=classify(a, z, k),
                           differs=a["image"] != z["image"], ocr="OCR" in (a["status"], z["status"]),
                           left=a, right=z)


def neighboring(y, witnesses, readings, cases):
    # Post-hoc search on old triples only. Do not treat missing text as disagreement.
    hits, rejected, checked, pending = [], [], [], []
    for a, b, i, page_a, page_b, x, z in witnesses:
        require(page_a and page_b and x in set(B) and z in set(B) and x != z, "排除依據")
        for day, initial in ((a, x), (b, z)):
            key = day, (1-i) % 12
            if key in readings:
                require(readings[key]["image"] == initial, "排除窗与影录冲突")
    for a, b in zip(DAYS, DAYS[1:]):
        for j in range(1, 11):
            left, right = [[y[day, (1-i) % 12] for i in range(j, j+3)] for day in (a, b)]
            if any(r["status"] == "OCR" for r in left + right):
                different = next((i for i, (l, r) in enumerate(zip(left, right), start=j)
                                  if "OCR" not in (l["status"], r["status"])
                                  and l["norm"] != r["norm"]), None)
                if different:
                    rejected.append([a, b, j, different])
                else:
                    match = [w[2] for w in witnesses if w[:2] == [a, b] and j <= w[2] < j+3]
                    if match:
                        checked.append([a, b, j, match[0]])
                    else:
                        pending.append([a, b, j])
                continue
            common = [r["norm"] for r in left]
            if common == [r["norm"] for r in right]:
                titles = [[i, cases[a+str(i)]["title"], cases[b+str(i)]["title"]]
                          for i in range(j, j+3) if a+str(i) in cases and b+str(i) in cases]
                distinct = any(x != z for _, x, z in titles)
                same_titles = False if distinct else True if len(titles) == 3 else None
                hits.append(dict(days=[a, b], start=j, triples=common,
                                 titles=titles, same_titles=same_titles,
                                 pred_left=[r["pred"] for r in left],
                                 pred_right=[r["pred"] for r in right]))
    total = (len(DAYS)-1)*10
    return dict(total=total, eligible=total-len(rejected)-len(checked)-len(pending),
                hits=hits, rejected_by_other_ju=rejected, rejected_by_image=checked, pending=pending)


def printed_examples(m, data, y, readings):
    cases = {}
    for day, entries in m["table_by_ju"].items():
        for j, (title, triple) in entries.items():
            k = (1-int(j)) % 12
            r = y[day, k]
            require(r["norm"] == triple and readings[day, k]["image"] == triple[0], day+j)
            require(triple == "".join(rotate(triple[0], i*k) for i in range(3)), "三传位移")
            cases[day+j] = dict(title=title, triple=triple, predicted=r["pred"],
                                 in_four=triple[0] in readings[day, k]["upper"])
    require(all(p in data["v03-e"].splitlines()[4] for p in (
        "六月己卯日未时", "甲戌旬奇在丑，又己日奇在丑", "午己、巳午、寅卯、丑寅",
        "丑天后、子天乙、亥螣蛇")), "三奇影录")
    require("己卯日干上午，第四课发用，初传丁丑加寅，中传丙子，末传乙亥" in
            data["Bifa"].splitlines()[592], "毕法赋")
    k = (B.index("午") - B.index("未")) % 12
    require(lessons("己卯", k) == ["己午","午巳","卯寅","寅丑"], "四课")
    xun = DAYS[DAYS.index("己卯") // 10 * 10]
    stem = {rotate(xun[1], i): s for i, s in enumerate(STEMS)}
    tracks = {}
    for t in ("丑子亥", cases["己卯2"]["triple"]):
        tracks[t] = dict(stems="".join(stem[b] for b in t), sj_first_is_chou=t[0] == "丑")
    return dict(cases=cases, xun=xun, tracks=tracks)


def compare(m, data):
    tables = grid(data)
    rows = list(pairs(m, tables))
    require(len(rows) == 144, "配对数")
    changes = []
    stats = {}
    by_key = {}
    for r in rows:
        tally = stats.setdefault(r["group"], Counter())
        tally["pairs"] += 1
        tally["disagree"] += r["differs"]
        tally["ocr_pairs"] += r["ocr"]
        for side_ in (r["left"], r["right"]):
            by_key[side_["day"], r["shift"]] = side_
            if not side_["old"].startswith(side_["image"]):
                changes.append([r["id"], side_["day"], side_["raw"], side_["image"]])
    require(len(by_key) == 288, "初传地址")
    same = [r for r in rows if r["group"].startswith("同条件")]
    diff = [r["id"] for r in same if r["differs"]]
    sj = {}
    for part, (day, general, hour, phrase, role, recorded) in m["sj"].items():
        require(phrase in data[part] and role in ("下址", "上神"), part)
        k = (B.index(general)-B.index(hour)) % 12
        row = by_key[day, k]
        expected = rotate(recorded, k) if role == "下址" else recorded
        sj[part] = dict(day=day, shift=k, role=role, read=recorded, expected=expected,
                        table=row["image"], matches=expected == row["image"])
    printed = printed_examples(m, data, tables[0], by_key)
    return dict(groups=stats, image_vs_old_initial=changes, strict_disagreements=diff,
                strict_without_ocr=[r["id"] for r in same if not r["ocr"]],
                printed=printed,
                adjacent=neighboring(tables[0], m["exclusion_witness"], by_key, printed["cases"]),
                new_strict=[x for x in diff if x != KNOWN], sj=sj, pairs=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--check", action="store_true")
    cli.add_argument("--pdf", type=Path)
    args = cli.parse_args()
    manifest, sources, provenance = load()
    if args.pdf:
        require(sha256(args.pdf.read_bytes()).hexdigest() == provenance["pdf_sha256"], "母本哈希")
    result = {**provenance, **compare(manifest, sources)}
    if args.check:
        require(json.loads((HERE / "actual.json").read_bytes()) == result, "结果改变")
        print("TX005 PASS: 720 addresses, 144 pairs; PDF", "verified" if args.pdf else "not supplied")
    else:
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
