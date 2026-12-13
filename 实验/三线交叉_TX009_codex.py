"""TX009: printed column readings, calendrical compatibility and directed void lookups."""
import argparse
from hashlib import sha256
from itertools import combinations, permutations
import json
from math import factorial
from pathlib import Path
import re

from 三线交叉复核_codex import BRANCHES as B, HERE, ROOT, read_sources, require
from 三线交叉_TX004_codex import STEMS, read_blob
from 三线交叉_TX007_codex import hour

DIR = HERE / "TX009"
CYCLE = [STEMS[i % 10] + B[i % 12] for i in range(60)]
ROLES = ("年", "月", "日", "时")


def verify(path, item):
    digest = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    require(digest.hexdigest() == item["sha256"], str(path))
    if "bytes" in item:
        require(path.stat().st_size == item["bytes"], "PDF size")


def rules(s):
    # ch019 gives the first month, not the stem of the first civil day.
    parts = re.findall(r"(..)(?:之年|之岁寻?|何方发？)?(.)"
                       r"(?=作首|为头|上，|位顺行|寅之上)", s["months"].splitlines()[4])
    starts = {stem: STEMS.index(first) for group, first in parts for stem in group}
    require(set(starts) == set(STEMS) and "一月一位顺行" in s["months"], "年上起月")
    missing = dict(re.findall(r"(甲.)旬中无(..)", s["void"].splitlines()[4]))
    for i in range(0, 60, 10):
        used = {x[1] for x in CYCLE[i:i+10]}
        require(missing[CYCLE[i]] == "".join(b for b in B if b not in used), "旬空顺序")
    def pairs(k, t):
        return {frozenset(p) for p in re.findall(r"(..)" + t, s[k].splitlines()[4])}

    crossing, opposite = pairs("cross", "相穿"), pairs("opposition", "相冲")
    canopy = {b: dest for group, dest in re.findall(r"(...)见(.)", s["canopy"]) for b in group}
    require(len(crossing) == len(opposite) == 6 and set(canopy) == set(B), "关系表")
    require("寅午戌火局" in s["triad"], "火局")
    midnight = {r["d"]: r["s"] for r in s["hours"]["fieldRows"] if r["role"] == "midnight"}
    return dict(starts=starts, missing=missing, crossing=crossing, opposite=opposite,
                canopy=canopy, midnight=midnight)


def month(starts, year, branch):
    require(year in CYCLE, "年柱")
    offset = (B.index(branch) - B.index("寅")) % 12
    return STEMS[(starts[year[0]] + offset) % 10] + branch


