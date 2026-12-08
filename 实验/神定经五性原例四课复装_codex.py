"""Reproduce three native teaching charts, restricted to unambiguous overcoming."""

import json
from pathlib import Path
import sys


def board_for(cycle, month_general, hour, direction=1):
    delta = direction * (cycle.index(month_general) - cycle.index(hour))
    return {key: cycle[(i + delta) % len(cycle)] for i, key in enumerate(cycle)}


def four_lessons(board, stem, stem_seat, branch):
    upper_stem, upper_branch = board[stem_seat], board[branch]
    return [(upper_stem, stem), (board[upper_stem], upper_stem),
            (upper_branch, branch), (board[upper_branch], upper_branch)]


def select_initial(lessons, phase, overcomes):
    lower_first, upper_second = [], []
    for upper, lower in lessons:
        upper_phase, lower_phase = phase[upper], phase[lower]
        if overcomes[lower_phase] == upper_phase:
            lower_first.append((upper, lower))
        elif overcomes[upper_phase] == lower_phase:
            upper_second.append((upper, lower))
    for gate, options in (("lower_over_upper", lower_first),
                          ("upper_over_lower", upper_second)):
        if options:
            return (gate, options[0]) if len(options) == 1 else ("outside_scope", None)
    return "outside_scope", None


def reassemble(data, case, *, wrong_direction=False, branch_as_stem_seat=False,
               wrong_general=None):
    cycle = data["branch_cycle"]
    general = wrong_general or data["month_general"][case["month"]]
    board = board_for(cycle, general, case["hour"], -1 if wrong_direction else 1)
    stem, branch = case["stem"], case["day_branch"]
    seat = branch if branch_as_stem_seat else data["stem_address_candidate"][stem]
    phase = data["element_by_branch"] | data["element_by_stem"]
    lessons = four_lessons(board, stem, seat, branch)
    gate, selected = select_initial(lessons, phase, data["overcomes"])
    first, support = selected or (None, None)
    result = {"id":case["id"], "general":general, "stem_seat":seat,
              "board":list(board.items()), "lessons":["".join(row) for row in lessons],
              "gate":gate, "initial":first, "support":support,
              "transmissions":[first, board[first], board[board[first]]] if first else None}
    if "expected_lessons" in case:
        printed_first = case["expected_lessons"][0][0]
        result["stem_seat_inferred_from_printed_first_lesson"] = next(
            ground for ground, upper in board.items() if upper == printed_first)
    return result


def reproduces(case, result):
    return all(result[key] == case[f"expected_{key}"] for key in
               ("initial", "support", "gate", "lessons", "transmissions")
               if f"expected_{key}" in case)


def run(data):
    cases = data["cases"]
    out = []
    for case in cases:
        result = reassemble(data, case)
        if not reproduces(case, result):
            raise AssertionError(case["id"])
        result["reproduced_source_fields"] = [
            key.removeprefix("expected_") for key in case if key.startswith("expected_")]
        out.append(result)
    target = cases[0]
    controls = {
        "negate_board_offset": reassemble(data, target, wrong_direction=True),
        "day_branch_in_place_of_stem_seat": reassemble(data, target, branch_as_stem_seat=True),
        "replace_hai_general_with_zi": reassemble(data, target, wrong_general="子"),
    }
    if any(reproduces(target, result) for result in controls.values()):
        raise AssertionError("a negative control reproduced the complete source target")
    selected_phase = data["element_by_branch"][out[0]["initial"]]
    if selected_phase != "火":
        raise AssertionError("the native target explicitly calls Shengguang fire")
    return {
        "scope":"three textual teaching charts, no absolute calendar dates or outcomes",
        "charts":out,
        "target_text_topics_after_selection":{
            "same_initial_for_both":out[0]["initial"],
            "phase":selected_phase,
            "labels":data["topic_output_for_fire"],
            "input_pitch":None,
        },
        "negative_controls_target":[{
            "control":name, "derived_gate":value["gate"],
            "derived_initial":value["initial"], "lessons":value["lessons"],
            "reproduces":reproduces(target, value),
        } for name, value in controls.items()],
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    source = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(run(source["experiment_inputs"]), ensure_ascii=False, indent=2))
