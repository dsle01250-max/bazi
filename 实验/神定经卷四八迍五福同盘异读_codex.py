"""Replay the shared teaching case without treating diagnostic labels as votes."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def replay(doc, root):
    refs = read(root / doc["reference_batch"])["references"]
    phase_data = read(root / refs["phase"])["experiment_inputs"]
    ring, stems = phase_data["branch_cycle"], "甲乙丙丁戊己庚辛壬癸"
    phase = phase_data["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    overcomes = phase_data["overcomes"]
    generates = dict(zip("木火土金水", "火土金水木", strict=True))
    seats = read(root / refs["seats"])["stem_seats"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    board_ops = runpy.run_path(str(root / refs["board"]))
    c = doc["case"]
    stem, day_branch = c["day"]
    general = generals[c["month"] - 1]
    board = board_ops["board_for"](ring, general, c["hour"])
    require(all(board[lower] == upper for lower, upper in c["anchors"].items()),
            "shared board must reproduce both the lesson and native placements")
    lessons = board_ops["four_lessons"](board, stem, seats[stem], day_branch)
    lower_over = [(upper, lower) for upper, lower in lessons
                  if overcomes[phase[lower]] == phase[upper]]
    def parity(key):
        return (ring if key in ring else stems).index(key) % 2

    same_yin_yang = [(upper, lower) for upper, lower in lower_over
                    if parity(upper) == parity(stem)]
    require(len(lower_over) > 1 and len(same_yin_yang) == 1
            and same_yin_yang[0][0] == c["use"], "unique 比 choice on multiple lower-over-upper")
    first = same_yin_yang[0][0]
    middle = board[first]
    last = board[middle]
    chain = first + middle + last
    require(chain == c["passes"], "native transmission sequence")

    guard = read(root / refs["officers"])
    officer_names = {row["offset"] % 12: row["name"] for row in guard["officers"]}
    forward_half = read(root / refs["officer_check"])["direction_half"]
    noble = next(row for row in guard["grouped_noble_anchors"] if stem in row[0])
    expected_officers = dict(zip(chain, c["pass_officers"], strict=True)) | c["lesson_officers"]
    hits = []
    for sky in (noble[2], noble[4]):
        ground = next(lower for lower in ring if board[lower] == sky)
        direction = 1 if ground in forward_half else -1
        officers = {upper: officer_names[(ring.index(upper) - ring.index(sky)) * direction % 12]
                    for upper in expected_officers}
        if officers == expected_officers:
            hits.append({"sky": sky, "ground": ground, "direction": direction, "officers": officers})
    require(len(hits) == 1, "joint initial-middle-final-day-branch officers")

    wood_grave = read(root / refs["mixed_replay"])["V04-87"]["branch_stages"]["木"]["end"]
    support = same_yin_yang[0][1]
    require(first == wood_grave == c["wood_grave"]
            and overcomes[phase[support]] == phase[first], "D2/D3 wood overcomes soil at its grave")
    adjacent_generate = [generates[phase[a]] == phase[b] for a, b in zip(chain, chain[1:])]
    adjacent_overcome = [overcomes[phase[a]] == phase[b] for a, b in zip(chain, chain[1:])]
    final_feeds_initial = generates[phase[last]] == phase[first]
    require(final_feeds_initial and not any(adjacent_generate) and all(adjacent_overcome),
            "F2 back edge is lost in an adjacent-only reading")
    require(c["phase_attestations"] == {"土": "死", "木": "旺"}
            and c["season"] == "春" and phase[first] == "土" and phase[support] == "木",
            "spring phase attribution is local to the named case")
    day_upper = board[seats[stem]]
    de = read(root / refs["mixed_origin"])["mixed"]["stem_rows"][stem][0]
    require(de == c["de_stem"] and seats[de] == seats[c["de_paired_with"]],
            "F5 textual de and shared static seat")
    require(c["de_locus_parallel"] == doc["parallel"]["day_upper_reading"] == day_upper
            and c["de_locus_ms_probable"] != day_upper
            and seats[de] != day_upper,
            "F5 preserve paleographic reading, computed upper and static seat separately")
    require([len(doc["channels"][k]) for k in ("obstacles", "reliefs")] == [8, 5],
            "retain the two source ledgers, not a net score")
    return {
        "case": c["day"], "nominal_month_general": general, "hour": c["hour"], "rotation": ring.index(board["子"]),
        "lessons": ["".join(pair) for pair in lessons],
        "lower_over_upper_candidates": ["".join(pair) for pair in lower_over],
        "same_yin_yang_choice": "".join(same_yin_yang[0]), "passes": chain, "noble_match": hits[0],
        "D1_D3": {"spring_as_written": c["phase_attestations"], "support": support, "wood_grave": wood_grave},
        "D5": "punishment key not reconstructed",
        "D7": {"middle": middle, "textual_mansion": c["stellar_name_at_middle"], "not_a_measured_position": True},
        "F1": {"initial_as_written": "死", "last_element": phase[last], "parallel_end_power": doc["parallel"]["end_power"]},
        "F2": {"adjacent_generates": adjacent_generate, "adjacent_overcomes": adjacent_overcome,
               "final_feeds_initial": final_feeds_initial},
        "F3_F4": {"initial_officer": expected_officers[first], "final_officer": expected_officers[last],
                  "middle_overcomes_final": adjacent_overcome[-1], "no_independent_rescue_weight": True},
        "F5": {"de": de, "static_seat": seats[de], "computed_day_upper": day_upper,
               "manuscript_probable": c["de_locus_ms_probable"], "parallel": c["de_locus_parallel"],
               "dynamic_de_mapping_verified": False},
        "outcome_gloss_as_written": c["last_outcome_gloss"], "net_score": None,
    }


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
