"""Replay the four-season and moving-address exemplars without filling missing readings."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay(doc, root):
    refs = read(root / doc["reference_batch"])["references"]
    data = read(root / refs["phase"])["experiment_inputs"]
    ring, beats = data["branch_cycle"], data["overcomes"]
    phase = data["element_by_branch"] | dict(zip("甲乙丙丁戊己庚辛壬癸", "木木火火土土金金水水", strict=True))
    seats = read(root / refs["seats"])["stem_seats"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    ops = runpy.run_path(str(root / refs["board"]))

    def frame(day, month, hour):
        stem, branch = day
        general = generals[month - 1]
        board = ops["board_for"](ring, general, hour)
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        gate, initial = ops["select_initial"](list(dict.fromkeys(lessons)), phase, beats)
        require(gate == "lower_over_upper" and initial is not None, "named case has single direct lower-over-upper")
        first = initial[0]
        passes = first + board[first] + board[board[first]]
        return board, initial, {
            "general": general, "rotation": ring.index(board["子"]),
            "lessons": ["".join(pair) for pair in lessons], "passes": passes,
            "day_uppers": [board[seats[stem]], board[branch]], "gate": gate,
        }

    def case_read(group):
        c = group["case"]
        board, first, result = frame(c["day"], c["month"], c["hour"])
        require(first == (c["initial"], c["literal_landing_stem"]),
                group["id"] + ": landing on the written stem")
        require(result["passes"][1:] == c["middle"] + c["last"],
                group["id"] + ": attested middle and last")
        return board, result

    earth = doc["earth"]
    earth_board, earth_case = case_read(earth)
    stated = earth["general_words"]
    e_passes = earth_case["passes"]
    e_stem = earth["case"]["day"][0]
    omitted = [x for x in earth["season_branches"] if x not in e_passes]
    require(len(set(e_passes)) == 3 and set(e_passes) <= set(earth["season_branches"])
            and omitted == [earth_board[e_passes[-1]]]
            and earth_board[omitted[0]] == e_passes[0]
            and e_stem not in stated["day_stems"], "earth case belongs to four-season cycle without a Wu or Ji day")
    end_checks = {"last_is_named_fire_pair_member": e_passes[-1] in stated["end_addresses_named"],
                  "day_upper_hits_named_fire_pair": any(x in stated["end_addresses_named"] for x in earth_case["day_uppers"])}
    require(not any(end_checks.values()), "earth case does not satisfy a literal Fire address reading")

    soul = doc["soul"]
    soul_board, soul_case = case_read(soul)
    start = ring.index(soul["month_key"]["start"])
    pace = soul["month_key"]["direction"]
    soul_keys = "".join(ring[(start + pace * n) % len(ring)] for n in range(12))
    coincidences = [i for i, (a, b) in enumerate(zip(soul_keys, generals, strict=True), 1) if a == b]
    require(coincidences == [1, 7] and soul_keys[1] == "子" and generals[1] == "戌",
            "moving label and nominal general diverge outside months 1 and 7")
    first, day_upper, branch_upper = soul_case["passes"][0], *soul_case["day_uppers"]
    key = soul_keys[soul["case"]["month"] - 1]
    require(key == first == day_upper != branch_upper, "flight case hits both initial and day-stem upper")
    require(soul["case"]["personal_annual_address"] is None and soul["case"]["officer_as_written"] is None,
            "keep both non-attested flight inputs absent")

    control = soul["control"]
    other_board, _, other_case = frame(soul["case"]["day"], control["month"], control["hour"])
    other_key = soul_keys[control["month"] - 1]
    same_board = other_board == soul_board and other_case["passes"] == soul_case["passes"]
    require(same_board and other_key not in [other_case["passes"][0], *other_case["day_uppers"]],
            "synthetic control preserves chart but loses observed flight matches")
    return {
        "earth": {**earth_case, "hard_day_stem_filter_matches": e_stem in stated["day_stems"],
                  "three_distinct_season_slots": True, "fourth_slot_not_in_transmissions": omitted[0],
                  "board_cycle_period": 4, **end_checks, "alternative_clause_proven": False},
        "flight": {**soul_case, "soul_key": key, "initial_matches": True, "stem_upper_matches": True,
                   "branch_upper_matches": False, "annual_upper_matches": None, "adverse_officer_matches": None,
                   "independent_trigger_proven": False},
        "month_profiles": {"nominal_generals": generals, "soul_keys": soul_keys, "coincident_months": coincidences},
        "synthetic_same_chart": {**other_case, "soul_key": other_key, "same_board_and_transmissions": same_board,
                                 "initial_or_day_uppers_match": False, "historical_case": False},
    }


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
