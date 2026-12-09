"""Replay five named passages; compare dual-key hits without letting names select the first pass."""

import json
from collections import Counter
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, cfg, seats, ops):
    stem_order, cycle = "甲乙丙丁戊己庚辛壬癸", cfg["branch_cycle"]
    phase = cfg["element_by_branch"] | dict(zip(stem_order, "木木火火土土金金水水", strict=True))
    beats = cfg["overcomes"]
    days = [stem_order[k % 10] + cycle[k % 12] for k in range(60)]
    xun_qi = dict(doc["xun_qi"])
    stem_qi = dict(zip(stem_order, doc["stem_qi"], strict=True))
    literal = doc["literal_day_yi"]

    def head(day):
        return days[days.index(day) // 10 * 10]

    def chain(board, first):
        return first + board[first] + board[board[first]]

    def select(lessons):
        low = [[i, u] for i, (u, d) in enumerate(lessons, 1) if beats[phase[d]] == phase[u]]
        high = [[i, u] for i, (u, d) in enumerate(lessons, 1) if beats[phase[u]] == phase[d]]
        winners = {u for _, u in low or high}
        require(len(winners) == 1, f"not a singleton winning branch: {low}, {high}")
        return next(iter(winners)), low, high

    def build(case):
        stem, branch = case["day"]
        board = ops["board_for"](cycle, case["general"], case["hour"])
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        first, low, high = select(lessons)
        return board, lessons, chain(board, first), low, high

    def position(value, passes):
        return [i for i, v in enumerate(passes, 1) if v == value]

    counts = Counter(k for k, _ in literal)
    require(len(literal) == 12 and counts["酉"] == 2 and set(cycle) - set(counts) == {"寅"},
            "literal day-yí key conflict")
    you = [v for k, v in literal if k == "酉"]
    require(you == ["辰", "戌"], "both readings are kept")
    proposal = doc["candidate_day_yi_emendation"]
    idx = proposal["slot"] - 1
    proposed_keys = [row[0] if i != idx else proposal["with"] for i, row in enumerate(literal)]
    require(proposal["status"] == "tentative_not_applied" and literal[idx][0] == proposal["replace_key"]
            and "".join(proposed_keys) == cycle, "proposed repair closes keys but is not used")
    ordinal = "".join(v for _, v in literal)
    require(ordinal[:10] == doc["stem_qi"], "same ordinal outputs, different key domains")
    coincidences = [d for d in days if xun_qi[head(d)] == stem_qi[d[0]]]
    require(coincidences == ["己巳", "己卯"], "coincidences over the finite legal cycle")

    results = []
    for case in doc["native_cases"]:
        ident = case["id"]
        board, lessons, passes, low, high = build(case)
        written = ["".join(row) for row in lessons]
        require(written == case["written_lessons"] and passes == case["passes"], ident + ": replay")
        row = {"id": ident, "day": case["day"], "xun_head": head(case["day"]), "replayed_lessons": written,
               "lower_over_upper": low, "upper_over_lower": high, "ordinary_passes": passes,
               "attested_officers_not_recomputed": case["officers"]}
        if "first_lesson_glyph" in case:
            alternate_first = [("亥", "申"), *lessons[1:]]
            require(chain(board, select(alternate_first)[0]) == passes, ident + ": 申-shaped first field does not change winner")
            row["literal_glyph_countermodel_passes"] = chain(board, select(alternate_first)[0])
        if ident == "V03-52":
            x, t = xun_qi[head(case["day"])], stem_qi[case["day"][0]]
            require(x == t == passes[0] == "丑", ident + ": dual hit and ordinary coalesce")
            row.update({"xun_qi": x, "stem_qi": t, "both_keys_position": position(x, passes),
                        "cannot_identify_priority": True})
        if ident == "V03-53":
            x = head(case["day"])[1]
            by_branch = [v for k,v in literal if k == case["day"][1]]
            require(by_branch == ["午"] and position(x, passes) == [3] and position(by_branch[0], passes) == [1],
                    ident + ": original initial and terminal hit separate keys")
            forced = chain(board, x)
            require(forced == "子酉午" and forced != passes, ident + ": forced xun priority fails")
            row.update({"xun_yi": x, "xun_yi_positions": position(x, passes),
                        "day_yi": by_branch[0], "day_yi_positions": position(by_branch[0], passes),
                        "forced_xun_yi_countermodel_passes": forced})
        if "roles" in case:
            row["pass_roles_from_text"] = dict(zip(passes, case["roles"], strict=True))
        results.append(row)

    yi, cover = results[1], results[4]
    require(all(yi[k] == cover[k] for k in ("day", "replayed_lessons", "ordinary_passes",
                                            "attested_officers_not_recomputed"))
            and doc["native_cases"][1]["month"] == doc["native_cases"][4]["month"]
            and doc["native_cases"][1]["hour"] == doc["native_cases"][4]["hour"]
            and doc["native_cases"][1]["general"] == doc["native_cases"][4]["general"], "same named setup")

    late = doc["later_case"]
    _, lessons, passes, _, _ = build(late)
    late_qi = xun_qi[head(late["day"])]
    require(late_qi == "子" and position(late_qi, passes) == [2] and passes == late["passes"],
            "later electronic example puts xun-qí in the middle")
    return {"scope": "Five named passages, four distinct manuscript boards; late electronic parallel separately.",
            "native_cases": results, "qi_key_coincidences_in_60_dates": coincidences,
            "literal_yi_diagnostic": {"duplicate_key": {"酉": you}, "missing_key": "寅",
                                      "all_output_values": ordinal, "same_first_ten_output_values": True,
                                      "emendation_not_applied": proposal},
            "same_board_in_two_names": ["V03-53", "V03-56"],
            "later_electronic_parallel": {**late, "replayed_lessons": ["".join(x) for x in lessons],
                                          "calculated_xun_head": head(late["day"]),
                                          "xun_qi": late_qi, "xun_qi_positions": position(late_qi, passes)}}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    cfg = load(root / refs["phase"])["experiment_inputs"]
    seats = load(root / refs["stem_seats"])["stem_seats"]
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc, cfg, seats, ops), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
