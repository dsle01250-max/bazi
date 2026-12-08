"""Keep manuscript clock times, annotation durations, and star positions separate."""

import json
from pathlib import Path
import runpy
from statistics import median
import sys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(data, old, board_for):
    ring, ke = data["branches"], data["ke_parts"]
    day = data["reference_day_parts"]
    a, b = data["candidate_slots"]
    rows = []
    for raw, stars, old_row in zip(data["ms_sunrise_sunset"], data["ms_middle_star_pairs"], old["rows"], strict=True):
        term, rise, sunset, day_note, night_note = raw
        require(term == old_row["term"], f"term reference alignment at {term}")
        r, s = [ring.index(t[0]) for t in (rise, sunset)]
        extra1, extra2 = [t[1] * ke + t[2] for t in (rise, sunset)]
        day_len, night_len = [None if n is None else n[0] * ke + n[1] for n in (day_note, night_note)]
        measured = {h: (s - r) * h + extra2 - extra1 for h in (a, b)}
        remainders_valid = max(extra1, extra2) < min(a, b)
        compare = remainders_valid and day_len is not None and term not in data["day_note_excluded_from_main_comparison_for_glyph"]
        refs = [[ring[h], k, f] for h, k, f in (old_row["rise"], old_row["set"])]
        rows.append({
            "term": term, "rise": rise, "set": sunset,
            "day_note_parts": day_len, "night_note_parts": night_len,
            "note_sum_residual_vs_6000": day_len + night_len - day if None not in (day_len, night_len) else None,
            "sunrise_to_sunset_parts": measured,
            "errors_vs_day_note": {h: measured[h] - day_len for h in (a, b)} if day_len is not None else None,
            "included_in_slot_comparison": compare,
            "offsets_inside_both_slots": remainders_valid,
            "previous_clock_fields_changed": [name for name, v, ref in zip(("rise", "set"), (rise, sunset), refs)
                                              if v != ref],
            "previous_song_day_parts": old_row["songDay"], "note_matches_previous_song_day": day_len == old_row["songDay"],
            "ms_stars": stars, "previous_stars": [old_row["dawnStar"], old_row["duskStar"]],
        })

    valid = [r for r in rows if r["included_in_slot_comparison"]]
    by_term = {r["term"]: r for r in rows}
    result = {}
    for good, other in ((a, b), (b, a)):
        result[good] = {
            "exact_terms": [r["term"] for r in valid if not r["errors_vs_day_note"][good]],
            "closer_terms": [r["term"] for r in valid if abs(r["errors_vs_day_note"][good]) < abs(r["errors_vs_day_note"][other])],
            "median_absolute_error": median(abs(r["errors_vs_day_note"][good]) for r in valid),
        }
    require(set(("冬至", "春分", "秋分")) <= set(result[a]["exact_terms"])
            and not (set(("冬至", "春分", "秋分")) & set(result[b]["exact_terms"])), "named boundary controls")
    require(not by_term["惊蛰"]["offsets_inside_both_slots"], "ten ke cannot fit either slot")
    require(by_term["白露"]["errors_vs_day_note"][a] != 0 and by_term["寒露"]["errors_vs_day_note"][b] != 0,
            "do not force outliers to close")
    require(any(r["note_sum_residual_vs_6000"] == 0 for r in rows)
            and any(r["note_sum_residual_vs_6000"] not in (None, 0) for r in rows), "paired annotations not uniformly closed")

    case = data["twilight_case"]
    r0, t0, f0 = by_term[case["term"]]["rise"]
    rx = ring.index(r0) * a + t0 * ke + f0
    dx, t = rx - case["parts_before_sunrise_and_after_sunset"], case["test_parts"]
    require(dx <= t < rx, "synthetic probe between both day boundaries")
    board = board_for(ring, case["synthetic_month_general"], case["synthetic_hour"])

    def choose(day_start):
        sky_anchor = case["day_anchor"] if t >= day_start else case["night_anchor"]
        return {"sky_anchor": sky_anchor, "earth_address": next(k for k, v in board.items() if v == sky_anchor)}

    native_read, expanded = choose(rx), choose(dx)
    require(native_read != expanded, "same time and board, different noble outcomes")
    return {
        "scope": "Image read-back and conditional clock arithmetic. No astronomical reconstruction and no universal boundary or calendar date inferred.",
        "partition_of_6000": {h: len(ring) * h - day for h in (a, b)},
        "main_slot_comparison_rows": len(valid),
        "slot_comparison": result,
        "day_notes_equal_to_frozen_song_day": [r["term"] for r in rows if r["note_matches_previous_song_day"]],
        "complete_paired_notes": sum(r["note_sum_residual_vs_6000"] is not None for r in rows),
        "paired_notes_summing_to_6000": [r["term"] for r in rows if r["note_sum_residual_vs_6000"] == 0],
        "changed_middle_star_rows": [r["term"] for r in rows if r["ms_stars"] != r["previous_stars"]],
        "illustrative_boundary_probe": {"dawn": dx, "sunrise": rx, "test_parts": t,
                                        "switch_at_rise": native_read, "switch_at_earlier_dawn": expanded},
        "rows": rows,
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    path = Path(sys.argv[1])
    root = Path(__file__).resolve().parent.parent
    doc = read_json(path)
    board_for = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))["board_for"]
    result = run(doc["experiment_inputs"], read_json(root / doc["references"]["gz887_output"]), board_for)
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
