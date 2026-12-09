"""Separate the ten-day branch lookup, plate coordinates and the event trigger."""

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
    inputs = read(root / refs["phase"])["experiment_inputs"]
    ring = inputs["branch_cycle"]
    stems = "甲乙丙丁戊己庚辛壬癸"
    phases = inputs["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    seats = read(root / refs["seats"])["stem_seats"]
    guard = read(root / refs["officers"])
    half = read(root / refs["officer_check"])["direction_half"]
    ops = runpy.run_path(str(root / refs["board"]))
    names = {o["offset"] % 12:o["name"] for o in guard["officers"]}
    days = [stems[i % 10] + ring[i % 12] for i in range(60)]
    voids = {days[i]:"".join(ring[(i + j) % 12] for j in (10, 11)) for i in range(0, 60, 10)}
    topics = {
        "solitary":{head:"".join(doc["named_branches"][n] for n in pair)
                    for head, pair in doc["solitary_rows"].items()},
        "widow":{head:pair[1] for head, pair in doc["widow_rows"].items()},
    }
    require(set(voids) == set(topics["solitary"]) == set(topics["widow"]), "six xun required")
    compare = {head:{"void_pair":uncovered,"solitary_literal":topics["solitary"][head],
                     "widow_branch":topics["widow"][head],"widow_mansions":doc["widow_rows"][head][0]}
               for head, uncovered in voids.items()}
    mismatch = [head for head, row in compare.items() if row["void_pair"] != row["solitary_literal"]]
    require(mismatch == ["甲戌"] and compare["甲戌"]["solitary_literal"] == "申戌",
            "V04-82 do not normalize the manuscript's distinctive row")
    require(all(row["widow_branch"] == row["void_pair"][1] for row in compare.values()),
            "V04-83 widow is the second member of the calculated void pair")

    def cast(day, month, hour):
        first_stem, db = day
        board = ops["board_for"](ring, generals[month - 1], hour)
        lessons = ops["four_lessons"](board, first_stem, seats[first_stem], db)
        # Coincident duplicate lessons are one physical candidate.
        gate, chosen = ops["select_initial"](list(dict.fromkeys(lessons)), phases, inputs["overcomes"])
        if chosen is None:
            return None
        sky, displayed_lower = chosen
        chain = sky + board[sky] + board[board[sky]]
        ground = {v:k for k, v in board.items()}
        offset = ring.index(board[ring[0]])
        xun = days[(days.index(day) // 10) * 10]
        return {"day":day,"month":month,"hour":hour,"rotation":offset,"xun":xun,
                "lessons":["".join(x) for x in lessons],"gate":gate,"first_lower_token":displayed_lower,
                "sky_passes":chain,"ground_under_passes":"".join(ground[b] for b in chain)}

    def officer_layouts(case):
        row = next(o for o in guard["grouped_noble_anchors"] if case["day"][0] in o[0])
        out = []
        for entry, anchor in (("first", row[2]), ("second", row[4])):
            ground = ring[(ring.index(anchor) - case["rotation"]) % 12]
            direction = 1 if ground in half else -1
            chain = [names[(ring.index(sky) - ring.index(anchor)) * direction % 12] for sky in case["sky_passes"]]
            out.append({"table_entry":entry,"noble_sky":anchor,"noble_ground":ground,
                        "direction":direction,"officers":chain})
        return out

    def hits(sequence, keys):
        return [i + 1 for i, cell in enumerate(sequence) if cell in keys]

    results = {}
    for item in doc["examples"]:
        case = cast(item["day"], item["month"], item["hour"])
        require(case is not None and case["sky_passes"] == item["passes"] and
                (case["sky_passes"][0], case["ground_under_passes"][0]) == (item["start"], item["ground"]),
                item["id"] + " source initial addresses and pass order")
        keys = topics[item["topic"]][case["xun"]]
        sky_hits = hits(case["sky_passes"], keys)
        ground_hits = hits(case["ground_under_passes"], keys)
        require(sky_hits == [1] and ground_hits == [2],
                item["id"] + " only the first sky branch is the named trigger")
        candidates = officer_layouts(case)
        matched = [row for row in candidates if row["officers"] == item["officers"]]
        require(len(matched) == 1, item["id"] + " source officer sequence")
        results[item["id"]] = case | {"keys":keys,"sky_hit_stages":sky_hits,
                                      "ground_hit_stages":ground_hits,"matching_layout":matched[0]}
    require(results["V04-82"]["matching_layout"]["table_entry"] == "first"
            and results["V04-83"]["matching_layout"]["table_entry"] == "second",
            "same named hour does not force the same column of the candidate table")

    c = doc["table_control"]
    start_idx = days.index(c["xun"])
    printed, generated = topics["solitary"][c["xun"]], voids[c["xun"]]
    extremes = {}
    for day in days[start_idx:start_idx + 10]:
        for hour in ring:
            trial = cast(day, c["month"], hour)
            if trial is None:
                continue
            first = trial["sky_passes"][0]
            literal_hit = first in printed
            canonical_hit = first in generated
            if literal_hit != canonical_hit:
                label = "literal_only" if literal_hit else "canonical_only"
                extremes.setdefault(label, trial | {"literal_hit":literal_hit,"canonical_hit":canonical_hit})
    require(set(extremes) == {"literal_only", "canonical_only"},
            "the manuscript anomaly changes a reachable decision both ways")
    return {"scope":"Textual rule reconstruction and synthetic discriminators, not prediction or constellation calculation.",
            "six_xun":compare,"literal_mismatch":mismatch,"source_examples":results,
            "synthetic_no_text_labels":extremes}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
