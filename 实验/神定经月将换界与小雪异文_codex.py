"""Compare the observed mansion boundaries and witness readings without an ephemeris."""

import csv
import json
from pathlib import Path
import runpy
import sys


def require(ok, label):
    if not ok:
        raise ValueError(label)


def read_reference(path):
    with path.open(encoding="utf-8") as source:
        rows = [line.rstrip() for line in source if line.count(",") == 5]
    return list(csv.DictReader(rows))


def run(data, old, board_for, typed):
    ring = data["solar_mansions_order"]

    def key(mansion, degree, part=0):
        return (ring.index(mansion.replace("东井", "井")), int(degree), part)

    bounds = sorted(
        (key(r["起点宿"], r["起度"]), key(r["终点宿"], r["终度"]), r["地支"])
        for r in old
    )

    def by_start(pos):
        return next((b for low, _, b in reversed(bounds) if low <= pos), bounds[-1][2])

    def by_exact_closed_end(pos):
        return next((b for low, high, b in bounds if
                     (low <= pos <= high if low <= high else pos >= low or pos <= high)), None)

    require(len(bounds) == 12 and all(low[0] <= high[0] or b == "辰" for low, high, b in bounds),
            "P41 interval shape")
    at_bounds = [{ "start": lo, "end": hi, "general": b, "read_start": by_start(lo), "read_end": by_start(hi)}
                 for lo, hi, b in bounds]
    require(all(r["general"] == r["read_start"] == r["read_end"] for r in at_bounds), "endpoint controls")

    fs = data["clear_fraction_glosses"]
    raw_positions, print_positions, differences = [], [], []
    nominal = data["nominal_generals"]
    for i, (term, *coords) in enumerate(data["ms_terms"]):
        ms = key(*coords)
        pr = key(*data["print_changes"].get(term, coords))
        raw_positions.append(ms)
        print_positions.append(pr)
        differences.append({
            "term": term, "raw_position": coords, "raw_general": by_start(ms), "print_general": by_start(pr),
            "midterm_month_table_prediction": nominal[(10 + i // 2) % 12] if i % 2 == 0 else None,
        })
        if term in fs:
            require(by_start(ms) == by_start(key(coords[0], coords[1], fs[term])), "fractional gloss stability")

    def retreats_with_annual_join(points):
        term_names = [r[0] for r in data["ms_terms"]]
        return [f"{term_names[i - 1]}→{term_names[i]}" for i in range(len(points))
                if points[i] < points[i - 1]]

    raw_back = retreats_with_annual_join(raw_positions)
    print_back = retreats_with_annual_join(print_positions)
    require(len(raw_back) == 2 and "小雪→大雪" in raw_back and len(print_back) == 1, "witness annual order")
    require([(r["term"], r["raw_general"], r["print_general"]) for r in differences
             if r["raw_general"] != r["print_general"]] == [("小雪", "子", "卯")], "changed selector")
    matches = [r["term"] for r in differences
               if r["midterm_month_table_prediction"] == r["print_general"]]
    require(matches == ["雨水"], "GZ52 comparative control")
    require(sum(line.startswith("大雪") for line in typed.splitlines()) == 2, "extra typed line retained")

    cases = data["native_case"]
    result = [{"id": row["lunar_day"], "astrological_month_table": nominal[row["month"] - 1],
               "actual": by_start(key(*row["solar"])), "textual_case": row["general"]} for row in cases]
    require(all(r["actual"] == r["textual_case"] for r in result)
            and result[0]["actual"] != result[0]["astrological_month_table"], "same-month negative control")
    old_board, new_board = [board_for("子丑寅卯辰巳午未申酉戌亥", r["actual"], data["test_hour_only"])
                            for r in result]
    rows_changed = sum(old_board[b] != new_board[b] for b in old_board)
    require(rows_changed == 12, "fixed-hour chart difference")
    fractional = key(*data["synthetic_fraction_probe"])
    require(by_exact_closed_end(fractional) is None and by_start(fractional) == "寅", "fractional gap distinction")
    return {
        "scope": "Witness-specific ordinal coordinate checks. Fractional rule is conditional, not a physical angle or a reconstructed ancient ephemeris.",
        "source_boundary_checks": at_bounds,
        "term_comparison": differences,
        "raw_manuscript_order_retreats_with_cyclic_join": raw_back,
        "print_order_retreats_with_cyclic_join": print_back,
        "midterms_agreeing_with_nominal_month_transition": matches,
        "native_winter_cases": result,
        "synthetic_fraction_probe": {"position": data["synthetic_fraction_probe"],
                                     "next_start_rule": by_start(fractional),
                                     "literal_closed_end_rule": by_exact_closed_end(fractional)},
        "same_artificial_hour": data["test_hour_only"],
        "ground_addresses_changed": rows_changed,
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    index = Path(sys.argv[1])
    root = Path(__file__).resolve().parent.parent
    doc = json.loads(index.read_text(encoding="utf-8"))
    old = read_reference(root / doc["references"]["p41_table"])
    board_for = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))["board_for"]
    result = run(doc["experiment_inputs"], old, board_for,
                 (index.parents[2] / "typed-pages/p009.txt").read_text(encoding="utf-8"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
