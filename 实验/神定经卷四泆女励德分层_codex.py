"""Replay native officer assignments and a gate relative to the nobleman's orientation."""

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
    phase_data = read(root / refs["phase"])["experiment_inputs"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    seats = read(root / refs["seats"])["stem_seats"]
    guard = read(root / refs["officers"])
    direction_half = read(root / refs["officer_check"])["direction_half"]
    ops = runpy.run_path(str(root / refs["board"]))
    ring = phase_data["branch_cycle"]
    idx = ring.index
    phase = phase_data["element_by_branch"] | dict(zip("甲乙丙丁戊己庚辛壬癸", "木木火火土土金金水水", strict=True))
    generates = dict(zip("木火土金水", "火土金水木", strict=True))
    overcomes = phase_data["overcomes"]
    offsets = {x["offset"] % len(ring): x for x in guard["officers"]}

    def cast(case):
        stem, branch = case["day"]
        general = case.get("general") or generals[case["month"] - 1]
        board = ops["board_for"](ring, general, case["hour"])
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        gate, chosen = ops["select_initial"](lessons, phase, overcomes)
        first, support = chosen or (None, None)
        passes = first + board[first] + board[board[first]] if first else None
        return board, lessons, {"general":general, "hour":case["hour"],
                                "delta":(idx(general) - idx(case["hour"])) % len(ring),
                                "lessons":["".join(x) for x in lessons], "selection":gate,
                                "first":first, "support":support, "passes":passes}

    def anchors(day):
        row = next(x for x in guard["grouped_noble_anchors"] if day[0] in x[0])
        return row[2], row[4]

    def place(board, anchor, query, force_direction=None):
        ground = next(g for g, sky in board.items() if sky == anchor)
        direction = (1 if ground in direction_half else -1) if force_direction is None else force_direction
        found = [offsets[(idx(q) - idx(anchor)) * direction % len(ring)] for q in query]
        return {"noble_sky":anchor, "noble_ground":ground, "direction":direction,
                "positions":[{"sky":q, "officer":x["name"], "offset":x["offset"],
                              "side":"front" if x["offset"] > 0 else
                              "back" if x["offset"] < 0 else "center"}
                             for q, x in zip(query, found, strict=True)]}

    def names(placement):
        return [row["officer"] for row in placement["positions"]]

    s = doc["significators"]
    a = s["old"]
    board, _, chart = cast(a)
    require((chart["first"], chart["support"], chart["passes"][-1]) ==
            (a["initial"], a["support"], a["last"]), "V04-76 source branch addresses")
    layouts = {name:place(board, anchor, chart["passes"]) for name, anchor in
               zip(("first_anchor", "second_anchor"), anchors(a["day"]), strict=True)}
    endpoint_hits = []
    for anchor in ring:
        for direction in (1, -1):
            candidate = place(board, anchor, chart["passes"], direction)
            assigned = names(candidate)
            if [assigned[0], assigned[-1]] == a["endpoint_officers"]:
                endpoint_hits.append(candidate)
    require(endpoint_hits == [layouts["first_anchor"]], "V04-76 unique endpoint placement")
    reconstructed = names(endpoint_hits[0])
    middle = s["prose_middle"]["officer"]
    require(reconstructed[1] != middle, "V04-76 prose middle must not be silently matched")
    later, _, late_chart = cast(s["later_repeat"])
    require(later == board and late_chart["passes"] == s["later_repeat"]["passes"]
            and reconstructed == s["later_repeat"]["officers"], "V04-76 later repeated chart")

    def relation(first, second):
        if first == second:
            return "same"
        for name, relation_map in (("generates", generates), ("overcomes", overcomes)):
            if relation_map[first] == second:
                return "forward_" + name
            if relation_map[second] == first:
                return "reverse_" + name
        raise ValueError("unknown phase pair")

    officer_elements = {row["name"]:row["element"] for row in guard["officers"]}
    x, y, z = chart["passes"]
    generation_checks = {
        "initial_lesson_upper_to_lower":relation(phase[x], phase[chart["support"]]),
        "sky_branch_first_to_middle":relation(phase[x], phase[y]),
        "sky_branch_middle_to_last":relation(phase[y], phase[z]),
        "sky_branch_first_to_last":relation(phase[x], phase[z]),
        "officer_first_to_last":relation(officer_elements[reconstructed[0]], officer_elements[reconstructed[-1]]),
    }
    require(generation_checks["officer_first_to_last"] == "forward_generates"
            and generation_checks["initial_lesson_upper_to_lower"] == "reverse_overcomes",
            "V04-76 two different meanings of upper/lower")

    p = doc["positions"]

    def read_position(case, anchor, force_direction=None):
        board, lessons, chart = cast(case)
        first_lookup = "".join(lessons[i][0] for i in (0, 2))
        second_lookup = "".join(lessons[i][0] for i in (1, 3))
        assigned = place(board, anchor, first_lookup + second_lookup, force_direction)
        sides = [row["side"] for row in assigned["positions"]]
        return chart | assigned | {
            "first_lookup":first_lookup, "second_lookup":second_lookup,
            "first_lookup_sides":sides[:2], "second_lookup_sides":sides[2:],
            "first_lookup_branch_parities":[idx(x) % 2 for x in first_lookup],
            "second_lookup_branch_parities":[idx(x) % 2 for x in second_lookup],
            "ground_door":assigned["noble_ground"] in p["door"],
            "sky_value_is_door_branch":anchor in p["door"],
            "reversed_roles":sides == ["back", "back", "front", "front"],
        }

    b = p["old"]
    original = read_position(b, anchors(b["day"])[0])
    require(original["noble_sky"] == b["noble"] and original["noble_ground"] == b["noble_ground"],
            "V04-77 source named anchor and ground")
    require(original["first"] == b["initial"] and original["first_lookup"] == b["first_lookup"]
            and original["second_lookup"] == b["second_lookup"] and original["reversed_roles"]
            and original["ground_door"] and not original["sky_value_is_door_branch"],
            "V04-77 source positions and selection")
    require(set(original["first_lookup_branch_parities"]) ==
            set(original["second_lookup_branch_parities"]) == {0, 1}, "V04-77 roles are not branch parity")
    forced = read_position(b, b["noble"], 1)
    require(not forced["reversed_roles"] and forced["first_lookup_sides"] == ["front"] * 2
            and forced["second_lookup_sides"] == ["back"] * 2, "V04-77 fixed direction control")
    second = read_position(b, anchors(b["day"])[1])
    require(not second["ground_door"], "V04-77 alternative anchor misses door")
    later_case = p["later_same_board"]
    late_repeat = read_position(later_case, b["noble"])
    require(cast(b)[0] == cast(later_case)[0] and late_repeat["passes"] == later_case["passes"]
            and late_repeat["positions"] == original["positions"], "V04-77 late case is a re-key, not a new board")
    synthetic = read_position(p["synthetic_gate_only"], b["noble"])
    another = p["later_other_case"]
    late_other = read_position(another, anchors(another["day"])[0])
    require(late_other["lessons"] == another["lessons"] and
            late_other["noble_ground"] == another["noble_ground"], "V04-77 other late example")
    for control in (synthetic, late_other):
        require(control["ground_door"] and not control["reversed_roles"]
                and control["first_lookup_sides"] == control["second_lookup_sides"] == ["back"] * 2,
                "V04-77 a door can hold both groups behind")

    return {"scope":"Two native teaching charts; no civil date, solar horizon, or predictive outcome.",
            "V04-76":{"native":chart, "placements":layouts, "endpoint_candidates_tested":2 * len(ring),
                      "endpoint_hits":endpoint_hits, "serial_middle_matches_prose":False,
                      "prose_middle_officer":middle, "phase_readings":generation_checks,
                      "later_repeat":late_chart, "later_repeat_officers":reconstructed},
            "V04-77":{"native":original, "force_positive":forced, "alternative_anchor":second,
                      "synthetic_gate_only":synthetic, "late_rekey":late_repeat,
                      "late_distinct_example":late_other}}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
