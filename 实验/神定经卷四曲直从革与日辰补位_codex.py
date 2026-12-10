"""Replay two full trines and a separate later one-member completion case."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def classify(group, passes, uppers, ring):
    missing = [member for member in group if member not in passes]
    hits = [member for member in group if member in uppers]
    added = [member for member in missing if member in uppers]
    return {"missing": missing, "address_hits": hits, "address_adds": added,
            "full_three": set(group) == set(passes), "any_address_member": bool(hits),
            "exactly_one_missing_completed": len(missing) == 1 and added == missing,
            "outside_group_in_passes": [member for member in ring if member in passes and member not in group]}


def replay(doc, root):
    refs = read(root / doc["reference_batch"])["references"]
    data = read(root / refs["phase"])["experiment_inputs"]
    ring, beats = data["branch_cycle"], data["overcomes"]
    phase = data["element_by_branch"] | dict(zip("甲乙丙丁戊己庚辛壬癸", "木木火火土土金金水水", strict=True))
    seats = read(root / refs["seats"])["stem_seats"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    ops = runpy.run_path(str(root / refs["board"]))

    def frame(board, day):
        stem, branch = day
        ground = [seats[stem], branch]
        return ground, [board[lower] for lower in ground], ops["four_lessons"](board, stem, ground[0], branch)

    def trace(board, first):
        return first + board[first] + board[board[first]]

    native = {}
    for case in doc["cases"]:
        general = generals[case["month"] - 1]
        board = ops["board_for"](ring, general, case["hour"])
        ground, uppers, lessons = frame(board, case["day"])
        gate, first = ops["select_initial"](list(dict.fromkeys(lessons)), phase, beats)
        require(gate == "upper_over_lower"
                and first == (case["initial_upper"], case["initial_lower"])
                and board[case["initial_lower"]] == case["initial_upper"], case["id"] + ": native initial address")
        passes = trace(board, first[0])
        require(passes[1:] == case["middle"] + case["last"], case["id"] + ": held-out middle and last")
        reads = classify(case["group"], passes, uppers, ring)
        require(reads["full_three"] and reads["any_address_member"] and not reads["address_adds"],
                case["id"] + ": simultaneous evidence does not distinguish triggers")
        native[case["id"]] = {"general": general, "rotation": ring.index(board["子"]),
                              "lessons": ["".join(pair) for pair in lessons], "passes": passes,
                              "day_ground": ground, "day_uppers": uppers, "distinct_day_ground": len(set(ground)),
                              "initial_lesson_numbers": [i for i, pair in enumerate(lessons, 1) if pair == first],
                              "initial_directly_at_day_addresses": first[1] in ground, "reads": reads}
    require(native["V04-96"]["distinct_day_ground"] == 1
            and native["V04-96"]["initial_directly_at_day_addresses"]
            and native["V04-97"]["initial_lesson_numbers"] == [4]
            and not native["V04-97"]["initial_directly_at_day_addresses"], "direct and second-order placement stay distinct")

    later = doc["later_case"]
    stem, _ = later["day"]
    # Set the rotation with the attested stem upper alone, not the quoted passes.
    board = ops["board_for"](ring, later["stem_upper"], seats[stem])
    ground, uppers, lessons = frame(board, later["day"])
    require(all(beats[phase[a]] != phase[b] and beats[phase[b]] != phase[a] for a, b in lessons),
            "later case has no direct overcoming")
    remote = [upper for upper, _ in dict.fromkeys(lessons) if beats[phase[upper]] == phase[stem]]
    require(len(remote) == 1, "later case has a unique spirit overcoming the stem")
    passes = trace(board, remote[0])
    require(passes == later["observed_passes"], "later case passes predicted from stem upper")
    completion = classify(later["target_group"], passes, uppers, ring)
    require(completion["missing"] == [later["missing"]] and completion["exactly_one_missing_completed"]
            and not completion["full_three"], "later label requires the exact missing member")
    wrong_fill = classify(later["target_group"], passes, ["未", uppers[1]], ring)
    require(wrong_fill["any_address_member"] and not wrong_fill["exactly_one_missing_completed"],
            "duplicate member cannot fill a missing member")

    old = read(root / doc["previous_replay"])["synthetic_water_address_only"]
    old_control = classify("申子辰", old["passes"], old["day_address_upper"], ring)
    require(old_control["any_address_member"] and not old_control["exactly_one_missing_completed"],
            "previous isolated membership is not completion")
    return {"native": native,
            "later_text_case": {"label": later["native_label"], "rotation": ring.index(board["子"]),
                                "lessons": ["".join(pair) for pair in lessons], "passes": passes,
                                "day_ground": ground, "day_uppers": uppers, "unique_remote": remote[0],
                                "reads": completion, "not_a_historical_date": True},
            "feature_only_wrong_fill": wrong_fill, "reused_previous_synthetic": old_control,
            "native_day_address_only_attested": False, "later_rule_identical_to_native_rule_proven": False}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
