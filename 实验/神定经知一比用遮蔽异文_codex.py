"""Compare the raw lesson variants before and after the native parity gate."""

import json
from pathlib import Path
import runpy
import sys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(doc, old, ops):
    cfg, target = old["experiment_inputs"], doc["case"]
    ring, stems = cfg["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    idx = ring.index
    phase = cfg["element_by_branch"] | cfg["element_by_stem"]
    beats = cfg["overcomes"]
    board = ops["board_for"](ring, target["general"], target["hour"])
    stem = target["stem"]
    for c in cfg["cases"]:
        require(ops["reproduces"](c, ops["reassemble"](cfg, c)), f"previous lesson control {c['id']}")

    def opposite_view(address):
        return ring[(idx(address) + 6) % len(ring)]

    def from_drawn_labels(b, reversed_view):
        return {opposite_view(k): opposite_view(v) for k, v in b.items()} if reversed_view else b

    def trace(lessons, b, stem_address):
        lower_win = [u for u, l in lessons if beats[phase[l]] == phase[u]]
        upper_win = [u for u, l in lessons if beats[phase[u]] == phase[l]]
        active = lower_win or upper_win
        compatible = [u for u in active if idx(u) % 2 == stems.index(stem) % 2]
        selected = active[0] if len(active) == 1 else compatible[0] if len(compatible) == 1 else None
        return {
            "lessons": ["".join(x) for x in lessons], "actual_stem_address": stem_address,
            "lower_over_upper": lower_win, "upper_over_lower": upper_win, "parity_compatible": compatible,
            "selected": selected, "transmissions": [selected, b[selected], b[b[selected]]] if selected else None,
        }

    def reconstructed(b, address):
        return trace(ops["four_lessons"](b, stem, address, target["day_branch"]), b, address)

    labels = reconstructed(board, cfg["stem_address_candidate"][stem])
    raw_shen = trace(target["literal_shen_lessons"], board, None)
    shen_as_address = reconstructed(board, "申")
    wrong_time = ops["board_for"](ring, target["general"], opposite_view(target["hour"]))
    turn_over = from_drawn_labels(board, True)
    require(turn_over == board, "whole-view change must preserve the labelled rotation")
    require(all(board[lower] == upper for upper, lower in target["prose_readings"]), "both read-back prose claims")
    require(not all(board[lower] == upper for upper, lower in target["previous_prose_readings"]), "previous misreading fails")
    require(labels["lessons"] == target["written_lessons"] and labels["lower_over_upper"] == target["expected_lower_over_upper"],
            "first lesson typed as day stem preserves source two lower wins")
    require(labels["transmissions"] == raw_shen["transmissions"] == target["expected_transmissions"]
            and len(raw_shen["lower_over_upper"]) == 3, "parity can conceal a third lower win")
    require(shen_as_address["lessons"][0] != raw_shen["lessons"][0] and wrong_time != board,
            "do not confuse the written lower label, the grid address and the hour key")

    return {"scope":"One native Zhiyi example with prior controls; no inferred date; no text updated from arithmetic.",
            "previous_controls_passed":[c["id"] for c in cfg["cases"]],
            "identity_relations_after_whole_view_turn":turn_over == board,
            "prose_checks":[{"quoted":u + l, "actual":board[l] + l} for u,l in target["prose_readings"]],
            "prior_miscopied_relations":[{"quoted":u + l, "actual":board[l] + l} for u,l in target["previous_prose_readings"]],
            "typed_as_day_stem":labels, "literal_shen_as_element_label_only_not_a_coherent_board":raw_shen,
            "put_stem_at_shen":shen_as_address,
            "incorrect_turn_rekeys_only_hour":reconstructed(wrong_time, cfg["stem_address_candidate"][stem])}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = read_json(Path(sys.argv[1]))
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    out = run(doc, read_json(root / doc["references"]["mechanics"]), ops)
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
