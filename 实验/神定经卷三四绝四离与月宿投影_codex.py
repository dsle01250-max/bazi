"""Replay the autumn equinox teaching example without identifying its year."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def replay(doc, earlier, solar, bounds, board_for):
    inp = doc["experiment_inputs"]
    stems, cycle = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
    days = [stems[i % 10] + cycle[i % 12] for i in range(60)]
    day_before = days[(days.index(inp["start_of_spring_day"]) - 1) % 60]
    require(day_before == inp["attested_four_endings_day"], "civil day predecessor")
    produces = dict(zip("木火土金水", "火土金水木", strict=True))
    parent = {child: old for old, child in produces.items()}
    onset = {term: [phase, parent[phase]] for term, phase in inp["seasonal_phases"].items()}
    require(onset == inp["onset_and_ended_phases"] and "土" not in
            inp["seasonal_phases"].values(), "four seasonal gates; earth onset not an extra listed date")

    two = earlier["two"]
    ring = solar["solar_mansions_order"]
    variants = str.maketrans("虚娄毕参张轸", "虛婁畢參張軫")
    norm = lambda s: s.translate(variants)
    ring = norm(ring)
    def walk(month, date, holds):
        seq, i = [], ring.index(norm(two["mansion_month_seeds"][month - 1]))
        while len(seq) < date:
            x = ring[i]
            seq.extend([x] * (1 + (x in holds)))
            i = (i + 1) % len(ring)
        return "".join(seq[:date])

    def key(mansion, degrees, fraction=0):
        return ring.index(norm(mansion.replace("东井", "井"))), int(degrees), fraction

    intervals = [(key(row["起点宿"], row["起度"]), key(row["终点宿"], row["终度"]), row["地支"])
                 for row in bounds]

    def period_at(position):
        match = [branch for lo, hi, branch in intervals if
                 (lo <= position <= hi if lo <= hi else position >= lo or position <= hi)]
        require(len(match) == 1, "unambiguous period table position")
        return match[0]

    def whole_mansion_period(mansion):
        rank = ring.index(mansion)
        match = [branch for lo, hi, branch in intervals if
                 (lo[0] < rank < hi[0] if lo <= hi else rank > lo[0] or rank < hi[0])]
        require(len(match) == 1, "complete mansion strictly inside one period, not a boundary mansion")
        return match[0]

    c = inp["autumn"]
    month, date = c["month"], c["lunar_day"]
    nominal = solar["nominal_generals"][month - 1]
    build = solar["month_number_and_builds"][month - 1]
    event_branch = inp["equinox_solstice_branches"][c["term"]]
    target = cycle[(cycle.index(event_branch) - 1) % 12]
    require(target == c["attested_ground"], "preceding branch address")
    pos = next(line[1:] for line in solar["ms_terms"] if line[0] == c["term"])
    solar_probe = period_at(key(*pos))
    trace = walk(month, date, two["written_extra_hold"])
    nohold = walk(month, date, "")

    def project(series, general):
        mansion = series[-1]
        sky = whole_mansion_period(mansion)
        board = board_for(cycle, general, c["hour"])
        ground = next(base for base, upper in board.items() if upper == sky)
        return {"walk": series, "mansion": mansion, "sky_branch": sky, "general": general,
                "ground": ground, "matches_mansion": mansion == c["attested_mansion"],
                "matches_ground": ground == c["attested_ground"]}

    replayed, omitted, wrong_key, probe = (project(trace, nominal), project(nohold, nominal),
                                           project(trace, build), project(trace, solar_probe))
    require(replayed["matches_mansion"] and replayed["matches_ground"], "native double reproduction")
    require(not omitted["matches_mansion"] and omitted["matches_ground"], "lossy projection control")
    require(wrong_key["matches_mansion"] and not wrong_key["matches_ground"], "build is not general control")
    require(probe["matches_mansion"] and not probe["matches_ground"], "declared term table substitution differs")
    check = two["first_month_statement"]
    january = walk(check["month"], check["month_day"], two["written_extra_hold"])[-1]
    require(january != check["stated_mansion"], "preceding negative case retained")
    return {"batch": doc["batch"], "scope": "One native teaching example; no absolute dating or independent sky position.",
            "endings": {"onset_day": inp["start_of_spring_day"], "previous_labeled_day": day_before,
                        "onset_and_ended_phases": onset, "earth_onset_if_defined_ends": parent["土"],
                        "day_stem_seat_projection": None},
            "separation": {"target_ground_branch": target, "native_replay": replayed,
                           "omit_holds": omitted, "substitute_month_builder": wrong_key,
                           "substitute_input_at_tabulated_term_position": probe,
                           "tabulated_term_position": pos, "actual_date_or_instant": None,
                           "calendar_day_gating_unresolved": True},
            "earlier_negative": {"first_month_day_15_replay": january,
                                 "first_month_day_15_stated": check["stated_mansion"]}}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    readers = runpy.run_path(str(root / refs["p41_loader"]))
    ops = runpy.run_path(str(root / refs["board"]))
    result = replay(doc, load(root / refs["earlier_moon"]),
                    load(root / refs["solar"])["experiment_inputs"],
                    readers["read_reference"](root / refs["p41_table"]), ops["board_for"])
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
