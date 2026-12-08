"""Compare the Shendingjing teaching case against operational readings of de."""

import json
from pathlib import Path
import runpy
import sys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, label):
    if not condition:
        raise ValueError(label)


def run(inputs, earlier, core):
    case = inputs["case"]
    cycle = earlier["branch_cycle"]
    branch_de = dict(zip(cycle, inputs["source_branch_de_order"], strict=True))
    stem_de = dict(zip(inputs["stem_cycle"], inputs["source_stem_de_order"], strict=True))
    six = {k: v for a, b in inputs["six_combination_pairs"] for k, v in ((a, b), (b, a))}
    general = earlier["month_general"][case["month"]]
    board = core["board_for"](cycle, general, case["hour"])
    inverse = {sky: earth for earth, sky in board.items()}
    phases = earlier["element_by_branch"] | {"乙": "木", "庚": "金"}
    officer_count = case["gouchen_count"]
    stem = case["stem"]

    def delta(sky, earth):
        return (cycle.index(sky) - cycle.index(earth)) % len(cycle)

    def lesson_read(seat, stem_label=stem):
        lessons = core["four_lessons"](board, stem_label, seat, case["day_branch"])
        gate, use = core["select_initial"](lessons, phases, earlier["overcomes"])
        return {"seat": seat, "lessons": ["".join(row) for row in lessons],
                "gate": gate, "initial": use[0] if use else None}

    candidates = {k: lesson_read(v) for k, v in inputs["stem_earth_candidates"].items()}
    native = candidates["later_ji_gong"]
    printed = (case["gate"], case["initial"])
    matches = [b for b in cycle if (lesson_read(b)["gate"], lesson_read(b)["initial"]) == printed]
    overlays = {}
    for period, key in (("day", "day_noble_rides"), ("night_control", "night_noble_rides")):
        center = inverse[case[key]]
        overlays[period] = {}
        for direction in (-1, 1):
            fourth = cycle[(cycle.index(center) + direction * officer_count) % len(cycle)]
            overlays[period][str(direction)] = {"noble_earth": center, "fourth_earth": fourth,
                                                "sky_at_fourth": board[fourth]}
    legal_six = [b for b in cycle if branch_de[b] == six[b]]
    early_role = lesson_read(inputs["stem_earth_candidates"]["replace_with_de_stem_seat"], stem_de[stem])
    early_label = lesson_read(native["seat"], stem_de[stem])
    de_branch = inputs["de_read_as"]["branch_association_candidate"]
    first = native["initial"]
    offsets = {
        "month_general_on_hour": delta(general, case["hour"]),
        "original_zi_on_shen": delta(case["day_noble_rides"], case["noble_earth_anchor"]),
        "if_shen_on_literal_mao": delta(case["initial"], inputs["stem_earth_candidates"]["read_mao_as_seat"]),
    }
    require(stem_de[stem] == case["stem_virtue"], "textual stem virtue")
    require(offsets["month_general_on_hour"] == offsets["original_zi_on_shen"]
            != offsets["if_shen_on_literal_mao"], "independent alignment conflict under one rotation")
    require(matches == ["辰"] and native["initial"] == case["initial"], "fixed keys and printed use")
    require(candidates["read_mao_as_seat"]["initial"] != case["initial"]
            and early_role["initial"] != case["initial"]
            and early_label["initial"] != case["initial"], "pre-use substitution controls")
    require(overlays["day"]["-1"] == {"noble_earth": case["noble_earth_anchor"],
                                     "fourth_earth": "辰", "sky_at_fourth": first},
            "original noble and fourth officer joint fit")
    require(overlays["day"]["1"]["sky_at_fourth"] != first
            and all(row["noble_earth"] != case["noble_earth_anchor"]
                    for row in overlays["night_control"].values()), "officer controls")
    require(de_branch == first and branch_de[case["day_branch"]] != first
            and branch_de[case["hour"]] != first and branch_de["卯"] == first, "de key collision check")
    require(legal_six == ["辰", "戌"], "standard liuhe comparator")
    return {
        "scope": "One didactic example. Branch association and unquoted lessons are conditional; no generic harm predictor.",
        "month_general": general,
        "offsets": offsets,
        "from_source_stem_de": stem_de[stem],
        "candidate_seats": candidates,
        "all_seats_matching_source_initial_and_gate": matches,
        "earth_under_actual_initial": inverse[first],
        "officer_candidate_overlays": overlays,
        "if_replace_stem_and_seat_before_use": early_role,
        "if_replace_stem_label_before_use": early_label,
        "branch_de_of_lunar_month_build_candidate": branch_de["寅"],
        "branch_de_of_day": branch_de[case["day_branch"]],
        "branch_de_of_hour": branch_de[case["hour"]],
        "branch_de_of_mao_if_used_as_key": branch_de["卯"],
        "year_de": None,
        "branch_de_matching_standard_liuhe_keys": legal_six,
        "with_de_in_text": {"use": first, "conflict_retained": True, "injury": "none in the textual judgment"},
        "without_de_counterfactual": {"injury": "not specified by the passage"},
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    index = Path(sys.argv[1])
    inputs = read_json(index)["experiment_inputs"]
    earlier = read_json(index.parents[1] / "v01-c" / "证据索引.json")["experiment_inputs"]
    core = runpy.run_path(str(Path(__file__).with_name("神定经五性原例四课复装_codex.py")))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(run(inputs, earlier, core), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
