"""Replay four attested examples, keeping output and chapter classification distinct."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, cfg, frozen, ops):
    stems, cycle = "甲乙丙丁戊己庚辛壬癸", cfg["branch_cycle"]
    phase = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    beats, seats = cfg["overcomes"], doc["stem_seats"]
    stored = {(stems[r["d"]] + cycle[r["b"]], r["k"]): r for r in frozen["rows"]}
    well_address = {"未": "亥", "丑": "巳"}

    def rotate(x, n):
        return cycle[(cycle.index(x) + n) % 12]

    def setup(day, k):
        stem, branch = day
        board = ops["board_for"](cycle, cycle[k], cycle[0])
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        low = [u for u, d in lessons if beats[phase[d]] == phase[u]]
        high = [u for u, d in lessons if beats[phase[u]] == phase[d]]
        return board, lessons, low, high

    def well(board, stem, branch):
        return board[well_address[branch]] + board[branch] + board[seats[stem]]

    def special(board, stem, branch):
        require(seats[stem] == branch, "八專 requires coincident roots")
        rigid = stems.index(stem) % 2 == 0
        start = board[seats[stem]] if rigid else board[board[branch]]
        return rotate(start, 2 if rigid else -2) + board[branch] * 2, start

    def old(day, k):
        row = stored[(day, k)]
        return row["kind"], "".join(cycle[i] for i in row["t"])

    results = []
    for c in doc["native_cases"]:
        stem, branch = c["day"]
        ident, k = c["id"], c["offset"]
        board, lessons, low, high = setup(c["day"], k)
        if c["general"] is not None:
            require(board == ops["board_for"](cycle, c["general"], c["hour"]), ident + ": input offset")
        written = ["".join(row) for row in lessons]
        require(c.get("lessons", written) == written, ident + ": written lessons")
        mode = c["rule"]
        meta = {}
        if mode == "返吟無克":
            require(k == 6 and not (low or high) and seats[stem] != branch, ident + ": well gate")
            require(well_address[branch] == c["address"], ident + ": explicit anchor")
            three = well(board, stem, branch)
            meta["ground_address"] = well_address[branch]
            meta["wrong_halfturn_anchor_initial"] = board[board[branch]]
            meta["direct_horse_initial"] = "巳" if branch in "亥卯未" else "亥"
            require(meta["wrong_halfturn_anchor_initial"] != three[0] == meta["direct_horse_initial"],
                    ident + ": distinct anchor, same horse output")
        elif mode == "返吟有克":
            require(k == 6 and len(set(low or high)) == 1, ident + ": single winning direct candidate")
            first = (low or high)[0]
            three = first + board[first] + board[board[first]]
        else:
            require(mode == "八專無克" and not (low or high), ident + ": overlap gate")
            three, start = special(board, stem, branch)
            meta["inclusive_count_start"] = start
            meta["exclusive_count_initial_negative"] = rotate(start, 3)
            meta["terminal_equals_initial_negative"] = three[:2] + three[0]
            meta["attested_officers"] = c["officers"]
            meta["meets_later_name_condition"] = bool(set(c["officers"]) & {"天后", "六合", "玄武"})
            require(meta["exclusive_count_initial_negative"] != three[0]
                    and meta["terminal_equals_initial_negative"] != three and not meta["meets_later_name_condition"],
                    ident + ": count, tail and late name controls")
        first = three[0]
        ordinary = first + board[first] + board[board[first]]
        frozen_kind, frozen_passes = old(c["day"], k)
        require(three == c["observed_passes"] == frozen_passes, ident + ": passes")
        require((ordinary == three) == (mode == "返吟有克"), ident + ": ordinary mapping comparison")
        results.append({"id": ident, "day": c["day"], "mode_from_text": mode, "lessons": written,
                        "lower_over_upper": low, "upper_over_lower": high, "replayed_passes": three,
                        "source_passes": c["observed_passes"], "ordinary_iteration": ordinary,
                        "frozen_kind": frozen_kind, "frozen_passes": frozen_passes, **meta})

    shared = {stem + seat for stem, seat in seats.items() if stems.index(stem) % 2 == cycle.index(seat) % 2}
    require(shared == set(doc["bazhuan_day_list"]), "five legal coincident stem seats")
    listed = []
    for day in doc["fanyin_no_direct_list"]:
        stem, branch = day
        board, _, low, high = setup(day, 6)
        require(not (low or high), day + ": native listed as no direct overcoming")
        overlap = day in shared
        require(overlap == (day in doc["overlap_bazhuan"]), day + ": chapter's classification")
        if overlap:
            three, start = special(board, stem, branch)
            frozen_kind, frozen_passes = old(day, 6)
            require(three == well(board, stem, branch) == frozen_passes and frozen_kind == "反吟无克",
                    day + ": same triple, different classification")
            listed.append({"day": day, "native_label": "八專", "frozen_kind": frozen_kind,
                           "yin_count_start": start, "bazhuan_inferred_passes": three,
                           "well_countermodel_passes": well(board, stem, branch),
                           "native_passes_not_attested": True})
    return {"scope": "Four manuscript examples, with two labeled overlap inferences; no complete table rerun.",
            "native_cases": results, "fanyin_no_direct_list_checked": doc["fanyin_no_direct_list"],
            "overlaps_without_independent_passes": listed}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    cfg = load(root / refs["phase"])["experiment_inputs"]
    frozen = load(root / refs["frozen"])
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc, cfg, frozen, ops), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
