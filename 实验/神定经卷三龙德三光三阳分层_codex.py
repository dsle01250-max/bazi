"""Check three named cases without using trigrams or auspicious labels to choose a transmission."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, cfg, guards, seats, earlier, ops):
    cycle = cfg["branch_cycle"]
    stems = "甲乙丙丁戊己庚辛壬癸"
    elements = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    beats = cfg["overcomes"]
    generates = dict(zip("木火土金水", "火土金水木", strict=True))
    officers = {t["offset"] % 12: t["name"] for t in guards["officers"]}
    officer_phase = {t["name"]: t["element"] for t in guards["officers"]}

    def ordinary(lessons):
        low = [u for u, d in lessons if beats[elements[d]] == elements[u]]
        high = [u for u, d in lessons if beats[elements[u]] == elements[d]]
        winners = set(low or high)
        require(len(winners) == 1, f"direct selection has distinct candidates: {low}, {high}")
        return next(iter(winners)), low, high

    def chain(board, first):
        return first + board[first] + board[board[first]]

    def name_officers(passes, anchor, direction):
        return [officers[(direction * (cycle.index(p) - cycle.index(anchor))) % 12] for p in passes]

    def place_officers(case, board, passes):
        anchors = next(row for row in guards["grouped_noble_anchors"] if case["day"][0] in row[0])
        options = []
        for label, anchor in (("旦", anchors[2]), ("暮", anchors[4])):
            ground = next(g for g,t in board.items() if t == anchor)
            options.extend({"noble_key": label, "sky": anchor, "earth": ground, "index_sign": sign,
                            "officers": name_officers(passes, anchor, sign)} for sign in (1, -1))
        surviving = [test for test in options if test["officers"] == case["officers"]]
        require(len(surviving) == 1, case["id"] + ": placement")
        return surviving[0], options

    def kin(stem, passes):
        e = elements[stem]
        return ["兄弟" if elements[u] == e else
                "父母" if generates[elements[u]] == e else
                "子孫" if generates[e] == elements[u] else
                "妻財" if beats[e] == elements[u] else "官鬼" for u in passes]

    out = []
    for c in doc["cases"]:
        ident, (stem, branch) = c["id"], c["day"]
        board = ops["board_for"](cycle, c["general"], c["hour"])
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        calculated = ["".join(r) for r in lessons]
        first, low, high = ordinary(lessons)
        three = chain(board, first)
        require(three == c["written_passes"], ident + ": transmissions")
        fitted, options = place_officers(c, board, three)
        base = {"id": ident, "day": c["day"], "written_lessons": c["written_lessons"],
                "replayed_lessons": calculated, "ordinary_lower_over_upper": low,
                "ordinary_upper_over_lower": high, "ordinary_passes": three,
                "officer_placements_tested": options, "officer_placement_survivor": fitted}
        if ident == "V03-49":
            require(calculated == c["written_lessons"] and not low and high == ["巳", "巳"], ident + ": one unique upper")
            year_branch = c["year"][1]
            require(first == year_branch == fitted["sky"] == c["general"]
                    and fitted["earth"] == branch == c["hour"], ident + ": role conflation")
            base.update({"year_branch": year_branch, "year_priority_passes": chain(board, year_branch),
                         "native_case_distinguishes_year_priority": False})
        elif ident == "V03-50":
            mismatches = [i for i,(a,b) in enumerate(zip(c["written_lessons"], calculated, strict=True), 1) if a != b]
            literal, literal_low, literal_high = ordinary(c["written_lessons"])
            require(mismatches == [3] and calculated[2] == "戌申" and literal == first,
                    ident + ": deliberate lesson mismatch does not move the use")
            ground = c["printed_use_ground"]
            require(board[ground] == first and beats[elements[ground]] == elements[first],
                    ident + ": explicit ground overcomes selected sky")
            require(c["season"] == "秋", ident + ": seasonal example only")
            pairings = {"day_stem_and_branch":[elements[z] for z in c["day"]],
                        "selected_spirit_and_officer":[elements[first], officer_phase[c["officers"][0]]]}
            require(pairings == {"day_stem_and_branch":["金", "金"], "selected_spirit_and_officer":["水", "水"]},
                    ident + ": season and phase roles")
            base.update({"lesson_mismatch_indices": mismatches, "literal_lower": literal_low,
                         "literal_upper": literal_high, "literal_passes": chain(board, literal),
                         "downward_site": ground, "literal_harmony_required_negative": False,
                         "autumn_inputs_phase": pairings, "middle_officer": c["officers"][1],
                         "liuhe_occurs_in_terminal_pass": c["officers"][2] == "六合"})
        else:
            require(ident == "V03-51" and calculated == c["written_lessons"], "乙 reading")
            require(kin(stem, three) == c["written_kin"] and kin("己", three) != c["written_kin"], ident + ": distinct kin")
            ji = ops["four_lessons"](board, "己", seats["己"], branch)
            require(chain(board, ordinary(ji)[0]) == three and ["".join(row) for row in ji[:2]] != c["written_lessons"][:2],
                    ident + ": competing glyph keeps passes, alters stem side")
            front = lambda ground, sign: (sign * (cycle.index(ground) - cycle.index(fitted["earth"]))) % 12
            same_anchor_positive = next(row["officers"] for row in options if row["sky"] == fitted["sky"] and row["index_sign"] == 1)
            require(fitted["earth"] == c["written_noble_ground"] and c["written_direction"] == "順行"
                    and fitted["index_sign"] == -1 and same_anchor_positive == ["朱雀", "六合", "勾陳"],
                    ident + ": attested direction conflict")
            base.update({"written_direction": c["written_direction"], "kin_from_yi": kin(stem, three),
                         "kin_from_ji_negative": kin("己", three), "ji_lessons": ["".join(row) for row in ji],
                         "proved_not_unique_from_passes_alone": True,
                         "stem_and_branch_forward_offsets_from_noble":
                             [front(seats[stem], 1), front(branch, 1)]})
        out.append(base)

    sg, sy = (row["officer_placement_survivor"] for row in out[1:])
    require(sg["earth"] == sy["earth"] == "亥" and sg["index_sign"] == -sy["index_sign"],
            "same earth anchor does not fix direction on these two attested cases")
    test = doc["discriminator"]
    source = next(c for c in earlier["cases"] if c["id"] == test["reused_case_id"])
    stem, branch = source["day"]
    board = ops["board_for"](cycle, test["general"], test["hour"])
    require(board == ops["board_for"](cycle, source["general"], source["hour"]), "same known board")
    lessons = ops["four_lessons"](board, stem, seats[stem], branch)
    require(["".join(row) for row in lessons] == source["normalized_lessons"], "same known lessons")
    normal = chain(board, ordinary(lessons)[0])
    year = test["year"][1]
    require(year == test["general"] == board[branch] and branch == test["hour"], "year/month/ground premise holds")
    priority = chain(board, year)
    require((normal, priority) == ("申亥寅", "未戌丑"), "different outputs from the two competing rules")
    return {"scope":"Three named manuscript cases; separate arithmetic, annotation, officer labels and a synthetic diagnostic.",
            "native_cases":out, "same_earth_anchor_different_required_sign":True,
            "synthetic_diagnostic":{**test, "day": source["day"], "ordinary_passes": normal,
                                    "year_priority_passes": priority, "not_a_native_example": True}}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    cfg = load(root / refs["phase"])["experiment_inputs"]
    guards = load(root / refs["officers"])
    seats = load(root / refs["stem_seats"])["stem_seats"]
    earlier = load(root / refs["reused_direct_case"])
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc, cfg, guards, seats, earlier, ops), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
