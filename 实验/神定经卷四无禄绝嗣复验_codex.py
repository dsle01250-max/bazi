"""Separate four-lesson topology, selection, and inconsistent textual labels."""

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
    cfg = read(root / refs["phase"])["experiment_inputs"]
    ring, stems = cfg["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    idx = ring.index
    phase = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    seats = read(root / refs["seats"])["stem_seats"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    guard = read(root / refs["officers"])
    names = {x["offset"] % 12:x["name"] for x in guard["officers"]}
    half = read(root / refs["officer_check"])["direction_half"]
    ops = runpy.run_path(str(root / refs["board"]))

    def over(x, y):
        return cfg["overcomes"][phase[x]] == phase[y]

    def plate(case):
        general = case["general"] if "general" in case else generals[case["month"] - 1]
        return ops["board_for"](ring, general, case["hour"])

    def follow(board, first):
        return first + board[first] + board[board[first]]

    def layouts(board, stem, chain):
        group = next(x for x in guard["grouped_noble_anchors"] if stem in x[0])
        output = []
        for anchor in (group[2], group[4]):
            ground = next(g for g, s in board.items() if s == anchor)
            direction = 1 if ground in half else -1
            assigned = [names[(idx(x) - idx(anchor)) * direction % 12] for x in chain]
            output.append({"anchor":anchor,"earth":ground,"direction":direction,"officers":assigned})
        return output

    def cast(case):
        stem, db = case["day"]
        board = plate(case)
        lessons = ops["four_lessons"](board, stem, seats[stem], db)
        lower = sum(over(l, u) for u, l in lessons)
        upper = sum(over(u, l) for u, l in lessons)
        kind = "lower_over_upper" if lower == 4 else "upper_over_lower" if upper == 4 else "mixed"
        require(kind == case["kind"], case["id"] + " four positional comparisons")
        rows = []
        for i, (sky, displayed_lower) in enumerate(lessons):
            ground = seats[stem] if i == 0 else displayed_lower
            steps = []
            # Same forward path to the home branch as the pre-existing GZ608 comparison.
            for step in range((idx(sky) - idx(ground)) % 12):
                g = ring[(idx(ground) + step) % 12]
                tokens = [g, *(k for k, v in seats.items() if v == g)]
                hit = [x for x in tokens if (over(x, sky) if lower == 4 else over(sky, x))]
                steps.append({"ground":g,"hits":hit})
            rows.append({"lesson":sky + displayed_lower,"ground":ground,"sky":sky,
                         "parity":idx(sky) % 2 == stems.index(stem) % 2,"steps":steps,
                         "with_origin":sum(len(r["hits"]) for r in steps),
                         "without_origin":sum(len(r["hits"]) for r in steps[1:]),
                         "branches_only":sum(r["ground"] in r["hits"] for r in steps),
                         "ground_rank":[1, 0, 2][idx(ground) % 3]})

        def leaders(candidates, metric):
            high = max(row[metric] for row in candidates)
            return list(dict.fromkeys(row["sky"] for row in candidates if row[metric] == high))

        eligible = [row for row in rows if row["parity"]]
        models = {metric:leaders(eligible, metric) for metric in
                  ("with_origin","without_origin","branches_only","ground_rank")}
        return {"day":case["day"],"rotation":idx(board[ring[0]]),"lessons":["".join(x) for x in lessons],
                "shape":{"lower":lower,"upper":upper,"unique_pairs":len(set(lessons))},
                "candidates":rows,"eligible":"".join(dict.fromkeys(row["sky"] for row in eligible)),
                "model_winners":models,"with_origin_skipping_parity":leaders(rows,"with_origin")}

    records = {}
    for c in doc["cases"]:
        board = plate(c)
        a = cast(c)
        # The suffix and all named officers constrain the initial independently of the selector.
        matches = []
        for key in ring:
            chain = follow(board, key)
            if chain[1:] == c["attested_suffix"]:
                for entry in layouts(board, c["day"][0], chain):
                    if entry["officers"] == c["officers"]:
                        matches.append({"passes":chain,"placement":entry})
        require(len(matches) == 1, c["id"] + " source suffix and officers")
        exact = matches[0]
        recovered = exact["passes"][0]
        require(all(v == [recovered] for v in a["model_winners"].values()),
                c["id"] + " depth alternatives tie on winner")
        literal = c["literal_first"]
        if "late_first" in c:
            require(recovered == c["late_first"] and literal != recovered and literal not in a["eligible"],
                    c["id"] + " manuscript conflict must be kept")
            require(a["with_origin_skipping_parity"] != [recovered],
                    c["id"] + " bypassing parity changes the inclusive-depth choice")
        else:
            require(recovered == literal and board[c["literal_ground"]] == literal,
                    c["id"] + " initial and actual ground")
        records[c["id"]] = a | {"source_literal_first":literal,"literal_chain":follow(board,literal),
                                  "literal_layouts":layouts(board,c["day"][0],follow(board,literal)),
                                  "recovered":exact}

    d = doc["late"]["upper"]
    same_plate = plate(d) == plate(doc["cases"][0])
    late_upper = cast(d)
    late_selection = late_upper["model_winners"]["with_origin"][0]
    late_chain = follow(plate(d), late_selection)
    late_layouts = [row for row in layouts(plate(d),d["day"][0],late_chain) if row["officers"] == d["officers"]]
    require(same_plate and late_chain == d["passes"] and len(late_layouts) == 1 and
            late_layouts[0] != records["V04-84"]["recovered"]["placement"],
            "late upper rekeys the same plate but chooses another officer placement")
    r = doc["late"]["rescue"]
    rescue = cast(r)
    require(rescue["shape"]["unique_pairs"] < 4 and
            follow(plate(r), rescue["model_winners"]["with_origin"][0]) == r["passes"],
            "later rescue example counts four slots, not four distinct comparisons")
    require(records["V04-84"]["rotation"] == records["V04-85"]["rotation"], "native inverse shapes share one rotation")
    return {"scope":"Named textual examples only; no prediction of life events.",
            "native":records,"late_same_plate":{"source_id":d["id"],"passes":late_chain,"matches":late_layouts},
            "late_rescue":{"source_id":r["id"],"shape":rescue["shape"],"lessons":rescue["lessons"],"passes":r["passes"]}}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
