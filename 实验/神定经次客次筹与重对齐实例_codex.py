"""Compare explicit gate tables, a printed prefix and a native alignment example."""

from collections import Counter
from itertools import product
import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(doc, board_for):
    ring, gates = doc["ring"], doc["gates"]
    stems = "甲乙丙丁戊己庚辛壬癸"
    policies = {k: {s: hours for group, hours in gates[f"{k}_day_hours"] for s in group}
                for k in ("ms", "print", "typed")}
    mismatches = {"ms_vs_print": [], "print_vs_typed": []}
    counts = Counter()
    for month, stem, hour in product(range(1, 13), stems, ring):
        blocked = {k: hour == gates["month_hours"][month - 1] or hour in policy.get(stem, "")
                   for k, policy in policies.items()}
        counts.update(k for k, v in blocked.items() if v)
        for k in mismatches:
            a, b = k.split("_vs_")
            if blocked[a] != blocked[b]:
                mismatches[k].append([month, stem, hour])
    require(len(mismatches["ms_vs_print"]) == 72 and len(mismatches["print_vs_typed"]) == 9,
            "month overlap must not erase 辰戌丑 or double-count 丁日子")
    require("未" in policies["ms"]["壬"] and "未" in policies["print"]["壬"], "shared veto control")

    xn = doc["xuan_nu"]
    idx = xn["branch_to_name"].index
    prefix = [idx(x) for x in xn["printed_prefix"]]
    width = len(ring)
    step = [(b - a + width // 2) % width - width // 2 for a, b in zip(prefix, prefix[1:])]
    cursor = prefix[0]
    restored = []
    for i in range(len(ring)):
        restored.append(xn["branch_to_name"][cursor])
        cursor = (cursor + step[i % 2]) % len(ring)
    require(restored == xn["names_in_order"] and len(set(restored)) == len(ring) and cursor == prefix[0],
            "printed prefix must agree with all nine later manuscript names and close the cycle")
    wrong = [xn["branch_to_name"][(prefix[0]+step[0]*i) % len(ring)] for i in range(len(ring))]
    require(wrong != restored and len(set(wrong)) == 4, "constant minus-three counterexample")

    edges = doc["ling_xia_edges"]
    edge_counts = {version: Counter(tuple(x) for x in items) for version, items in edges.items()}
    edge_summary = {v: {"entries": len(edges[v]), "distinct": len(c),
                        "repeat": [[list(e), n] for e, n in c.items() if n > 1]} for v, c in edge_counts.items()}
    missing_from_ms = sorted(set(edge_counts["print"]) - set(edge_counts["ms"]))
    require(len(edge_counts["ms"]) == 9 and len(edge_counts["print"]) == 12
            and len(missing_from_ms) == 3, "the two witnesses remain separate")

    native = doc["numeric_example"]
    u, l, q, expect = (native[k] for k in ("align_upper", "align_lower", "read_sky", "expected_ground"))
    b = board_for(ring, u, l)
    earth_under = lambda plate, sky: next(e for e in ring if plate[e] == sky)
    observed = earth_under(b, q)
    reversed_observed = earth_under(board_for(ring, u, l, direction=-1), q)
    matches = [h for h in ring if earth_under(board_for(ring, u, h), q) == expect]
    require(b[l] == u and observed == expect and reversed_observed == "巳" and matches == [l],
            "native aligned board with reversed rotation and fixed-hour controls")

    return {
        "scope":"Only explicit month/day vetoes, one Xuannu example, two preserved customer lists and one native alignment.",
        "gates":{"domain_cells":12 * len(stems) * len(ring), "blocked_cells":dict(counts),
                 "differences":{k:{"n":len(rows),"first_examples":rows[:5]} for k,rows in mismatches.items()}},
        "xuan_nu":{"signed_steps":step,
                   "sequence":restored,"unprinted_rows_checked":len(ring)-len(prefix),
                   "constant_step_distinct":len(set(wrong))},
        "ling_xia":{"summary":edge_summary,"print_pairs_not_attested_in_ms":missing_from_ms},
        "native_alignment":{"board":b,"expected_sky_pair":[q, expect],"observed_ground":observed,
                            "reverse_direction_ground":reversed_observed,
                            "fixed_event_hours_that_would_coincide":[*matches],
                            "original_event_hour":native["event_hour"]},
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    out = run(load(Path(sys.argv[1])), ops["board_for"])
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
