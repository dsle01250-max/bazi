"""Replay branch roles, xun endpoints, and an explicit parallel De example."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, failure):
    if not ok:
        raise ValueError(failure)


def replay(doc, root):
    refs = doc["references"]
    old = {k: read(root / refs[k]) for k in ("phase", "generals", "seats", "officers", "officer_check", "age", "de")}
    cfg = old["phase"]["experiment_inputs"]
    generals = old["generals"]["experiment_inputs"]["nominal_generals"]
    seats = old["seats"]["stem_seats"]
    ops = runpy.run_path(str(root / refs["board"]))
    branches, stems = cfg["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    ix = branches.index
    cycle = [stems[i % 10] + branches[i % 12] for i in range(60)]
    phase = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    guards = old["officers"]
    direction_half = old["officer_check"]["direction_half"]
    officers = {r["offset"] % 12: r["name"] for r in guards["officers"]}

    def chart(case):
        stem, day_branch = case["day"]
        general = case["general"] if "general" in case else generals[case["month"] - 1]
        board = ops["board_for"](branches, general, case["hour"])
        earth = {s: g for g, s in board.items()}
        lessons = ops["four_lessons"](board, stem, seats[stem], day_branch)
        lower = list(dict.fromkeys(s for s, g in lessons if cfg["overcomes"][phase[g]] == phase[s]))
        upper = list(dict.fromkeys(s for s, g in lessons if cfg["overcomes"][phase[s]] == phase[g]))
        allowed = lower or upper
        require(len(allowed) == 1, "this replay is limited to unique direct overcoming")
        first = allowed[0]
        passes = first + board[first] + board[board[first]]
        data = {"general": general, "lessons": [s + g for s, g in lessons], "lower": lower, "upper": upper,
                "passes": passes, "initial_ground": earth[first]}
        group = next(x for x in guards["grouped_noble_anchors"] if stem in x[0])
        choices = []
        for mode, noble in (("day", group[2]), ("night", group[4])):
            direction = 1 if earth[noble] in direction_half else -1
            named = {s: officers[direction * (ix(s) - ix(noble)) % 12] for s in branches}
            if all(named[b] == tag for b, tag in zip(passes, case["officers"])):
                choices.append((mode, noble, named))
        require(len(choices) == 1, "one noble mode must match explicit officers")
        mode, noble, map_names = choices[0]
        return board, earth, map_names, data | {"noble_mode": mode, "noble_sky": noble,
                                                 "officers": [map_names[s] for s in passes]}

    dr = doc["dragon"]
    old_case, late_case = dr["old"], dr["late"]
    _, _, _, a = chart(old_case)
    _, _, _, b = chart(late_case)

    def roles(case, chart_data):
        ground = chart_data["initial_ground"]
        branch, year, first = case["day"][1], case["age_branch"], chart_data["passes"][0]
        return {"day_branch": branch, "age_branch": year, "first": first, "ground_of_first": ground,
                "shared_door_is_ground": branch == year == ground and branch in dr["doors"],
                "shared_door_is_sky_use": branch == year == first and branch in dr["doors"]}

    a, b = (a | roles(old_case, a)), (b | roles(late_case, b))
    require(old_case["day"] == late_case["day"] and old_case["hour"] == late_case["hour"] and
            [a["shared_door_is_ground"], a["shared_door_is_sky_use"],
             b["shared_door_is_ground"], b["shared_door_is_sky_use"]] == [True, False, False, True],
            "same day and hour do not imply the same door selector")
    require(a["initial_ground"] == old_case["written_ground"] and b["passes"] == late_case["passes"]
            and old_case["month"] not in dr["nominal_door_months"], "old wording and nominal door months")
    age = old["age"]["age_check"]
    n = old_case["age"]
    man_start, mark = age["male_start"]
    age_models = {"male_forward": cycle[(cycle.index(mark) + n - man_start) % 60],
                  "female_reverse_from_one": cycle[(cycle.index(age["female_start_sign"]) + 1 - n) % 60]}
    require(age_models["male_forward"][1] == old_case["age_branch"] != age_models["female_reverse_from_one"][1],
            "attested male age branch")

    shut = doc["closed"]
    first_case, comparison = shut["old"], shut["late"]

    def closed(case):
        board, earth, named, row = chart(case)
        start = (cycle.index(case["day"]) // 10) * 10
        head, tail = cycle[start][1], cycle[start + 9][1]
        first = row["passes"][0]
        return row | {"xun_head": head, "xun_tail": tail, "tail_is_initial": tail == first,
                      "tail_over_head": board[head] == tail,
                      "head_rides_xuanwu_and_is_initial": head == first and named[head] == "玄武",
                      "over_head_rides_xuanwu_and_is_initial": board[head] == first and named[first] == "玄武",
                      "initial_upper": board[first], "initial_static_backward_four": branches[(ix(first)-3) % 12],
                      "initial_upper_ground": earth[board[first]], "officer_over_stem_seat": named[board[seats[case["day"][0]]]]}

    c, d = closed(first_case), closed(comparison)
    require(c["tail_is_initial"] and not c["tail_over_head"] and not c["head_rides_xuanwu_and_is_initial"] and
            not c["over_head_rides_xuanwu_and_is_initial"] and d["tail_is_initial"] and d["tail_over_head"],
            "tail as use and tail over head must diverge in the old example")
    require(c["initial_upper"] == first_case["stated_initial_yin"] != c["initial_static_backward_four"],
            "the plate upper is not four-counted from this Xuanwu")
    pairs = {cycle[i][1]: cycle[i + 9][1] for i in range(0, 60, 10)}
    require(all(t == branches[(ix(h) - 3) % 12] for h, t in pairs.items()) and
            pairs[shut["head_example"]] == shut["tail_example"], "inclusive count of four for the six xun heads")
    # On a translated plate, one matching head fixes the same shift at all addresses.
    matches = [{"shift": shift, "tail_over_own_head_count": sum(branches[(ix(h) + shift) % 12] == t for h, t in pairs.items()),
                "four_count_equals_plate_count": sum((i + shift) % 12 == (i - 3) % 12 for i in range(12))}
               for shift in range(12)]
    require([(m["shift"], m["tail_over_own_head_count"], m["four_count_equals_plate_count"]) for m in matches
             if m["tail_over_own_head_count"] or m["four_count_equals_plate_count"]] == [(9, 6, 12)],
            "the two operators coincide only at shift nine")

    x = doc["parallel_de"]
    shift = (ix(x["de_sky"]) - ix(x["de_ground"])) % 12
    to_ground = lambda sky: branches[(ix(sky) - shift) % 12]
    de_stem = old["de"]["experiment_inputs"]["source_stem_de_order"][stems.index(x["day"][0])]
    at_de, at_own = to_ground(seats[de_stem]), to_ground(seats[x["day"][0]])
    require(at_de == x["de_ground"] != at_own and to_ground(x["xing_sky"]) == x["xing_ground"],
            "named yin-stem De example distinguishes the two placements in this later text")
    return {"batch": doc["batch"], "dragon": {"old": a, "later": b, "age_model_outputs": age_models},
            "closed": {"old": c, "later": d, "head_tail_pairs": pairs, "all_twelve_shifts": matches}, "parallel_de": {
                "source_scope": "Later Xing-De example beside the closure section; not a second Shendingjing witness.",
                "day": x["day"], "rotation_from_attested_de": shift, "de_stem": de_stem,
                "de_lookup_ground": at_de, "own_seat_ground": at_own, "independent_xing_ground": to_ground(x["xing_sky"])}}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
