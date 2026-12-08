"""Reproduce the bounded V01-A reading from manually registered witness data."""

import json
from pathlib import Path
import sys


def gate_map(firm, yielding):
    if set(firm) & set(yielding):
        raise ValueError("firm/yielding classes overlap")
    return dict.fromkeys(firm, "firm") | dict.fromkeys(yielding, "yielding")


def lookup(board, anchor, gate):
    if gate == "firm":
        return {"value": board[anchor], "layer": "sky"}
    if gate == "yielding":
        return {"value": next(g for g, sky in board.items() if sky == anchor),
                "layer": "earth"}
    raise ValueError("undefined day class")


def label_agreements(rows):
    return [r["delta"] for r in rows if r["firm"]["value"] == r["yielding"]["value"]]


def hole_days(days, branch_gate):
    return [stem + branch for stem, branch in days if branch not in branch_gate]


def bieze_total(rows):
    return sum(count for _, count in rows)


def require(condition, name):
    if not condition:
        raise RuntimeError(name)


def run(data):
    stems, branches = data["stem_cycle"], data["branch_cycle"]
    days = [(stems[i % len(stems)], branches[i % len(branches)]) for i in range(60)]
    stem_gate = gate_map(data["manuscript_firm_stems"], data["manuscript_yielding_stems"])
    branch_gate = gate_map(data["manuscript_firm_branches"], data["manuscript_yielding_branches"])
    raw = gate_map(data["typed_firm_branches"], data["typed_yielding_branches"])
    repair_glyph_only = gate_map(data["typed_firm_branches"],
                                 data["typed_yielding_branches"].replace("已", "巳"))
    agreement = sum(stem_gate[s] == branch_gate[b] for s, b in days)
    anchor = data["anchor"]
    rows = []
    for delta in range(len(branches)):
        # Fix the existing rotation; do not try to decide which offsets qualify.
        board = {b: branches[(i + delta) % len(branches)] for i, b in enumerate(branches)}
        firm = lookup(board, anchor, "firm")
        yielding = lookup(board, anchor, "yielding")
        require(board[yielding["value"]] == anchor, "inverse failed")
        rows.append({"delta": delta, "firm": firm, "yielding": yielding})
    matches = label_agreements(rows)
    # Inject a false same-direction rule through the real lookup and agreement paths.
    same_direction = [r | {"yielding": lookup(
        {anchor: r["firm"]["value"]}, anchor, "firm")} for r in rows]
    raw_holes = hole_days(days, raw)
    repaired_holes = hole_days(days, repair_glyph_only)
    manuscript_holes = hole_days(days, branch_gate)
    ms_total = bieze_total(data["manuscript_yielding_bieze"])
    print_total = bieze_total(data["print_yielding_bieze"])
    target = data["stated_yielding_bieze_total"]
    require(agreement == len(set(days)) == 60, "sexagenary control")
    require(matches == [0, 6] and len(label_agreements(same_direction)) == 12,
            "direction control")
    require(not manuscript_holes and len(raw_holes) == 10 and len(repaired_holes) == 5,
            "literal and normalized glyph controls")
    require(ms_total == target and print_total != target, "Bieze count control")
    return {
        "scope": "synthetic rotations conditional on the Mao-star branch; no historical chart",
        "regular_days": len(days),
        "day_stem_vs_day_branch_gate_agreement": agreement,
        "typed_literal_branch_gate_undefined_days": raw_holes,
        "typed_after_yi_to_si_only_undefined_days": repaired_holes,
        "manuscript_branch_gate_undefined_days": manuscript_holes,
        "same_label_offsets": matches,
        "same_direction_control_offsets": label_agreements(same_direction),
        "offsets": rows,
        "bieze_yielding_count": {
            "stated": target, "manuscript_list": ms_total, "print_and_typed_list": print_total
        }
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    result = run(document["experiment_inputs"])
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
