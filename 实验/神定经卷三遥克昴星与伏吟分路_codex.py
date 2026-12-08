"""Replay named source cases; the three rule branches do not cover all nine methods."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def replay(cases, cfg, frozen, ops):
    cycle = cfg["branch_cycle"]
    phase = cfg["element_by_branch"] | cfg["element_by_stem"] | {
        "乙": "木", "丁": "火", "戊": "土", "壬": "水"}
    beats = cfg["overcomes"]
    punishment = dict(zip(cycle, (cycle[j] for j in frozen["X"]), strict=True))
    clash = dict(zip(cycle, (cycle[j] for j in frozen["clash"]), strict=True))
    frozen_by_day = {row["day"]: row for row in frozen["rows"]}

    def overcomes(x, y):
        return beats[phase[x]] == phase[y]

    out = []
    for case in cases:
        ident, (stem, branch) = case["id"], case["day"]
        board = (dict(zip(cycle, cycle, strict=True)) if case["general"] is None else
                 ops["board_for"](cycle, case["general"], case["hour"]))
        seat = case["stem_seat"]
        lessons = ops["four_lessons"](board, stem, seat, branch)
        written = ["".join(pair) for pair in lessons]
        require(case.get("lessons", written) == written, ident + ": lessons")
        lower = [u for u, d in lessons if overcomes(d, u)]
        upper = [u for u, d in lessons if overcomes(u, d)]
        shen_over_day = [u for u, _ in lessons if overcomes(u, stem)]
        day_over_shen = [u for u, _ in lessons if overcomes(stem, u)]
        rigid = "甲乙丙丁戊己庚辛壬癸".index(stem) % 2 == 0
        stem_top, branch_top = board[seat], board[branch]
        extra = {}

        if all(g == t for g, t in board.items()):
            direct = lower or upper
            require(len(direct) < 2, ident + ": untested multiple direct candidates")
            first = direct[0] if direct else stem_top if rigid else branch_top
            if punishment[first] != first:
                mid = punishment[first]
                last = punishment[mid]
                trace = ["刑", "刑"]
            elif direct:
                mid = clash[first]
                last = punishment[mid]
                trace = ["沖", "刑"]
            else:
                mid = branch_top if rigid else stem_top
                self_mid = punishment[mid] == mid
                last = clash[mid] if self_mid else punishment[mid]
                trace = ["改讀辰上" if rigid else "改讀日上", "沖" if self_mid else "刑"]
            three = first + mid + last
            reference = frozen_by_day[case["day"]]
            frozen_three = "".join(cycle[j] for j in reference["old"])
            require(frozen_three == reference["table"], ident + ": clear frozen table")
            rule = "伏吟"
            extra = {"ordered_ops": trace, "ordinary_board_negative": first * 3,
                     "frozen_table": frozen_three, "same_as_frozen": three == frozen_three}
        elif not (lower or upper) and (shen_over_day or day_over_shen):
            require(len(shen_over_day or day_over_shen) == 1, ident + ": only singleton remote here")
            rule = "蒿矢" if shen_over_day else "彈射"
            first = (shen_over_day or day_over_shen)[0]
            three = first + board[first] + board[board[first]]
        else:
            require(len(set(lessons)) == 4 and not (lower or upper or shen_over_day or day_over_shen),
                    ident + ": not the tested full no-clash maoxing domain")
            earth_to_sky = board["酉"]
            sky_to_earth = next(g for g, t in board.items() if t == "酉")
            first = earth_to_sky if rigid else sky_to_earth
            three = first + (branch_top + stem_top if rigid else stem_top + branch_top)
            rule = "昴星"
            extra = {"earth_you_to_sky": earth_to_sky, "sky_you_to_earth": sky_to_earth,
                     "ordered_ops": ["仰查酉", "辰上", "日上"] if rigid else ["俯查酉", "日上", "辰上"],
                     "ordinary_board_negative": first + board[first] + board[board[first]]}
        require(three == case["observed_passes"], ident + ": source passes")
        out.append({"id": ident, "day": case["day"], "lessons": written, "lower_over_upper": lower,
                    "upper_over_lower": upper, "shen_over_day": shen_over_day, "day_over_shen": day_over_shen,
                    "rule": rule, "source_passes": case["observed_passes"], "replayed_passes": three, **extra})

    a, b, c, d, e, f = out
    require(a["shen_over_day"] == ["申"] and a["day_over_shen"] == ["未", "辰"], "live reverse competition")
    require(b["ordinary_board_negative"] == "丑巳酉" and b["replayed_passes"] != b["ordinary_board_negative"],
            "native maoxing refutes continued board iteration")
    require(c["same_as_frozen"] and d["same_as_frozen"] and not e["same_as_frozen"], "discriminating fuyin witness")
    require(f["earth_you_to_sky"] != f["sky_you_to_earth"], "later yin case distinguishes direction")
    return {"scope": "Five named manuscript cases and one separately labeled later witness; no time reconstruction.",
            "cases": out}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = load(Path(sys.argv[1]))
    refs = doc["references"]
    cfg = load(root / refs["phase"])["experiment_inputs"]
    frozen = load(root / refs["fuyin_frozen"])
    ops = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(doc["cases"], cfg, frozen, ops), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
