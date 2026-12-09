"""Separate the hour, initial transmission, and birth-root addresses."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, phase, seats, generals, ops):
    cycle = phase["branch_cycle"]
    types = phase["element_by_branch"] | dict(zip("甲乙丙丁戊己庚辛壬癸", "木木火火土土金金水水", strict=True))

    def over(a, b):
        return phase["overcomes"][types[a]] == types[b]

    def chart(c):
        stem, day_branch = c["day"]
        general = c["general"] if "general" in c else generals[c["month"] - 1]
        board = ops["board_for"](cycle, general, c["hour"])
        lessons = ops["four_lessons"](board, stem, seats[stem], day_branch)
        lower = list(dict.fromkeys(a for a, b in lessons if over(b, a)))
        upper = list(dict.fromkeys(a for a, b in lessons if over(a, b)))
        options = lower or upper
        parity = [b for b in options if cycle.index(b) % 2 == "甲乙丙丁戊己庚辛壬癸".index(stem) % 2]
        first = options[0] if len(options) == 1 else parity[0] if len(parity) == 1 else None
        hour_hit = over(c["hour"], stem)
        first_hit = over(first, stem) if first else None
        return board, {"day": c["day"], "hour": c["hour"], "general": general,
                       "lessons": [a + b for a, b in lessons], "lower_overcomes": lower, "upper_overcomes": upper,
                       "initial": first, "hour_overcomes_stem": hour_hit, "initial_overcomes_stem": first_hit,
                       "sky_over_hour_overcomes_stem": over(board[c["hour"]], stem),
                       "both_overcome_stem": hour_hit and first_hit, "hour_equals_initial": c["hour"] == first,
                       "both_overcome_day_branch": over(c["hour"], day_branch) and over(first, day_branch) if first else None,
                       "subsequent_ordinary_transmissions": first + board[first] + board[board[first]] if first else None}

    nw = doc["net"]
    base_board, base = chart(nw["old"])
    require(base_board[nw["old"]["initial_ground"]] == nw["old"]["initial"] == base["initial"] and
            base["both_overcome_stem"] and not base["sky_over_hour_overcomes_stem"], "old two reads and ground role")
    _, late = chart(nw["late"])
    require(late["initial"] == nw["late"]["initial"] and late["lessons"] == nw["late"]["lessons"]
            and late["both_overcome_stem"] and not late["hour_equals_initial"] and not late["both_overcome_day_branch"],
            "later documented separation of hour, use and day stem")
    same_board, hour_off = chart(nw["hour_off"])
    _, init_off = chart(nw["initial_off"])
    require(same_board == base_board and hour_off["initial_overcomes_stem"] and not hour_off["hour_overcomes_stem"],
            "hour probe must preserve the plate and initial")
    require(init_off["hour"] == base["hour"] and init_off["hour_overcomes_stem"] and not init_off["initial_overcomes_stem"],
            "initial probe must preserve the hour")

    prison = []
    prison_boards = []
    for c in doc["prison"]["old"]:
        board, row = chart(c)
        prison_boards.append(board)
        stem, day_branch = c["day"]
        root, mound, below = c["birth_root"], c["mound"], c["mound_ground"]
        require(board[below] == mound and board[root] == doc["prison"]["dipper"], "mound and birth-root addresses")
        prison.append(row | {"mound": mound, "mound_ground": below, "mound_is_overcome_from_below": over(below, mound),
                             "mound_season_state_reported": c["season_state"],
                             "dipper_over_birth_root": board[root], "birth_root": root,
                             "dipper_over_day_branch": board[day_branch] == doc["prison"]["dipper"],
                             "dipper_over_stem_seat": board[seats[stem]] == doc["prison"]["dipper"],
                             "mound_is_lesson_upper": any(x[0] == mound for x in row["lessons"]),
                             "mound_equals_ordinary_initial": row["initial"] == mound})
    a, b = prison
    require(prison_boards[0] == prison_boards[1], "equal boards do not imply equal lessons or use")
    require(a["mound_equals_ordinary_initial"] and not a["dipper_over_day_branch"] and
            not a["dipper_over_stem_seat"], "first example identifies birth root")
    require(not b["mound_equals_ordinary_initial"] and not b["mound_is_lesson_upper"],
            "second example must preserve the missing initial residual")

    c = doc["prison"]["late"]
    board, later = chart(c)
    require(board == prison_boards[0] and later["initial"] == c["initial"] and
            c["mound"] != later["initial"] and board[c["mound_ground"]] == c["mound"],
            "later case has distinct initial and mound")
    return {"batch": doc["batch"], "scope": "Only ordinary direct overcoming with unique parity when needed. No domain-wide type classifier.",
            "net": {"native": base, "same_board_hour_off": hour_off, "same_hour_initial_off": init_off,
                    "late_documented_unequal_hour_and_initial": late},
            "prison": {"original_cases": prison, "later_explicit_initial_not_mound": later,
                       "second_claim_as_initial_reproduced": False}}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    doc = load(Path(sys.argv[1]))
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    refs = doc["references"]
    out = replay(doc, load(root / refs["phase"])["experiment_inputs"], load(root / refs["seat"])["stem_seats"],
                 load(root / refs["generals"])["experiment_inputs"]["nominal_generals"],
                 runpy.run_path(str(root / refs["board"])))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
