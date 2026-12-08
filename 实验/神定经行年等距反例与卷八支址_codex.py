"""Test the joined trajectory hypothesis and the separate downstream plate."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(doc, earlier_age, noble_rules, board_for):
    stems = "甲乙丙丁戊己庚辛壬癸"
    ring = "子丑寅卯辰巳午未申酉戌亥"
    cycle = [stems[i % 10] + ring[i % 12] for i in range(60)]
    age = doc["age_loci"]
    s0, a11, a21 = age["female_start"], age["printed_lower_volume"]["age_11"], age["ms_volume_eight"]["age_21_primary"]
    alternate = age["ms_volume_eight"]["conditional_alternate"]
    origin = age["printed_lower_volume"]["origin_age"]

    def progress(start, start_age, target_age, step):
        return cycle[(cycle.index(start) + (target_age - start_age) * step) % len(cycle)]

    v2_steps = [k for k in range(60) if progress(s0, origin, 11, k) == a11]
    common_steps = [k for k in v2_steps if progress(s0, origin, 21, k) == a21]
    hits21 = {progress(s0, origin, 21, k) for k in v2_steps}
    require(v2_steps and not common_steps and hits21 == {"壬辰"},
            "equal ten-year intervals exclude every constant stride for the joined main examples")
    require(all(progress(s0, row["age_origin"], 21, row["direction"]) == row["predicted"]
                for row in earlier_age["female"]), "match archived partition at age 21")
    require(progress(s0, age["ms_volume_eight"]["origin_age"], 21, -1) == alternate
            and progress(s0, origin, 21, -1) == a21,
            "the two stated origins lead to the two different branches at age 21")

    addresses = {b: [symbol for symbol in cycle if symbol[1] == b] for b in ring}
    require(all(len(xs) == 5 for xs in addresses.values())
            and all(stems.index(g) % 2 == ring.index(z) % 2 for g, z in cycle),
            "a branch loses the stem within each five-member class but preserves stem parity")

    case = doc["native_board"]
    board = board_for(ring, case["general"], case["hour"])
    offices = {o["offset"] % 12: o["name"] for o in noble_rules["officers"]}
    native_noble = case["noble_from_text"]
    reads = case["expected_pairs"]

    def assignment(sky_origin, direction):
        return [offices[(direction * (ring.index(upper) - ring.index(sky_origin))) % 12] for upper, _ in reads]

    matching = [[q, d] for q in ring for d in (-1, 1) if assignment(q, d) == [name for _, name in reads]]
    require(matching == [[native_noble, case["direction"]]]
            and board[case["natal_address"]] == case["explicit_natal_upper"], "local arrangement and natal check")
    native_earth = next(lower for lower, upper in board.items() if upper == native_noble)
    for group, _, day, _, night in noble_rules["grouped_noble_anchors"]:
        if case["day"][0] in group:
            break
    else:
        raise ValueError("missing day stem group")
    variant_arms = [{"sky_origin":q, "direction":d, "officers":assignment(q,d)}
                    for q in (day, night) for d in (-1, 1)]
    require(all(a["officers"][0] != "天空" for a in variant_arms), "generic 乙 day-night anchors both fail")

    return {
        "scope":"Book-internal age arithmetic and address classification. No prediction of sex, no dated physical chart.",
        "joined_female_stride_test":{"age_11_matching_strides_mod60":v2_steps,
            "age_21_forced_by_age_11_under_joined_fixed_stride":sorted(hits21),
            "strides_fitting_both_main_examples":common_steps,
            "volume_2_reverse_age_11":progress(s0, origin, 11, -1),
            "volume_8_reverse_age_21_from_stated_age_two":progress(s0, 2, 21, -1),
            "volume_8_reverse_age_21_from_age_one":progress(s0, 1, 21, -1)},
        "branch_projection":{"preimages_per_branch":{b:len(xs) for b,xs in addresses.items()},
            "parity_changes_when_switching_from_stem_to_branch":0,
            "example_addresses":{"子":addresses["子"],"丑":addresses["丑"]}},
        "natal_annual_in_one_plate":{"general_on_event_hour":board[case["hour"]],
            "natal":{"address":case["natal_address"],"upper":board[case["natal_address"]],"upper_text_attested":True},
            "annual":{"address":case["annual_address"],"upper":board[case["annual_address"]],"upper_text_attested":False},
            "matching_sky_origin_and_direction":matching,"noble_earth_address":native_earth,
            "generic_anchor_controls":variant_arms,"actual_age":case["chronological_age"]},
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    refs = doc["references"]
    out = run(doc, load(root / refs["previous_age"]), load(root / refs["previous_noble"]), ops["board_for"])
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