def lookup(missing, host, guest):
    require(guest in CYCLE and host in CYCLE, "非法干支")
    i = CYCLE.index(host)
    head = CYCLE[i - i % 10]
    pair = missing[head]
    # The last two selectors are stated for years. Applying them to days is conditional.
    selected = dict(pair=pair, parity=pair[i % 2], half=pair[i % 10 // 5])
    return dict(host=host, guest=guest, head=head, ordinal=i % 10 + 1, selected=selected,
                hits={name: guest[1] in value for name, value in selected.items()})


def calibration(missing, source):
    out = {}
    for i, v in enumerate(CYCLE[:10]):
        row = lookup(missing, v, "壬戌")["selected"]
        ref = source["branches"]
        require(row["pair"] == ref and v in source["byParity"][ref.index(row["parity"])],
                "甲子旬阴阳例")
        lo, hi = source["byHalf"][ref.index(row["half"])].split("至")
        require(CYCLE.index(lo) <= i <= CYCLE.index(hi), "上下五年例")
        out[v] = row
    for a, b in (("甲子", "壬戌"), ("壬戌", "甲子")):
        require(lookup(missing, a, b)["hits"]["pair"], "卷三年日互换")
    return out


def align(rows, r):
    require(rows and all(len(x) == 4 and x[2:] in CYCLE for x in rows), "年月列")
    years, months = [x[:2] for x in rows], [x[2:] for x in rows]
    allowed = [[j for j, m in enumerate(months, 1) if month(r["starts"], y, m[1]) == m]
               for y in years]
    # 1-based column slots. No inference of names or hidden years.
    matches = [list(p) for p in permutations(range(1, len(rows)+1))
               if all(j in opts for j, opts in zip(p, allowed, strict=True))]
    return dict(rows=rows, expected=[month(r["starts"], x[:2], x[3]) for x in rows],
                allowed=allowed, printed_ok=[i in opts for i, opts in enumerate(allowed, 1)],
                permutations=factorial(len(rows)), matches=matches)


def profile(r, year, mon, day, when):
    require(month(r["starts"], year, mon[1]) == mon, "年月不合")
    require(hour(r["midnight"], day, when[1]) == when, "日时不合")
    q = dict(zip(ROLES, [year, mon, day, when], strict=True))

    def relations(key):
        return [a+b for a, b in combinations(ROLES, 2)
                if frozenset([q[a][1], q[b][1]]) in r[key]]

    canopy = {}
    for k in ("年", "日"):
        target = r["canopy"][q[k][1]]
        canopy[k] = dict(target=target, other=[a for a in ROLES if a != k and q[a][1] == target])
    return dict(pillars=q, checks={a+b: lookup(r["missing"], q[a], q[b])
                for a, b in ("日时", "时日", "年时", "日月")}, crosses=relations("crossing"),
                opposes=relations("opposite"), canopy_if_other=canopy,
                fire_set=set("寅午戌") <= {v[1] for v in q.values()})


def compare(m, s):
    r = rules(s)
    v8, v9 = m["v8"], m["v9"]
    text = s["prevSource"]["primary"]["window"]
    require(all(v["line"].startswith(text) for v in v8.values()), "卷八条头")
    d, h = re.fullmatch(r"(..)日(..)時時落空亡主少子", text).groups()
    y, mo, dd, hh = re.fullmatch(r"(..)(..)(..)(..)無子", v8["B"]["first"]).groups()
    require((d, h) == (dd, hh), "首组日时")
    d9, h9 = re.fullmatch(r"(..)日(..)時", v9["header"]).groups()
    y9, mo9 = re.fullmatch(r"(..)(..)時落空亡少子", v9["small"]).groups()
    tables = {k: [x for col in v["columns"] for x in col] for k, v in v8.items()}
    require(all(t[0] == y+mo for t in tables.values()), "首组年月")
    require(len(tables["A"]) == 7 and len(tables["B"]) == 5 and
            [i for i, (a, b) in enumerate(zip(tables["A"], tables["B"])) if a != b] == [3],
            "两版同段异文")
    # This hybrid is a sensitivity test, never a third witness.
    tables["A_if_B4"] = tables["A"][:3] + [tables["B"][3]] + tables["A"][4:]
    anchor = profile(r, y, mo, d, h)
    extra = profile(r, y9, mo9, d9, h9)
    prev = s["prev"]
    require(len(prev["rows"]) == 6 and len(prev["controls"]) == 2, "旧对照")
    for item in prev["rows"] + prev["controls"]:
        a, b = item["day"], item["hour"]
        require(lookup(r["missing"], a, b)["hits"]["pair"] == item["hour_in_day_void"]
                and lookup(r["missing"], b, a)["hits"]["pair"] == item["day_in_hour_void"]
                and (frozenset([a[1], b[1]]) in r["crossing"]) == item["crosses"],
                "TX008 方向或穿")
    require([x["day"] for x in prev["rows"] if x["explicit_quantity"] == "少子"] == [d]
            and all(x["explicit_quantity"] is None for x in prev["controls"]), "不补断")
    return dict(month_starts={k: STEMS[v]+"寅" for k,v in r["starts"].items()},
                calibration=calibration(r["missing"], m["v3"]["B235"]),
                alignment={k:align(t, r) for k, t in tables.items()},
                v8_main=dict(text=text, day_hour=anchor["checks"]["日时"],
                             day_hour_cross="日时" in anchor["crosses"], year=None),
                v8_first_group=dict(text=v8["B"]["first"], reading=anchor),
                v9_note=dict(text=v9["small"], reading=extra),
                tx008_direction_checks=len(prev["rows"])+len(prev["controls"]))


def run(pdfs=None):
    raw = (DIR / "sources.json").read_bytes()
    m = json.loads(raw)
    for k, item in m["windows"].items():
        verify(DIR / "witness" / (k+".jpg"), item)
    if pdfs:
        for key, path in zip("AB", pdfs, strict=True):
            verify(path, m["pdfs"][key])
    s, blobs = read_sources(ROOT, m["pins"])
    tx = m["pins"]["TX"]
    for k, path in tx["files"].items():
        if path.endswith(".txt"):
            s[k] = read_blob(tx["commit"], path).decode("utf-8-sig")
    return dict(manifest=sha256(raw).hexdigest(), blobs=blobs, **compare(m, s))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--pdfs", nargs=2, type=Path, metavar=("A", "B"))
    options = p.parse_args()
    result = run(options.pdfs)
    if options.check:
        require(json.loads((DIR / "actual.json").read_bytes()) == result, "TX009 输出不一致")
        print("TX009 PASS" + (" + PDF A/B" if options.pdfs else " (no PDFs)"))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
