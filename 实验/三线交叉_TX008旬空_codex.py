"""TX008 post hoc: directional xun void vs branch crossing. Not a birth chart."""
import argparse
from hashlib import sha256
import json
import re

from 三线交叉复核_codex import BRANCHES as B, ROOT, HERE, require, read_sources
from 三线交叉_TX004_codex import STEMS, read_blob
from 三线交叉_TX007_codex import hour

DIR = HERE / "TX008"
CYCLE = [STEMS[i % 10] + B[i % 12] for i in range(60)]


def run():
    raw = (DIR / "旬空补证.json").read_bytes()
    m = json.loads(raw)
    s, hashes = read_sources(ROOT, m["pins"])
    tx = m["pins"]["TX"]
    for key, name in tx["files"].items():
        if name.endswith(".txt"):
            s[key] = read_blob(tx["commit"], name).decode("utf-8-sig")
    void = dict(re.findall(r"(甲.)旬中无(..)", s["void"].splitlines()[4]))
    require(len(void) == 6, "空亡表")
    for i in range(0, 60, 10):
        missing = set(B) - {d[1] for d in CYCLE[i:i+10]}
        require(set(void[CYCLE[i]]) == missing, "旬内十支对照")
    pairs = {frozenset(pair) for pair in re.findall(r"(..)相穿", s["cross"].splitlines()[4])}
    require(len(pairs) == 6 and "相穿为害" in s["cross"] and "申害亥" in s["harm"], "穿害表")
    require("六乙日申时生，当有子息多" in s["case_y"].splitlines()[38], "六乙通例")
    starts = {r["d"]: r["s"] for r in s["hours"]["fieldRows"] if r["role"] == "midnight"}

    def head(day):
        return CYCLE[CYCLE.index(day) // 10 * 10]

    def falls(host, guest):
        return guest[1] in void[head(host)]

    # Validate direction on the earlier branch's own edges, not as new time examples.
    edges = s["gz954"]["directed"]
    require(len(edges) == 4 and {(r["partnerVoid"], r["reverseVoid"]) for r in edges}
            == {(False, False), (True, False), (False, True)},
            "GZ954 缺方向对照")
    for r in edges:
        a, b = r["a"], r["b"]
        require((falls(a, b), falls(b, a)) == (r["partnerVoid"], r["reverseVoid"]), "GZ954 方向")

    def row(day, when, quantity=None):
        require(hour(starts, day, when[1]) == when, "时柱")
        return dict(day=day, hour=when, day_xun=head(day), missing=void[head(day)],
                    hour_in_day_void=falls(day, when), day_in_hour_void=falls(when, day),
                    crosses=frozenset([day[1], when[1]]) in pairs, explicit_quantity=quantity)

    entry = m["primary"]
    require(set(entry["lines"]) == set(CYCLE[1::10]), "六乙日集合")
    target, when, label = re.fullmatch(r"(乙.)日(..)時時落空亡主(少子)", entry["window"]).groups()
    rows = [row(d, when, label if d == target else None) for d in entry["lines"]]
    x = [r["day"] for r in rows if r["hour_in_day_void"]]
    y = [r["day"] for r in rows if r["crosses"]]
    require(x == y == [target] and not falls(when, target), "两条件或方向改变")
    controls = [row(r["day"], r["hour"], r["quantity"]) for r in m["controls"]]
    require(all(r["hour_in_day_void"] and not r["crosses"] and r["explicit_quantity"] is None
                for r in controls), "对照不能补断")
    # Check whether the additional condition could hold across the whole old group.
    old = {h: [row(d, hour(starts, d, h)) for d in entry["lines"]]
           for h in s["prev"]["six_yi"]["conflicts"]}
    return dict(manifest=sha256(raw).hexdigest(), blobs=hashes, checked_edges=len(edges),
                previous_conflicts=old,
                rows=rows, void_hits=x, crossing_hits=y, controls=controls)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    result = run()
    if p.parse_args().check:
        require(json.loads((DIR / "旬空实跑.json").read_bytes()) == result, "旬空实跑变更")
        print("TX008 supplement PASS")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
