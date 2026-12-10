"""Test the textual de reference and replay the two endpoint teaching cases."""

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
    p = read(root / refs["phase"])["experiment_inputs"]
    ring, stems = p["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    ix = ring.index
    sd = dict(zip(stems, "木木火火土土金金水水", strict=True))
    phase = p["element_by_branch"] | sd
    old_origin = read(root / refs["mixed_origin"])["mixed"]
    earlier = read(root / refs["mixed_replay"])["V04-87"]
    stages = {e:(r["birth"],r["end"]) for e,r in earlier["branch_stages"].items()}
    earth_birth, = (b for _, b, s, e in old_origin["branch_rows"] if s == "寄生" and e == "土")
    earth_end, = (b for _, b, s, e in old_origin["branch_rows"] if s == "死" and e == "土")
    stages["土"] = (earth_birth, earth_end)
    seats = read(root / refs["seats"])["stem_seats"]
    generated_by = dict(zip("火土金水木", "木火土金水", strict=True))
    rows = {}
    for r in doc["new_old"]["soft_rows"]:
        stem, de = r["stem"], r["de"]
        native = [r["new_upper"],r["old_upper"]]
        direct, via_de = list(stages[sd[stem]]), list(stages[sd[de]])
        parent_candidates = "".join(b for b in ring if r["parent"] in earlier["old_phase_projection"][b]["old"])
        require(stems.index(stem) % 2 == 1 and old_origin["stem_rows"][stem][0] == de,
                "V04-90 named de agrees with independent stem pairing")
        require(r["new_upper"] in parent_candidates and len(parent_candidates) > 1,
                "V04-90 stated parent is compatible but not an address")
        rows[stem] = {"day_in_text":r["day"],"de":de,"de_phase":sd[de],"named_parent":r["parent"],
                      "usual_parent":generated_by[sd[de]],"candidate_branches_with_named_parent":parent_candidates,
                      "native_new_old":native,"written_burial":r["written_burial"],
                      "same_as_written_burial":r["written_burial"] == r["old_upper"],
                      "day_phase_pairs":direct,"de_phase_pairs":via_de,
                      "de_pair_match":[x == y for x,y in zip(native,via_de,strict=True)],
                      "day_pair_match":[x == y for x,y in zip(native,direct,strict=True)]}
    require(set(rows) == set("乙丁己辛癸") and rows["乙"]["day_in_text"][-1] == rows["丁"]["day_in_text"][-1]
            and rows["乙"]["native_new_old"] == rows["丁"]["native_new_old"][::-1],
            "V04-90 wood/fire dates with the same day branch reverse the same addresses")
    require(all(not row["de_pair_match"][0] for row in rows.values()) and
            [s for s,r in rows.items() if not r["same_as_written_burial"]] == ["辛"],
            "V04-90 retain the distinction between standard next-stage lookup and native outputs")
    require(rows["癸"]["named_parent"] != rows["癸"]["usual_parent"],
            "V04-90 keep the earth-parent anomaly explicit")

    def rotation_for_pair(upper, lower):
        address = seats.get(lower, lower)
        return (ix(upper) - ix(address)) % 12

    supplement = doc["new_old"]["supplement"]
    supplement_offsets = {k:rotation_for_pair(*supplement[k]) for k in ("new","old")}
    require(supplement_offsets == {"new":7,"old":11}, "V04-90 do not conflate the supplement's two placements")

    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    guard = read(root / refs["officers"])
    offsets = {o["offset"] % 12:o["name"] for o in guard["officers"]}
    half = read(root / refs["officer_check"])["direction_half"]
    ops = runpy.run_path(str(root / refs["board"]))
    observed = {}
    for c in doc["endpoints"]:
        stem, db = c["day"]
        general = generals[c["month"] - 1]
        b = ops["board_for"](ring,general,c["hour_key"])
        lessons = ops["four_lessons"](b,stem,seats[stem],db)
        gate, picked = ops["select_initial"](list(dict.fromkeys(lessons)),phase,p["overcomes"])
        require(gate == "upper_over_lower" and picked is not None and picked[0] == c["start"]
                and b[c["anchor_address"]] == c["start"], c["id"] + " initial and actual ground")
        u = picked[0]
        chain = u + b[u] + b[b[u]]
        require(chain == c["passes"], c["id"] + " each attested stage")

        g = next(r for r in guard["grouped_noble_anchors"] if stem in r[0])
        hits = []
        for upper in (g[2], g[4]):
            lower = next(k for k in ring if b[k] == upper)
            direction = 1 if lower in half else -1
            officers = [offsets[(ix(v) - ix(upper)) * direction % 12] for v in chain]
            if officers == c["officers"]:
                hits.append({"sky":upper,"ground":lower,"direction":direction,"officers":officers})
        require(len(hits) == 1, c["id"] + " whole officer sequence")
        observed[c["id"]] = {"general":general,"hour_key":c["hour_key"],"rotation":ix(b["子"]),
                             "lessons":["".join(x) for x in lessons],"passes":chain,
                             "matched_noble_placement":hits[0],"assessment_as_written":c["assessment"]}
    require(observed["V04-91-A"]["assessment_as_written"] == "始吉終吉"
            and observed["V04-91-B"]["assessment_as_written"] == "始終皆凶",
            "V04-91 label is from source, not a globally predefined officer score")
    return {"scope":"Named symbolic cases only; no historical full dates or empirical validation.",
            "V04-90":{"soft_days":rows,"supplement_offsets":supplement_offsets},
            "V04-91":observed}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
