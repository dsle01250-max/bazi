"""Replay native cases and distinguish monthly labels from day addresses and officers."""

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
    guard = read(root / refs["officers"])
    officer_names = {row["offset"] % 12: row["name"] for row in guard["officers"]}
    forward_half = read(root / refs["officer_check"])["direction_half"]

    def chart(day, month, hour, source_first=None):
        stem, branch = day
        general = generals[month - 1]
        board = ops["board_for"](ring, general, hour)
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        unique = list(dict.fromkeys(lessons))
        gate, first = ops["select_initial"](unique, phase, beats)
        from_text = False
        if first is None:
            lower = [(u, l) for u, l in unique if beats[phase[l]] == phase[u]]
            upper = [(u, l) for u, l in unique if beats[phase[u]] == phase[l]]
            candidates = lower or upper
            require(source_first is not None and tuple(source_first) in candidates, "textual selection must be a live candidate")
            first = tuple(source_first)
            gate = "lower_over_upper" if lower else "upper_over_lower"
            from_text = True
        else:
            candidates = [first]
        u = first[0]
        return board, gate, first, {"nominal_month_general": general, "rotation": ring.index(board["子"]),
                                    "lessons": ["".join(pair) for pair in lessons],
                                    "passes": u + board[u] + board[board[u]],
                                    "day_uppers": [board[seats[stem]], board[branch]],
                                    "first_candidates": ["".join(pair) for pair in candidates],
                                    "first_selected_from_text": from_text}

    by_id, cycles, boards = {}, {}, {}
    for c in doc["cases"]:
        key, step = c["cycle"]
        cycles[c["id"]] = "".join(ring[(ring.index(key) + n * step) % 12] for n in range(12))
        board, gate, first, result = chart(c["day"], c["month"], c["hour"], c["first"])
        require(gate == c["gate"] and list(first) == c["first"], c["id"] + " source landing and direction")
        require(result["passes"] == c["passes"], c["id"] + " source transmission order")
        marker = cycles[c["id"]][c["month"] - 1]
        require(marker == first[0] == result["day_uppers"][1] != result["day_uppers"][0],
                c["id"] + " first and branch upper coincide, not stem upper")
        require(c["personal_upper"] is None, "no substitution for unattested personal address")
        do = {"first": True, "stem_upper": False, "branch_upper": True, "personal_upper": None}
        candidates, matched = [], None
        if c["first_officer"] is not None:
            require(c["id"] == "V04-100", "no officer supplied in V04-101")
            stem = c["day"][0]
            row = next(r for r in guard["grouped_noble_anchors"] if stem in r[0])
            for sky in (row[2], row[4]):
                ground = next(lower for lower in ring if board[lower] == sky)
                way = 1 if ground in forward_half else -1
                officer = officer_names[(ring.index(first[0]) - ring.index(sky)) * way % 12]
                candidates.append({"sky": sky, "ground": ground, "direction": way, "first_officer": officer})
            match = [a for a in candidates if a["first_officer"] == c["first_officer"]]
            require(len(match) == 1, "only one noble placement recovers attested White Tiger")
            matched = match[0]
        result.update({"monthly_marker": marker, "hits": do, "officer_as_written": c["first_officer"],
                       "officer_candidates": candidates, "officer_match": matched,
                       "distinct_triggers_validated": False})
        by_id[c["id"]], boards[c["id"]] = result, board

    require(by_id["V04-100"]["first_candidates"] == ["未亥", "卯未"] and by_id["V04-100"]["first_selected_from_text"]
            and not by_id["V04-101"]["first_selected_from_text"], "do not claim unique initial for both cases")
    require([cycles[k][:4] for k in ("V04-100", "V04-101")] == ["未辰丑戌", "酉午卯子"],
            "month two separates reverse cycle from forward reading")
    mixed = read(root / doc["flight_replay"])["month_profiles"]["soul_keys"]
    coincidences = {c: [i for i, (a, b) in enumerate(zip(mixed, x, strict=True), 1) if a == b]
                    for c, x in cycles.items()}
    require(coincidences == {"V04-100": [3, 6, 9, 12], "V04-101": []},
            "flight and both four-position cycles do not have the same month profile")

    ctrl = doc["synthetic"]
    c = next(r for r in doc["cases"] if r["id"] == ctrl["base_day_case"])
    board, _, first, same = chart(c["day"], ctrl["month"], ctrl["hour"])
    marker = cycles[c["id"]][ctrl["month"] - 1]
    hit_bare = c["day"][1] == marker
    hit_upper = marker in (first[0], *same["day_uppers"])
    require(board == boards[c["id"]] and same["passes"] == by_id[c["id"]]["passes"]
            and hit_bare and not hit_upper, "same-chart control separates bare branch from its upper")
    return {"native": by_id, "twelve_month_cycles": cycles, "flight_coincidences": coincidences,
            "synthetic_same_chart": {**same, "marker": marker, "bare_branch_hit": hit_bare,
                                     "upper_or_initial_hit": hit_upper, "personal_upper": None,
                                     "native_example": False}}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
