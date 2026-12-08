"""Replay the native location example and test when shared tables can substitute."""

import json
from pathlib import Path
import runpy
import sys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))["experiment_inputs"]


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(d, core, de, make_board):
    branches = core["branch_cycle"]
    phase = core["element_by_branch"]
    beats = core["overcomes"]
    stems = d["stems"]

    def incoming_candidates(key_cycle, key_phase):
        return {
            k: [b for j, b in enumerate(branches) if beats[phase[b]] == key_phase[k]
                and (i - j) % 2 == 0]
            for i, k in enumerate(key_cycle)
        }

    def supported(table, candidates):
        return [k for k, value in table.items() if value in candidates[k]]

    xing = dict(zip(stems, d["stem_xing"], strict=True))
    gui = dict(zip(stems, d["stem_gui"], strict=True))
    branch_gui = dict(zip(branches, d["branch_gui"], strict=True))
    stem_phase = dict(zip(stems, d["stem_elements"], strict=True))
    stem_candidates = incoming_candidates(stems, stem_phase)
    branch_candidates = incoming_candidates(branches, phase)
    full_v01 = d["branch_xing_v01_explicit_directed"]
    supplemented_v01 = set(full_v01 + [d["branch_xing_v01_unordered"], d["branch_xing_v01_unordered"][::-1]])
    raw_v04 = set(d["branch_xing_v04_written_edges"])
    bad_keys = {b: sorted(pair[1] for pair in raw_v04 if pair[0] == b)
                for b in branches if sum(pair[0] == b for pair in raw_v04) != 1}
    six = {k: v for a, b in de["six_combination_pairs"] for k, v in ((a, b), (b, a))}
    harm = {k: v for a, b in d["harm_pairs"] for k, v in ((a, b), (b, a))}
    def oppose(b):
        return branches[(branches.index(b) + 6) % len(branches)]

    harm_matches = [b for b in branches if oppose(six[b]) == harm[b]]
    case = d["case"]
    general = core["month_general"][case["month"]]

    def read_case(direction):
        board = make_board(branches, general, case["hour"], direction)
        inv = {sky: earth for earth, sky in board.items()}
        return {
            "positive_xing_earth": inv[case["positive_xing_sky"]],
            "positive_de_earth": inv[case["positive_de_sky"]],
            "if_replace_positive_xing_with_stem_xing": inv[xing[case["day_stem"]]],
            "if_use_negative_xing_ground_directly": case["negative_xing_ground"],
        }

    result, reverse = read_case(1), read_case(-1)
    dominance = [
        row | {"plain_element_clash_predicts": "de" if beats[row["de"]] == row["xing"] else
               "xing" if beats[row["xing"]] == row["de"] else None}
        for row in d["phase_dominance_examples"]
    ]
    require(xing == gui and len(supported(xing, stem_candidates)) == 10, "identical stem lookup")
    require(len(supported(branch_gui, branch_candidates)) == 12, "branch ghost checks")
    require(stem_candidates["壬"] == branch_candidates["子"] and xing["壬"] != branch_gui["子"],
            "two equal-type inputs separate")
    require(len(harm_matches) == 12, "harm layout")
    require(supplemented_v01 - raw_v04 == {"子卯"} and raw_v04 - supplemented_v01 == {"午卯"}
            and bad_keys == {"子": [], "午": ["午", "卯"]}, "exact graph differences")
    expected = (case["search_for_fugitive_at"], case["search_for_maid_at"])
    require((result["positive_xing_earth"], result["positive_de_earth"]) == expected, "native source")
    require((reverse["positive_xing_earth"], reverse["positive_de_earth"]) != expected
            and all(result[k] != expected[0] for k in result if k.startswith("if_")), "wrong selector controls")
    require([r["stated_dominates"] == r["plain_element_clash_predicts"] for r in dominance]
            == [True, False], "retain earth-versus-wood counterexample")
    return {
        "scope": "Local textual replay; role selection and unresolved contradictions remain source-bound.",
        "stem_xing_equals_stem_gui": xing == gui,
        "incoming_same_parity_candidates_stem": stem_candidates,
        "incoming_same_parity_candidates_branch_gui": branch_candidates,
        "stem_xing_vs_branch_gui_yang_water": {"壬": xing["壬"], "子": branch_gui["子"]},
        "harm_keys_matching_combination_then_opposition": harm_matches,
        "branch_xing_p031_with_mutual_pair_supplemented": sorted(supplemented_v01),
        "branch_xing_p114_missing": sorted(supplemented_v01 - raw_v04),
        "branch_xing_p114_added": sorted(raw_v04 - supplemented_v01),
        "branch_xing_p114_non_functional_keys": bad_keys,
        "case_input": case,
        "source_replay": result,
        "reverse_rotation_control": reverse,
        "dominance_comparison": dominance,
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    index = Path(sys.argv[1])
    book = index.parents[1]
    script = Path(__file__).with_name("神定经五性原例四课复装_codex.py")
    result = run(read_json(index), read_json(book / "v01-c" / "证据索引.json"),
                 read_json(book / "v01-f" / "证据索引.json"), runpy.run_path(str(script))["board_for"])
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
