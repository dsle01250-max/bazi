"""Replay three manuscript boards before evaluating their named-pattern markers."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, cfg, guards, seats, frozen, ops):
    cycle, stems = cfg["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    phase = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    beats = cfg["overcomes"]
    creates = dict(zip("木火土金水", "火土金水木", strict=True))
    officers = {g["offset"] % 12: g["name"] for g in guards["officers"]}
    officer_phase = {g["name"]:g["element"] for g in guards["officers"]}
    horse_map = {b:h for group,h in doc["horse_by_groups"] for b in group}
    require(set(horse_map) == set(cycle), "four horse groups cover the branch ring")

    def crosses(pa, pb):
        return beats[phase[pa]] == phase[pb]

    def supports(pa, pb):
        return creates[phase[pa]] == phase[pb]

    def chain(board, first):
        return first + board[first] + board[board[first]]

    results = []
    for c in doc["cases"]:
        ident, (stem, branch) = c["id"], c["day"]
        board = ops["board_for"](cycle, c["general"], c["hour"])
        ground = {t:g for g,t in board.items()}
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        low = [[i,u] for i,(u,d) in enumerate(lessons,1) if crosses(d,u)]
        high = [[i,u] for i,(u,d) in enumerate(lessons,1) if crosses(u,d)]
        remote = sorted({u for u,d in lessons if crosses(u,stem)}, key=cycle.index)
        if all(k == v for k,v in board.items()):
            require(not (low or high) and stems.index(stem) % 2 == 0, ident + ": tested rigid fuyin domain")
            x = frozen["X"]
            first = board[seats[stem]]
            a = cycle.index(first)
            require(len({a,x[a],x[x[a]]}) == 3, ident + ": no self-intersection in tested fuyin")
            passes = first + cycle[x[a]] + cycle[x[x[a]]]
            old = next(row for row in frozen["rows"] if row["day"] == c["day"])
            require(passes == old["table"] == "".join(cycle[i] for i in old["old"]), ident + ": frozen row")
            rule = "伏吟日上再刑"
        elif low or high:
            chosen = {u for _,u in low or high}
            require(len(chosen) == 1, ident + ": tested direct singleton")
            passes, rule = chain(board, next(iter(chosen))), "四課上下克"
        else:
            require(len(remote) == 1, ident + ": tested remote singleton")
            passes, rule = chain(board, remote[0]), "神遙克日"
        require(["".join(row) for row in lessons] == c["lessons"] and passes == c["passes"], ident + ": replay")

        attested = ({i:n for i,n in enumerate(c["officers"],1)} if "officers" in c else
                    {int(i):n for i,n in c["attested_officers"].items()})
        context = next(row for row in guards["grouped_noble_anchors"] if stem in row[0])
        orientations = []
        for mode,anchor in (("旦",context[2]),("暮",context[4])):
            for sign in (1,-1):
                mapped = {b:officers[(sign * (cycle.index(b) - cycle.index(anchor))) % 12] for b in cycle}
                orientations.append({"mode":mode,"sky":anchor,"earth":ground[anchor],"sign":sign,
                                     "pass_officers":[mapped[b] for b in passes],
                                     "four_lesson_upper_officers":[mapped[u] for u,d in lessons],
                                     "taichang_earth":ground[next(b for b in cycle if mapped[b] == "太常")]})
        fitting = [o for o in orientations if all(o["pass_officers"][i-1] == n for i,n in attested.items())]
        require(len(fitting) == 1, ident + ": matching officer hypothesis")
        fit = fitting[0]
        row = {"id":ident, "ordinary_rule":rule, "passes":passes, "low":low, "high":high,
               "remote_spirits_over_day":remote, "attested_officers_by_position":attested,
               "fitted_placement_model":fit}
        if ident == "V03-57":
            keys = {"太歲":c["year_branch"],"本命":c["birth_branch"],"月建":c["month_builder"],"今日":branch}
            horses = {k:horse_map[b] for k,b in keys.items()}
            upper = [u for u,d in lessons]
            no_seals = ("戌" not in passes + "".join(upper) and
                        "太常" not in fit["pass_officers"] + fit["four_lesson_upper_officers"])
            require(set(horses.values()) == {passes[0]} == {"申"} and horse_map[c["general"]] == "巳"
                    and no_seals and fit["taichang_earth"] == c["hour"], ident + ": marker collapse and seal scope")
            row.update({"horse_source_addresses":keys,"horse_outputs":horses,
                        "using_month_general_for_horse_countermodel":horse_map[c["general"]],
                        "no_seals_in_four_upper_or_three_passes": no_seals,
                        "cannot_reject_seal_outside_that_domain": True})
        elif ident == "V03-58":
            relations = [supports(u,d) or supports(d,u) for u,d in lessons]
            first, soil = passes[0], ground[passes[0]]
            winter_strong = [phase[u] in {"水","木"} for u in passes]
            require(all(relations) and crosses(first,stem) and fits_selected(fit,first,soil,c)
                    and supports(first,soil) and beats[officer_phase["天乙"]] == phase[first]
                    and c["season"] == "冬" and winter_strong == [True,False,False],
                    ident + ": four lessons, remote use, officer and winter tests")
            row.update({"each_lesson_has_generation_relation":relations,"use_spirit_and_ground":[first,soil],
                        "use_spirit_generates_ground":True,"noble_officer_overcomes_use_spirit":True,
                        "winter_pass_wang_xiang_under_conventional_five_phase_mask":winter_strong})
        elif ident == "V03-59":
            month = c["month_builder"]
            pos = passes.index(month) + 1
            require(passes[0] == c["year_branch"] and pos == 2 and attested == {2:"青龍"}
                    and c["general"] not in passes, ident + ": year first, builder with dragon, general elsewhere")
            row.update({"attested_year_first":passes[0],"builder_dragon_position":pos,
                        "month_general_in_passes":False,"forcing_builder_first_countermodel":chain(board,month),
                        "initial_and_final_officers_not_attested":True})
        results.append(row)
    return {"scope":"Three named manuscript examples. No reconstructed dates or universal name predicates.",
            "cases":results}


def fits_selected(fit, first, soil, case):
    return fit["sky"] == first and fit["earth"] == soil == case["life_year_branch"] and fit["mode"] == "旦"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    cfg = load(root / refs["phase"])["experiment_inputs"]
    guards = load(root / refs["officers"])
    seats = load(root / refs["stem_seats"])["stem_seats"]
    frozen = load(root / refs["fuyin_frozen"])
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc, cfg, guards, seats, frozen, ops), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
