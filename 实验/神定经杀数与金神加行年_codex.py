"""Test the information retained by Shu and the placement needed by Sha."""

import json
from pathlib import Path
import runpy
import sys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, label):
    if not condition:
        raise ValueError(label)


def number_fibers(table, groups):
    return [
        {"shared_number": value, "keys": keys, "possible_outputs": sorted({groups[k] for k in keys})}
        for keys, value in table.items()
    ]


def read_at_existing_transmissions(transmissions, placements, marker):
    return [
        {"sky": sky, "phase_of_result": {"吉": "吉事速", "凶": "凶尤重"}[placements[sky]]}
        for sky in transmissions if sky == marker and sky in placements
    ]


def run(d, f, g, core, gz435, make_board):
    cycle = core["branch_cycle"]
    golden = {b: v for keys, v in d["golden_marker"].items() for b in keys}
    annual = {b: row["year_month_marker"] for row in d["groups"] for b in row["keys"]}
    trio = {b: row["three"] for row in d["groups"] for b in row["keys"]}
    classes = d["late_application"]["year_classes"]
    require(all(golden[cycle[r["b"]]] == cycle[r["g"]] and annual[cycle[r["b"]]] == cycle[r["a"]]
                and trio[cycle[r["b"]]] == "".join(cycle[i] for i in r["triple"])
                for r in gz435["rows"]) and len(gz435["rows"]) == len(cycle), "GZ435 archive comparison")
    require(list(d["golden_marker"].values()) == list(classes.values()), "p294 year classification")
    golden_numbers = number_fibers(d["branch_number"], golden)
    annual_numbers = number_fibers(d["branch_number"], annual)
    stem_role = dict(zip(f["stem_cycle"], f["source_stem_de_order"], strict=True))
    stem_numbers = number_fibers(d["stem_number"], stem_role)
    require(all(len(row["possible_outputs"]) == 1 for row in golden_numbers), "numeric sufficient for golden mark")
    require(all(len(row["possible_outputs"]) == 2 for row in annual_numbers), "numeric loses annual identity")
    require(len({row["possible_outputs"][0] for row in stem_numbers}) == 5
            and all(len(row["possible_outputs"]) == 1 for row in stem_numbers), "two tables retain same stem pairing")
    year_marker = classes[d["synthetic_year_class"]]
    stage_controls = []
    for name, case in (("V01-F", f["case"]), ("V01-G", g["case"])):
        month_general, hour = core["month_general"][case["month"]], case["hour"]
        board = make_board(cycle, month_general, hour)
        address = next(b for b, sky in board.items() if sky == year_marker)
        stage_controls.append({
            "reused_spatial_fixture": name,
            "month_general": month_general,
            "hour": hour,
            "kept_year_mark": year_marker,
            "xingnian_addresses_activating": address,
            "if_replace_year_key_with_xingnian": golden[address],
            "wrong_static_ground_address": year_marker,
        })
    require([r["xingnian_addresses_activating"] for r in stage_controls] == ["巳", "丑"]
            and stage_controls[-1]["if_replace_year_key_with_xingnian"] != year_marker,
            "positions differ with fixed year class")
    transmissions = tuple(d["synthetic_transmissions"])
    same_marker = transmissions[1]
    in_place, moved_away = d["synthetic_auspicious_and_inauspicious"]
    controls = {
        "coincides_with_auspicious_general": read_at_existing_transmissions(
            transmissions, {same_marker: in_place, transmissions[2]: moved_away}, same_marker),
        "swap_general_placement_not_transmissions": read_at_existing_transmissions(
            transmissions, {same_marker: moved_away, transmissions[2]: in_place}, same_marker),
        "marker_off_transmissions": read_at_existing_transmissions(
            transmissions, {same_marker: in_place, transmissions[2]: moved_away}, "酉"),
    }
    require([rows[0]["phase_of_result"] for rows in list(controls.values())[:2]] == ["吉事速", "凶尤重"]
            and controls["marker_off_transmissions"] == [], "local gate over fixed transmissions")
    return {
        "scope": "Direct collation and conditional placement. No clinical, historical outcome, or new native chart claimed.",
        "three_marker_rows_agree_with_frozen_gz435": len(gz435["rows"]),
        "branch_number_fibers_golden_mark": golden_numbers,
        "same_numbers_do_not_determine_year_month_positions": annual_numbers,
        "stem_numbers_share_partition_with_stem_de": stem_numbers,
        "year_key_textual_gap": d["late_application"]["exact_year_key"],
        "illustrative_year_overlay_not_an_illness_case": stage_controls,
        "fixed_synthetic_transmissions": transmissions,
        "post_transmission_predicate_controls": controls,
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    index = Path(sys.argv[1])
    chapters = index.parents[1]
    raw = read_json(index)
    main_dir = Path(__file__).resolve().parent.parent
    gz435 = read_json(main_dir / raw["cross_references"]["gz435_run"])
    result = run(raw["experiment_inputs"], read_json(chapters / "v01-f" / "证据索引.json")["experiment_inputs"],
                 read_json(chapters / "v01-g" / "证据索引.json")["experiment_inputs"],
                 read_json(chapters / "v01-c" / "证据索引.json")["experiment_inputs"],
                 gz435, runpy.run_path(str(main_dir / "实验/神定经五性原例四课复装_codex.py"))["board_for"])
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
