"""Check the topology of named relations without rewriting discordant source clauses."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, root):
    refs = doc["references"]
    p = read(root / refs["phase"])["experiment_inputs"]
    ring, stems = p["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    ix = ring.index
    phase = p["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    seats = read(root / refs["seats"])["stem_seats"]
    ops = runpy.run_path(str(root / refs["board"]))
    generating = dict(zip("木火土金水", "火土金水木", strict=True))

    def over(a, b):
        return p["overcomes"][phase[a]] == phase[b]

    def plate(c, month_general=None):
        general = month_general or generals[c["month"] - 1]
        return ops["board_for"](ring, general, c["hour"])

    def follow(board, first):
        return first + board[first] + board[board[first]]

    def inspect(c, month_general=None):
        stem, db = c["day"]
        board = plate(c, month_general)
        lessons = ops["four_lessons"](board, stem, seats[stem], db)
        up, ud = lessons[0][0], lessons[2][0]
        l = list(dict.fromkeys(a for a, b in lessons if over(b, a)))
        h = list(dict.fromkeys(a for a, b in lessons if over(a, b)))
        return {"day":c["day"],"month":c["month"],"hour":c["hour"],
                "general":month_general or generals[c["month"] - 1],"rotation":ix(board["子"]),
                "lessons":["".join(x) for x in lessons],"unique_upper_branches":len({x[0] for x in lessons}),
                "all_upper_branches_yang":all(ix(x[0]) % 2 == 0 for x in lessons),
                "stem_address":seats[stem],"stem_upper":up,"day_branch_upper":ud,
                "day_branch_reaches_stem_address":up == db,
                "direct_lower_winners":l,"direct_upper_winners":h,
                "ordinary_remote_gate_open":not (l or h),
                "cross":{"branch_upper_strikes_bare_stem":over(ud, stem),
                         "stem_upper_strikes_bare_branch":over(up, db),
                         "upper_branches_strike_either_way":over(up, ud) or over(ud, up),
                         "stem_upper_generates_branch_upper":generating[phase[up]] == phase[ud]}}

    x = doc["zhuxu"]
    inner = x["crease_pair"]
    early, middle = inspect(x), inspect(x | {"hour":x["late_hour"]})
    early_plate, noon_plate = plate(x), plate(x | {"hour":x["late_hour"]})
    early_matches, late_matches = (b[inner["earth"]] == inner["sky"] for b in (early_plate,noon_plate))
    stem, db = x["day"]
    require(early["stem_upper"] == "子" and early_matches is False
            and not early["day_branch_reaches_stem_address"]
            and early["direct_lower_winners"] == [] and early["direct_upper_winners"] == ["戌","午"],
            "V04-88 manuscript hour does not support the claimed locations")
    require(over(stem, x["source_first"]) and x["source_first"] == db
            and not early["ordinary_remote_gate_open"], "V04-88 remote wording and ordinary gate differ")
    require(late_matches and middle["day_branch_reaches_stem_address"]
            and middle["direct_lower_winners"] == [x["source_first"]], "V04-88 parallel noon restores both placements")
    require(not over(inner["earth"], inner["sky"]) and
            generating[phase[inner["sky"]]] == phase[inner["earth"]] and
            inner["predicate_word"] == "下賊上", "V04-88 lettered nearest-pair tag remains a conflict")
    alternative_generals = []
    for g in ring:
        b = plate(x, g)
        if b[seats[stem]] == x["source_first"] and b[inner["earth"]] == inner["sky"]:
            alternative_generals.append(g)
    require(alternative_generals == ["子"], "V04-88 placement is fixed by phase difference, not unique physical clock")

    w = doc["wuyin"]
    original = inspect(w)
    board = plate(w)
    require(original["stem_upper"] == w["at_stem"] and original["day_branch_upper"] == w["at_branch"]
            and original["direct_lower_winners"] == [w["at_stem"]]
            and original["unique_upper_branches"] == 4, "V04-89 source positions and four distinct lesson tops")
    cross = original["cross"]
    require(cross["branch_upper_strikes_bare_stem"] and cross["stem_upper_strikes_bare_branch"]
            and not cross["upper_branches_strike_either_way"] and cross["stem_upper_generates_branch_upper"],
            "V04-89 true cross cannot be replaced with top-versus-top")
    control = inspect(w | {"hour":w["control_hour"]})
    require(original["all_upper_branches_yang"] and control["all_upper_branches_yang"]
            and not control["cross"]["branch_upper_strikes_bare_stem"]
            and not control["cross"]["stem_upper_strikes_bare_branch"], "V04-89 parity-only false positive")
    passes = follow(board,w["at_stem"])
    literal = follow(board,w["explicit_late_line_first"])
    require(passes == w["at_stem"] + w["mid"] + w["end"] and set(passes) == set(w["group_in_text"])
            and literal != passes and set(literal) != set(w["group_in_text"]),
            "V04-89 repeated late-line label fails the chain and named triad")
    earlier = read(root / refs["same_board"])["source_examples"]["V04-82"]
    require((original["lessons"],passes,original["rotation"]) ==
            (earlier["lessons"],earlier["sky_passes"],earlier["rotation"]),
            "V04-89 different month-hour keys retain the earlier plate")

    return {"scope":"Textual address and relation replay, no reconstructed historical birth or prediction.",
            "V04-88":{"manuscript":early,"parallel_noon":middle,
                      "crease_actual_upper":{"manuscript":early_plate[inner["earth"]],"noon":noon_plate[inner["earth"]]},
                      "crease_clause_lower_over_upper":False,
                      "general_needed_if_manuscript_hour_held":alternative_generals,
                      "noon_upper_addresses":
                          {"stem_upper":noon_plate[seats[stem]],"day_branch_upper":noon_plate[db]}},
            "V04-89":{"native":original,"synthetic_parity_only":control,"computable_passes":passes,
                      "forcing_late_line_literal":literal,"matches_earlier_V04_82":True}}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
