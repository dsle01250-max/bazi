"""TX011: test local interpretations, not people or complete charts."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from 三线交叉复核_codex import HERE, ROOT, read_sources, require
from 三线交叉_TX004_codex import read_blob

DIR = HERE / "TX011"


def verify(path, entry):
    b = path.read_bytes()
    require(sha256(b).hexdigest() == entry["sha256"], str(path))
    if "bytes" in entry:
        require(len(b) == entry["bytes"], "PDF size")


def read(paper=None):
    raw = (DIR / "sources.json").read_bytes()
    m = json.loads(raw)
    w = m["witness"]
    verify(DIR / w["file"], w)
    if paper:
        verify(paper, w["pdf"])
    s, blobs = read_sources(ROOT, m["pins"])
    tx = m["pins"]["TX"]
    for k, p in tx["files"].items():
        if p.endswith(".txt"):
            s[k] = read_blob(tx["commit"], p).decode("utf-8-sig")
    for k, anchors in m["anchors"].items():
        for n, quote in anchors:
            require(quote in s[k].splitlines()[n-1], f"{k}:{n}")
    return m, s, blobs, sha256(raw).hexdigest()


def transfer(focus, verb, other):
    # A functional subject is not necessarily the source of a directed edge.
    if verb == "泄":
        return other + "生" + focus
    if verb == "合":
        return focus + "与" + other + "合"
    return focus + verb + other


def split(case, omit_assist=False):
    edges = []
    for verb, other, happens in case["effect"]:
        value = None if omit_assist and verb == "助" else happens
        edges.append(dict(reading=case["focus"]+verb+other,
                          relation=transfer(case["focus"], verb, other), active=value))
    states = {e["active"] for e in edges if e["active"] is not None}
    return dict(ref=case["ref"], edges=edges, refutes_shared_switch=states == {True, False})


def priority_conflicts(cases, first, omit_assist=False):
    # Only compare visible positive actions in the two stellar competition clauses.
    hits = []
    for c in cases:
        active = [v for v, _, ok in c["effect"] if ok and not (omit_assist and v == "助")]
        if active and (("克" in active) != (first == "克")):
            hits.append(c["ref"])
    return hits


def placement(order, pair, blocker):
    require(len(order) == len(set(order)) == 4 and len(set(pair + blocker)) == 3
            and len(pair) == 2 and set(pair + blocker) <= set(order), "干位或指定间字")
    lo, hi = sorted(order.index(x) for x in pair)
    between = order[lo+1:hi]
    return dict(order=order, between=between, adjacent=not between, not_endpoints=hi-lo < 3,
                specific=blocker not in between)


def order_group(group):
    require(len(group["order"]) == 3 and len({frozenset(o) for o in group["order"]}) == 1
            and len({o[2] for o in group["order"]}) == 1, "换干非换位")
    rows = [dict(**placement(o, group["pair"], group["interposer"]), text=v)
            for o, v in zip(group["order"], group["allowed"], strict=True)]
    mismatches = {model: [r["order"] for r in rows if r[model] != r["text"]]
                  for model in ("adjacent", "not_endpoints", "specific")}
    return dict(line=group["line"], rows=rows, set_only_possible=len(set(group["allowed"])) == 1,
                mismatches=mismatches,
                location_and_specific_indistinguishable=all(r["not_endpoints"] == r["specific"]
                                                           for r in rows))


def inherited(s):
    rescue = s["res"]["rescue"]
    require([rescue[k] for k in ("child", "attacker", "victim")] == ["金", "木", "土"]
            and rescue["childRestrainsAttacker"] is True, "GZ1204")
    nested = s["res"]["nested"]
    require({(r["secondRescue"], r["originalRescueAvailable"]) for r in nested}
            == {(False, False), (True, True)}, "GZ1204 nested")
    ir = [r for r in s["ir"]["root_relative_cases"] if r["actor"] == "火" and r["root"] == "土"]
    require({(r["target"], r["text"]) for r in ir} == {("木", "生"), ("金", "生")}, "IR126")
    return dict(rescue=rescue, nested=nested, changing_reference=ir,
                sj="v02-f p063:L 水救已起之用；未说火仍能对另一目标施用")


def run(paper=None):
    m, s, blobs, digest = read(paper)
    cases = m["operators"]
    require([c["ref"] for c in cases] == ["x:15","zmetal:83","zp16:9","zp23:15"], "原例")
    stars = cases[:2]
    return dict(manifest=digest, blobs=blobs, inherited=inherited(s),
                local=[split(c) for c in cases], assist_unknown=split(stars[1], True),
                priority_failures={name: {f: priority_conflicts(stars, f, k) for f in ("克", "生助")}
                                   for name, k in (("assist_read", False), ("assist_unknown", True))},
                groups=[order_group(g) for g in m["orders"]])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--pdf", type=Path)
    opts = p.parse_args()
    result = run(opts.pdf)
    if opts.check:
        require(json.loads((DIR / "actual.json").read_bytes()) == result, "TX011 输出变化")
        print("TX011 PASS" + (" + PDF" if opts.pdf else " (no PDF)"))
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
