"""Adjudicate a repeated gate label against independent transmission constraints."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def replay(doc, root):
    r = doc["references"]
    cfg = read(root / r["phase"])["experiment_inputs"]
    generals = read(root / r["generals"])["experiment_inputs"]["nominal_generals"]
    seats = read(root / r["seats"])["stem_seats"]
    guards = read(root / r["officers"])
    direction_half = read(root / r["officer_check"])["direction_half"]
    frozen = read(root / r["frozen"])["rows"]
    ops = runpy.run_path(str(root / r["board"]))
    ring = cfg["branch_cycle"]
    idx = ring.index
    stem_ring = "甲乙丙丁戊己庚辛壬癸"
    phase = cfg["element_by_branch"] | dict(zip(stem_ring, "木木火火土土金金水水", strict=True))
    names = {x["offset"] % 12: x["name"] for x in guards["officers"]}

    def over(a, b):
        return cfg["overcomes"][phase[a]] == phase[b]

    def rebuild(case, general):
        stem, branch = case["day"]
        plate = ops["board_for"](ring, general, case["hour"])
        earth = {sky: ground for ground, sky in plate.items()}
        lessons = ops["four_lessons"](plate, stem, seats[stem], branch)
        low = list(dict.fromkeys(a for a, b in lessons if over(b, a)))
        high = list(dict.fromkeys(a for a, b in lessons if over(a, b)))
        return plate, earth, {"general": general, "over_day_branch": plate[branch], "over_stem_seat": plate[seats[stem]],
                             "lessons": [a + b for a, b in lessons], "lower": low, "upper": high}

    def matching(case, general, required_gate):
        plate, earth, replayed = rebuild(case, general)
        out = []
        if required_gate is not None and replayed["over_day_branch"] != required_gate:
            return out
        a = next(x for x in guards["grouped_noble_anchors"] if case["day"][0] in x[0])
        for initial in replayed["lower"] or replayed["upper"]:
            if case["initial_is_gate"] and initial != replayed["over_day_branch"]:
                continue
            passes = initial + plate[initial] + plate[plate[initial]]
            if any(b != "?" and passes[i] != b for i, b in enumerate(case["branch_pattern"])):
                continue
            for mode, noble in (("day", a[2]), ("night", a[4])):
                sense = 1 if earth[noble] in direction_half else -1
                officers = [names[sense * (idx(b) - idx(noble)) % 12] for b in passes]
                if officers[:len(case["officers"])] == case["officers"]:
                    out.append(replayed | {"passes": passes, "noble": mode, "noble_sky": noble,
                                           "noble_ground": earth[noble], "officers": officers})
        return out

    def unique(rows, why):
        require(len(rows) == 1, why)
        return rows[0]

    found = []
    for case in doc["barrier"]:
        month_general = generals[case["month"] - 1]
        all_fits = [x for general in ring for x in matching(case, general, None)]
        selected = unique(all_fits, "downstream must select exactly one plate and upper")
        inferred_gate = doc["competing_labels"]["river"]
        written_gate = doc["competing_labels"]["dipper"]
        require(selected["general"] == month_general and selected["over_day_branch"] == inferred_gate,
                "named month and coherent reading against the branch")
        literal_general = ring[(idx(case["hour"]) + idx(written_gate) - idx(case["day"][1])) % 12]
        literal, _, literal_record = rebuild(case, literal_general)
        forced_first = written_gate if case["initial_is_gate"] else case["branch_pattern"][0]
        require(literal_general != month_general and not matching(case, literal_general, written_gate),
                "literal gate alone cannot meet the transmission evidence")
        shift = (idx(month_general) - idx(case["hour"])) % 12
        alternatives = [x for x in frozen if x["day"] == case["day"] and x["k"] == shift]
        comparison = None
        if len(selected["lower"]) > 1:
            z = unique(alternatives, "known competing lower-over-upper alternatives")
            require(z["a"]["winner"] == z["z"]["winner"] != selected["passes"][0]
                    and z["table"] == selected["passes"], "preserve disagreement with both frozen depth policies")
            comparison = {"a": z["a"]["winner"], "z": z["z"]["winner"], "old_chart_table": z["table"]}
        found.append({"case": case["day"], "unique_fit": selected, "recorded_gate": written_gate,
                      "conditional_literal_chart": literal_record | {"forced_transmissions": forced_first +
                          literal[forced_first] + literal[literal[forced_first]]}, "depth_controls": comparison})
    require(not doc["barrier"][0]["initial_is_gate"] and found[0]["unique_fit"]["passes"][0] != found[0]["unique_fit"]["over_day_branch"],
            "gate presence and initial selection must not be universalized")
    late = doc["later_case"]
    parallel = unique(matching(late, late["general"], doc["competing_labels"]["river"]), "later explicit river-gate example")

    earlier = read(root / r["xing_data"])["experiment_inputs"]
    old_xing = read(root / r["xing_output"])["source_replay"]
    de = read(root / r["de_data"])["experiment_inputs"]
    x = doc["xing_de"]

    def select_aliases(c):
        _, earth, _ = rebuild(c, generals[c["month"] - 1])
        stem, branch = c["day"]
        de_stem = de["source_stem_de_order"][stem_ring.index(stem)]
        xing_edge = unique([s for s in earlier["branch_xing_v04_written_edges"] if s[0] == branch], "single edge in this probe")
        return {"branch_copied_to_sky": earth[branch], "branch_xing_successor": earth[xing_edge[1]],
                "stem_seat_copied_to_sky": earth[seats[stem]], "stem_de_then_seat": earth[seats[de_stem]],
                "stem_de": de_stem}

    main_case = select_aliases(x["old"])
    competing = select_aliases(doc["barrier"][0])
    require(main_case["branch_copied_to_sky"] == old_xing["positive_xing_earth"] != main_case["branch_xing_successor"] and
            main_case["stem_seat_copied_to_sky"] == main_case["stem_de_then_seat"] == old_xing["positive_de_earth"],
            "local Xing is discriminating while De has two candidate selectors")
    require(competing["stem_seat_copied_to_sky"] != competing["stem_de_then_seat"], "named test plate must separate De candidates")
    return {"batch": doc["batch"], "barrier": found, "different_later_case": parallel,
            "xing_de": {"existing_original_case": main_case, "constructed_cross_chapter_probe": competing,
                        "probe_has_native_xing_de_label": False, "universal_selector_claimed": False}}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    doc = read(Path(sys.argv[1]))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc, root), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
