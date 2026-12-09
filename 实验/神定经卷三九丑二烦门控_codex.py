"""Keep the attested initial, old selection rules and schematic sky addresses separate."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, cfg, guards, seats, old, mansions, ops):
    cycle, stems = cfg["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    phase = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    beats = cfg["overcomes"]
    officers = {x["offset"] % 12:x["name"] for x in guards["officers"]}

    def board_case(c):
        stem, branch = c["day"]
        board = ops["board_for"](cycle,c["general"],c["hour"])
        lessons = ops["four_lessons"](board,stem,seats[stem],branch)
        low = [(i,u) for i,(u,d) in enumerate(lessons,1) if beats[phase[d]] == phase[u]]
        high = [(i,u) for i,(u,d) in enumerate(lessons,1) if beats[phase[u]] == phase[d]]
        return board, lessons, low, high

    def chain(board, first):
        return first + board[first] + board[board[first]]

    def noble_mode_candidates(c, board, required):
        src = next(x for x in guards["grouped_noble_anchors"] if c["day"][0] in x[0])
        fits = []
        for mode,anchor in (("旦",src[2]),("暮",src[4])):
            for sign in (1,-1):
                if all(officers[(sign * (cycle.index(b) - cycle.index(anchor))) % 12] == n for b,n in required):
                    fits.append({"mode":mode,"sky":anchor,
                                 "earth":next(g for g,t in board.items() if t == anchor),"sign":sign})
        return fits

    a = doc["nine"]
    board, lessons, low, high = board_case(a)
    first, ground = a["attested_first"], a["attested_ground"]
    stem, branch = a["day"]
    require(board[ground] == first and low == [(3,"丑"),(4,"亥")] and not high
            and all(cycle.index(u) % 2 == stems.index(stem) % 2 for _,u in low), "nine: rival initial survives")
    k = (cycle.index(a["general"]) - cycle.index(a["hour"])) % 12
    frozen = next(x for x in old["rows"] if x["day"] == a["day"] and x["k"] == k and x["up"] == lessons[0][0])
    require([r["u"] for r in frozen["c"]] == [u for _,u in low] and frozen["a"]["winner"] == frozen["z"]["winner"] == "亥",
            "nine: two frozen policies differ from text")
    b = a["late_same_board"]
    later_board, later_lessons, _, _ = board_case(b)
    require(later_board == board and later_lessons == lessons and b["hour"] not in a["cardinals"]
            and chain(board,frozen["z"]["winner"]) == b["attested_passes"], "late same board but different hour gate")
    clockwise = a["cardinals"]
    great = clockwise[(clockwise.index(a["great_shi_start"]) - (a["month"] - 1)) % len(clockwise)]
    small = cycle[(cycle.index(a["month_builder_start"]) + a["month"] - 1) % 12]
    require(great == a["hour"] and small == ground and great != small,
            "nine: month-derived values apply to two different places")
    scope_days = [stems[i % 10] + cycle[i % 12] for i in range(60)
                  if stems[i % 10] in a["eligible_stems"] and cycle[i % 12] in clockwise]
    require(a["day"] in scope_days and len(scope_days) == 10, "candidate days are not a count inferred from the name")
    fits = noble_mode_candidates(a,board,[(first,a["attested_first_officer"])])
    require(fits == [{"mode":"暮","sky":"申","earth":"戌","sign":-1}], "nine: tiger attachment")
    result = {"board_lessons": ["".join(x) for x in lessons], "lower_over_upper":low, "first_from_ms":first,
              "conditional_three_passes_not_all_printed":chain(board,first), "frozen_depth_passes":frozen["transmission"],
              "frozen_table":frozen["table"],
              "frozen_candidate_depths":{r["u"]:{"inclusive":r["inc"],"exclusive":r["ex"],"earth":r["g"]} for r in frozen["c"]},
              "great_shi_hour":great,"small_shi_ground":small,"scope_candidate_days":scope_days,
              "officer_fit":fits[0],"late_counterpart_same_board_different_hour":b}

    t = doc["two"]
    board, lessons, low, high = board_case(t)
    stem = t["day"][0]
    remote = sorted({u for u,_ in lessons if beats[phase[stem]] == phase[u]},key=cycle.index)
    remote_other = {u for u,_ in lessons if beats[phase[u]] == phase[stem]}
    like = [u for u in remote if cycle.index(u) % 2 == stems.index(stem) % 2]
    require(not (low or high or remote_other) and remote == ["巳","午"] and like == ["午"], "two: remote parity")
    passes = chain(board, like[0])
    require(passes == t["passes"], "two: source transmissions")
    ground = {t:g for g,t in board.items()}
    projected = [ground[t[k]] for k in ("day_luminary_address","moon_address")]
    proxy = ground[t["dou_proxy_sky"]]
    require(projected == [t["attested_ground"]] * 2 and proxy in t["attested_dou_binding_set"],
            "two: attested categorical projection with explicitly conditional proxy")
    fits = noble_mode_candidates(t,board,list(zip(passes,t["officers"],strict=True)))
    require(fits == [{"mode":"旦","sky":"巳","earth":"寅","sign":1}], "two: officer fit")

    def day_walk(seed, day, holds):
        idx = mansions.index(seed)
        while day > (span := 1 + (mansions[idx] in holds)):
            day -= span
            idx = (idx + 1) % len(mansions)
        return mansions[idx]

    seeds, holds = t["mansion_month_seeds"], set(t["written_extra_hold"])
    require(len(mansions) == len(set(mansions)) == 28 and (set(seeds) | holds) <= set(mansions),
            "mansion table and ring must use matching labels")
    exam = t["first_month_statement"]
    simple = day_walk(seeds[exam["month"]-1],exam["month_day"],set())
    all_holds = day_walk(seeds[exam["month"]-1],exam["month_day"],holds)
    june = day_walk(seeds[t["month"]-1],t["month_day"],holds)
    require(simple == "翼" and all_holds == "鬼" and exam["stated_mansion"] == "張" and june == "柳",
            "two: newly read table not made to fit the January example")
    return {"scope":"Two source cases; no historical date, ephemeris or lunar longitude recovery.","nine":result,
            "two":{"lessons":["".join(x) for x in lessons],"day_remote_candidates":remote,"parity_survivors":like,
                   "passes":passes,"officer_fit":fits[0],"projected_luminary_ground_addresses":projected,
                   "conditional_dou_proxy_ground":proxy,
                   "january_15":{"printed":"張","daily_no_hold":simple,"daily_all_listed_holds":all_holds},
                   "june_02_daily_candidate_mansion":june,"degree_not_recovered":True}}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    cfg = load(root / refs["phase"])["experiment_inputs"]
    guards = load(root / refs["officers"])
    seats = load(root / refs["stem_seats"])["stem_seats"]
    old = load(root / refs["frozen_depth"])
    mansions = load(root / refs["mansion_order"])["experiment_inputs"]["solar_mansions_order"]
    mansions = mansions.translate(str.maketrans("虚娄毕参张轸","虛婁畢參張軫"))
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc,cfg,guards,seats,old,mansions,ops),ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
