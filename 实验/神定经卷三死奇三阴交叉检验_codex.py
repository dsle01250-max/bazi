"""Replay labeled addresses, retaining incompatible lunar and month-marker readings."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def require(ok, why):
    if not ok:
        raise ValueError(why)


def replay(doc, refs, root):
    old = {k: load(root / refs[k]) for k in ("phase", "solar", "moon", "qi", "seats", "age", "officers", "officer_check", "frozen", "previous")}
    cfg = old["phase"]["experiment_inputs"]
    tables = old["solar"]["experiment_inputs"]
    ops = runpy.run_path(str(root / refs["board"]))
    ring = cfg["branch_cycle"]
    stems = "甲乙丙丁戊己庚辛壬癸"
    seat = old["seats"]["stem_seats"]
    phases = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    normalize = str.maketrans("虚娄毕参张轸", "虛婁畢參張軫")
    mansions = tables["solar_mansions_order"].translate(normalize)
    rows = runpy.run_path(str(root / refs["bounds_loader"]))["read_reference"](root / refs["bounds"])

    def branch_options(mansion):
        i = mansions.index(mansion.translate(normalize))
        out = []
        for r in rows:
            lo, hi = [mansions.index(r[k].replace("东井", "井").translate(normalize)) for k in ("起点宿", "终点宿")]
            if (lo <= i <= hi if lo <= hi else i >= lo or i <= hi):
                out.append(r["地支"])
        return out

    def board(row):
        return ops["board_for"](ring, tables["nominal_generals"][row["month"] - 1], row["hour"])

    def over(a, b):
        return cfg["overcomes"][phases[a]] == phases[b]

    death = doc["death_qi"]
    plate = board(death)
    earth = {s: g for g, s in plate.items()}
    dipper_ground = earth[death["dipper"]]
    sun = plate[seat[death["stem_reading"]]]
    sun_admissible = branch_options(death["sun_mansion"])
    require(plate[death["dipper_ground"]] == death["dipper"] and sun in sun_admissible and len(sun_admissible) == 2,
            "source rotation and solar mansion boundary")
    moon = old["moon"]["two"]
    lunar = []
    for hold in (False, True):
        day = death["lunar_day"]
        i = mansions.index(moon["mansion_month_seeds"][death["month"] - 1].translate(normalize))
        holds = moon["written_extra_hold"] if hold else ""
        while day > (span := 1 + (mansions[i] in holds)):
            day -= span
            i = (i + 1) % len(mansions)
        opts = branch_options(mansions[i])
        lunar.append({"holds": hold, "mansion": mansions[i], "possible_sky": opts, "possible_ground": [earth[x] for x in opts]})
    require(all(death["moon_place"] not in opts for case in lunar for opts in (case["possible_sky"], case["possible_ground"])),
            "the two frozen lunar walks cannot recover the manuscript moon address")
    old_qi = {"xun_qi": dict(old["qi"]["xun_qi"])[death["conditional_day"]],
              "stem_qi": old["qi"]["stem_qi"][stems.index(death["stem_reading"])],
              "scope": "Only if Jiazi is read as day; these are table outputs, not sky positions."}

    yin = doc["three_yin"]
    plate = board(yin)
    earth = {s: g for g, s in plate.items()}
    stem, branch = yin["day"]
    lessons = ops["four_lessons"](plate, stem, seat[stem], branch)
    low = list(dict.fromkeys(s for s, g in lessons if over(g, s)))
    shift = (ring.index(plate[branch]) - ring.index(branch)) % 12
    row = next(r for r in old["frozen"]["rows"] if r["day"] == yin["day"] and r["k"] == shift and r["up"] == lessons[0][0])
    first = yin["initial"]
    require(plate[branch] == first and plate[seat[stem]] != first and low == [c["u"] for c in row["c"]]
            and row["a"]["winner"] == first != row["z"]["winner"], "tomb address and competing depth policies")
    anchors = next(x for x in old["officers"]["grouped_noble_anchors"] if stem in x[0])
    forward = old["officer_check"]["direction_half"]
    sorting = [{"mode": mode, "sky": key, "earth": earth[key], "reverse": earth[key] not in forward}
               for mode, key in (("day", anchors[2]), ("night", anchors[4]))]
    require([r["mode"] for r in sorting if r["reverse"]] == ["day"], "reverse officer order conditional on noble key")
    seeds = old["previous"]["pohua"]["monthly_seeds"]
    markers = {k: ring[(ring.index(x) + yin["month"] - 1) % 12] for k, x in seeds.items()}
    require(all(x not in (first, branch) for x in markers.values()), "do not force the earlier month markers onto the initial cell")
    age = old["age"]["age_check"]

    def walk(start, diff):
        return stems[(stems.index(start[0]) + diff) % 10] + ring[(ring.index(start[1]) + diff) % 12]

    n = yin["age"]
    age_results = {"male_age_one_forward": walk(age["male_start"][1], n - age["male_start"][0]),
                   "female_age_one_backward": walk(age["female_start_sign"], 1 - n),
                   "female_age_two_backward": walk(age["female_start_sign"], age["written_female_start_age"] - n)}
    require(age_results["male_age_one_forward"] == age_results["female_age_one_backward"]
            and age_results["male_age_one_forward"][1] == yin["age_branch"] != age_results["female_age_two_backward"][1],
            "age branch overlap must not be used to pick one age-one sex model")
    require(over(yin["hour"], yin["age_branch"]) and not over(yin["hour"], stem) and not over(yin["hour"], plate[yin["age_branch"]]),
            "hour tests original age address, not day stem or age upper")
    return {"batch": doc["batch"], "death_qi": {"dipper_ground": dipper_ground, "sun_sky": sun,
             "sun_mansion_permits": sun_admissible, "written_moon_address": death["moon_place"],
             "lunar_candidates": lunar, "previous_sanqi_conditional": old_qi, "moon's_source_degree_recovered": False},
            "three_yin": {"lessons": [s + g for s, g in lessons], "lower_candidates": low,
                          "direct_textual_initial": first, "frozen_depth": {k: row[k]["winner"] for k in ("a", "z")},
                          "frozen_scores": {c["u"]: [c["ex"], c["inc"]] for c in row["c"]},
                          "derived_passes": first + plate[first] + plate[plate[first]], "noble_candidates": sorting,
                          "prior_month_markers": markers, "age_label_candidates": age_results,
                          "hour_overcomes_age_branch": True, "age_upper": plate[yin["age_branch"]],
                          "full_three_gate_classifier_reconstructed": False}}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    doc = load(Path(sys.argv[1]))
    sys.stdout.reconfigure(encoding="utf8", newline="\n")
    print(json.dumps(replay(doc, doc["references"], root), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
