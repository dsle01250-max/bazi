"""Replay branch projection, stem pairing and transmission roles separately."""

from itertools import product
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
    phases = read(root / refs["phase"])["experiment_inputs"]
    ring = phases["branch_cycle"]
    stems = "甲乙丙丁戊己庚辛壬癸"
    phases_by_token = phases["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    seats = read(root / refs["seats"])["stem_seats"]
    guard = read(root / refs["officers"])
    half = read(root / refs["officer_check"])["direction_half"]
    age_source = read(root / refs["age"])["age_loci"]
    ops = runpy.run_path(str(root / refs["board"]))
    officers = {o["offset"] % 12:o["name"] for o in guard["officers"]}
    cycle = [stems[i % 10] + ring[i % 12] for i in range(60)]

    def from_age(age, start, anchor_age, direction):
        return cycle[(cycle.index(start) + (age - anchor_age) * direction) % 60]

    def year_pair(ages):
        a, b = ages
        return [from_age(a, "丙寅", 1, 1), from_age(b, age_source["female_start"], 1, -1)]

    def chart(case):
        return ops["board_for"](ring, generals[case["month"] - 1], case["hour"])

    def overlay(plate, first):
        return first + plate[first] + plate[plate[first]]

    def positions(plate, stem, chain):
        row = next(o for o in guard["grouped_noble_anchors"] if stem in o[0])
        out = []
        for anchor in (row[2], row[4]):
            earth = next(k for k, v in plate.items() if v == anchor)
            direction = 1 if earth in half else -1
            names = [officers[(ring.index(sensor) - ring.index(anchor)) * direction % 12] for sensor in chain]
            out.append({"noble":anchor,"ground":earth,"direction":direction,"officers":names})
        return out

    def require_officers(plate, stem, chain, expected):
        trials = positions(plate, stem, chain)
        matches = [row for row in trials if row["officers"] == expected]
        require(len(matches) == 1, "source officer sequence selects exactly one documented anchor")
        return matches[0]

    d = doc["de_case"]
    case = d["native"]
    require(year_pair(case["ages"]) == case["years"], "V04-80 native ages and both full Ganzhi")
    require(year_pair(d["late_ages"]["ages"]) == d["late_ages"]["years"], "V04-80 later age words")
    f_age = case["ages"][1]
    f_start = age_source["female_start"]
    women = {"one_forward":from_age(f_age, f_start, 1, 1),
             "two_reverse":from_age(f_age, f_start, 2, -1)}
    vol2_age11 = from_age(11, f_start, 1, -1)
    require(case["years"][1] not in women.values() and
            vol2_age11 != age_source["printed_lower_volume"]["age_11"],
            "V04-80 full age key discriminates but does not mend V02-F")

    plate = chart(case)
    require(case["day_branch"] is None, "V04-80 missing day branch must remain unfilled")
    stem = case["day_stem"]
    chain = overlay(plate, case["selected_given"])
    assignment = require_officers(plate, stem, chain, case["officers"])
    pairs = {frozenset(key):value for key, value in d["stem_pairs"].items()}

    def index_rows(rows):
        out = {branch:{"month":month,"day_label":day,"hour_label":hour} for branch, month, day, hour in rows}
        require(len(rows) == len(ring) and set(out) == set(ring) and
                {row["month"] for row in out.values()} == set(range(1, 13)), "V04-80 two keyed annual tables")
        return out

    receive = index_rows(d["received_rows"])
    birth = index_rows(d["birth_rows"])

    def by_role(years):
        h, w = years
        require(h in cycle and w in cycle, "V04-80 controls must be legal Ganzhi")
        hs, ws = h[0], w[0]
        upper = plate[w[-1]]
        return {"year_labels":years,"addresses":h[-1] + w[-1],
                "pair_palace":pairs.get(frozenset((hs, ws))),
                "individually_named_de":[d["stated_de"].get(hs), d["stated_de"].get(ws)],
                "wife_upper":upper,"receive_row":receive[upper],"birth_row":birth[upper]}

    native = by_role(case["years"])
    controls = {k:by_role(v) for k, v in d["synthetic"].items()}
    require(native["wife_upper"] == case["wife_upper"] and native["pair_palace"] == "東宮"
            and native["individually_named_de"] == ["甲", "甲"], "V04-80 named de, pair palace and wife address")
    require(controls["husband_only"]["pair_palace"] is None and controls["both"]["pair_palace"] == "南宮"
            and all(row["addresses"] == native["addresses"] and row["wife_upper"] == native["wife_upper"]
                    and row["receive_row"] == native["receive_row"] and row["birth_row"] == native["birth_row"]
                    for row in controls.values()), "V04-80 changing stems does not readdress the temporal tables")
    shifts = {(birth[b]["month"] - receive[b]["month"]) % 12 for b in ring}
    require(shifts == {6}, "V04-80 month offset in tables")
    different_day_stems = "".join(b for b in ring if birth[b]["day_label"][0] != receive[b]["day_label"][0])
    require(different_day_stems, "V04-80 the whole triple does not follow the month translation")
    require(native["receive_row"] == {"month":1,"day_label":"壬申","hour_label":"晡"}
            and native["birth_row"]["month"] == 7, "V04-80 native branch selects the source rows")

    x = doc["xuan_case"]
    plate2 = chart(x)
    ds, db = x["day"]
    lessons = ops["four_lessons"](plate2, ds, seats[ds], db)
    gate, selected = ops["select_initial"](lessons, phases_by_token, phases["overcomes"])
    require(gate == "lower_over_upper" and selected == (x["selected"], x["support"]), "V04-81 native first")
    passes = overlay(plate2, selected[0])
    require(passes == x["passes"], "V04-81 native pass chain")
    xa = require_officers(plate2, ds, passes, x["officers"])
    group = x["generational_group"]

    def membership(chain):
        return {"both_ends":chain[0] in group and chain[-1] in group,"all_three":all(b in group for b in chain)}

    standard = [membership(overlay(ops["board_for"](ring, target, ring[0]), first))
                for target, first in product(ring, repeat=2)]
    require(membership(passes) == {"both_ends":True,"all_three":True}
            and all(row["both_ends"] == row["all_three"] for row in standard)
            and membership(x["synthetic_non_board"]) == {"both_ends":True,"all_three":False},
            "V04-81 equivalence is conditional on reuse of one translation")
    return {"scope":"Textual reconstruction only, excluding clinical or birth outcome claims.",
            "V04-80":{"native":native,"synthetic":controls,"day_branch":None,
                      "given_start_chain":chain,"placement":assignment,"female_age_controls":women,
                      "verse_age_11_computed":vol2_age11,"late_years":year_pair(d["late_ages"]["ages"]),
                      "month_offset_mod_12":sorted(shifts),"keys_with_different_day_stems":different_day_stems},
            "V04-81":{"lessons":["".join(pair) for pair in lessons],"gate":gate,"passes":passes,"placement":xa,
                      "standard_translations_checked":len(standard),"both_ends_positive":sum(y["both_ends"] for y in standard),
                      "synthetic_non_board":membership(x["synthetic_non_board"])}}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
