"""Rebuild the source's small mappings and keep their roles/provenance separate."""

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
    sb = p["element_by_branch"]
    sd = dict(zip(stems, "木木火火土土金金水水", strict=True))
    over = p["overcomes"]
    produces = dict(zip("木火土金水", "火土金水木", strict=True))
    m = doc["mixed"]
    w = doc["object_example"]

    def relation(a, b):
        if a == b:
            return "same"
        for direction, mapping in (("generates", produces), ("overcomes", over)):
            if mapping[a] == b:
                return direction
            if mapping[b] == a:
                return "reverse_" + direction
        raise ValueError("unknown element relation")

    wood = w["wood"]
    require(w["officer"] == "玄武" and all(sd[x] == "木" for x in w["day_stems"])
            and w["event_branch_roles"] == {wood["birth"]:"生事／將來", wood["end"]:"死事／過去"}
            and set(w["kin_branch_roles"]) == {"亥","寅","卯","未"}, "V04-86 route-specific source field")
    object_rows = {
        branch:{"base_relation_from_day":relation("木", sb[branch]), "kin":role,
                "event_route":w["event_branch_roles"].get(branch)}
        for branch, role in w["kin_branch_roles"].items()
    }
    require(object_rows["亥"]["base_relation_from_day"] == "reverse_generates"
            and object_rows["未"]["base_relation_from_day"] == "overcomes",
            "V04-86 mixed roles cannot be flattened to a seasonal label")

    inverse_over = {v:k for k, v in over.items()}
    mixed_stems = {}
    for yin, (partner, internal) in m["stem_rows"].items():
        opposite = stems[(stems.index(yin) + 5) % 10]
        require(partner == opposite and sd[partner] == internal == inverse_over[sd[yin]],
                "V04-87 paired yang stem gives the controlling phase")
        require(internal not in (over[sd[yin]], produces[sd[yin]]),
                "V04-87 reversed and generating controls")
        mixed_stems[yin] = {"primary":sd[yin],"partner":partner,"contained":internal}

    old = m["branch_rows"]
    late_row = m["late_slot_5"]
    require([row[0] for row in old] == list(range(1, 11))
            and old[4] == [5,"巳","寄生","土"] and late_row == [5,"申","生","土"],
            "V04-87 keep the manuscript and late fifth item apart")
    stages = {}
    for element, peak in m["pure_peaks"].items():
        start, = (b for _, b, s, e in old if s == "生" and e == element)
        end, = (b for _, b, s, e in old if s == "死" and e == element)
        offsets = [(ring.index(b) - ring.index(start)) % 12 for b in (start, peak, end)]
        require(offsets == [0,4,8], "V04-87 relative anchors of four non-earth phases")
        stages[element] = {"birth":start,"peak":peak,"end":end,"spacing":offsets}
    require(stages["木"]["birth"] == wood["birth"] and stages["木"]["end"] == wood["end"],
            "V04-86/87 same arithmetic anchors, different terminal vocabulary")

    cal = m["ideal_calendar"]
    quarter, qdays, tail = (cal[x] for x in ("quarters","unpartitioned_days_each","earth_tail_each"))
    require(quarter * tail == cal["stated_earth_total"] and quarter * qdays == cal["stated_year_days"]
            and quarter * (qdays - tail) + cal["stated_earth_total"] == cal["stated_year_days"],
            "V04-87 ideal year partition, not an added block")

    zp = {b:{sd[s] for s in content} for b, content in m["zi_ping_by_branch"].items()}

    def projection(rows):
        phases = {b:{sb[b]} for b in ring}
        for _, b, _, e in rows:
            phases[b].add(e)
        for b, e in m["seasonal_residue"].items():
            phases[b].add(e)
        return {b:{"old":"".join(sorted(phases[b])),"comparator":"".join(sorted(zp[b])),
                   "only_old":"".join(sorted(phases[b] - zp[b])),
                   "only_comparator":"".join(sorted(zp[b] - phases[b]))} for b in ring}

    pr = projection(old)
    late = projection(old[:4] + [late_row] + old[5:])
    mismatch = lambda matrix: "".join(b for b, row in matrix.items() if row["old"] != row["comparator"])
    require(mismatch(pr) == "寅午申" and mismatch(late) == "寅巳午",
            "V04-87 equal coverage scores still give different local conflicts")
    require(all(row["only_comparator"] == "土" for row in pr.values() if row["only_comparator"])
            and all(not row["only_old"] for row in pr.values()), "V04-87 phase-set projection is not equality")

    case = m["plate_example"]
    stem, db = case["day"]
    month = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"][case["month"] - 1]
    seats = read(root / refs["seats"])["stem_seats"]
    guard = read(root / refs["officers"])
    ops = runpy.run_path(str(root / refs["board"]))
    board = ops["board_for"](ring, month, case["hour"])
    lessons = ops["four_lessons"](board, stem, seats[stem], db)
    lower = [a for a, b in lessons if over[(sb | sd)[b]] == (sb | sd)[a]]
    upper = [a for a, b in lessons if over[(sb | sd)[a]] == (sb | sd)[b]]
    eligible = [x for x in (lower or upper) if ring.index(x) % 2 == stems.index(stem) % 2]
    require(eligible == [case["first"]] and board[case["ground"]] == case["first"],
            "V04-87 native first and location reproduce")
    first = eligible[0]
    chain = first + board[first] + board[board[first]]
    require(chain[-1] == case["end"], "V04-87 native final branch")
    names = {o["offset"] % 12:o["name"] for o in guard["officers"]}
    tried = []
    for anchor in ring:
        for direction in (1, -1):
            officers = [names[(ring.index(x) - ring.index(anchor)) * direction % 12] for x in chain]
            tried.append({"anchor":anchor,"direction":direction,"officers":officers})
    first_matches = [x for x in tried if x["officers"][0] == case["first_officer"]]
    last_matches = [x for x in tried if x["officers"][-1] == case["last_officer"]]
    require(first_matches and last_matches and not any(x in last_matches for x in first_matches),
            "V04-87 source officer endpoints cannot coexist under a fixed table")

    return {"scope":"Source-conditioned text replay, not predicting events or identifying transmission.",
            "V04-86":object_rows,
            "V04-87":{"stem_mixes":mixed_stems,"branch_stages":stages,
                      "calendar_partition":{"non_earth_days_each":qdays-tail,"earth_days":quarter*tail,
                                            "total":quarter*qdays,"adding_again_would_give":quarter*(qdays+tail)},
                      "old_phase_projection":pr,"old_mismatches":mismatch(pr),"late_mismatches":mismatch(late),
                      "plate":{"lessons":["".join(x) for x in lessons],"upper_over_lower":upper,
                               "parity_winner":eligible,"passes":chain,"officer_options_tested":len(tried),
                               "first_officer_only":first_matches,"last_officer_only":last_matches,
                               "joint_officer_matches":[]}}}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
