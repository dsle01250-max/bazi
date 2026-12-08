"""Replay only explicitly named native transmission/officer pairs."""

import json
from pathlib import Path
import runpy
import sys


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def run(doc, clock, board_for):
    clock = clock["experiment_inputs"]
    ring = clock["branches"]
    idx = ring.index
    n = len(ring)
    positive_half = "亥子丑寅卯辰"
    officer = {row["offset"] % n: row for row in doc["officers"]}
    require(len(officer) == n, "offsets span the entire ring exactly once")
    by_name = {row["name"]: row for row in officer.values()}
    require(len(by_name) == n and {row["home"][-1] for row in officer.values()} == set(ring), "home layer is bijective")
    anchors = {stem: [day, night] for group, _, day, _, night in doc["grouped_noble_anchors"] for stem in group}
    require(set(anchors) == set("甲乙丙丁戊己庚辛壬癸"), "complete natal day-stem table")

    def solve(case):
        labels = case["transmission_labels"]
        board = board_for(ring, case["general"], case["hour"])
        earth_for = {sky: earth for earth, sky in board.items()}
        homes = [[sky, by_name[name]["home"][-1], earth_for[sky]] for sky, name in labels]
        candidates = []
        earth_fit, sky_fit = [], []
        for light, noble in zip(("day", "night"), anchors[case["day"][0]], strict=True):
            earth = earth_for[noble]
            earth_dir = 1 if earth in positive_half else -1
            sky_dir = 1 if noble in positive_half else -1
            for step in (1, -1):
                actual = [officer[(step * (idx(sky) - idx(noble))) % n]["name"] for sky, _ in labels]
                accepted = actual == [name for _, name in labels]
                if "anchor_read" in case:
                    accepted = accepted and case["anchor_read"] == [noble, earth]
                row = {"light": light, "noble_sky": noble, "noble_earth": earth, "step": step,
                       "labels": actual, "matches": accepted}
                candidates.append(row)
                if accepted and step == earth_dir:
                    earth_fit.append(row)
                if accepted and step == sky_dir:
                    sky_fit.append(row)
        return {"id": case["id"], "page": case["page"], "day": case["day"], "hour": case["hour"],
                "offset": (idx(case["general"]) - idx(case["hour"])) % n, "expected": labels,
                "candidates": candidates, "free_matches": [row for row in candidates if row["matches"]],
                "earth_half_matches": earth_fit, "sky_half_matches": sky_fit,
                "transmitted_sky_home_earth": homes}

    results = [solve(case) for case in doc["examples"]]
    require(all(len(x["free_matches"]) == 1 and x["earth_half_matches"] == x["free_matches"] for x in results),
            "a single anchor and sense reproduces each control and held-out example")
    rejected = [x["id"] for x in results if not x["sky_half_matches"]]
    require(set(rejected) == {"V01-15", "V03-40", "V03-41", "V03-43"}, "sky half negative control")
    require({x["free_matches"][0]["step"] for x in results} == {-1, 1}, "fixed direction negative controls")
    require(any(h != e for x in results for _, h, e in x["transmitted_sky_home_earth"]), "home-as-earth negative control")

    contested = doc["separate_reading"]
    separate = solve(contested)
    separate["raw_pair_offsets"] = [[sky, earth, (idx(sky) - idx(earth)) % n] for sky, earth in contested["raw_pairs"]]
    require(len({row[2] for row in separate["raw_pair_offsets"]}) > 1 and bool(separate["earth_half_matches"]),
            "keep the partial label replay separate from discordant lessons")

    ke, slot = clock["ke_parts"], clock["candidate_slots"][0]
    early, later = idx("寅") * slot, idx("卯") * slot
    dawn_offset = clock["twilight_case"]["parts_before_sunrise_and_after_sunset"]
    timings = []
    for term, rise, _, _, _ in clock["ms_sunrise_sunset"]:
        if term not in ("立春", "雨水", "惊蛰", "春分"):
            continue
        sunrise = idx(rise[0]) * slot + rise[1] * ke + rise[2]
        dawn = sunrise - dawn_offset
        timings.append({"term": term, "sunrise": sunrise, "dawn": dawn,
                        "yin_overlap_with_day_by_dawn": max(0, later - max(early, dawn)),
                        "yin_overlap_with_day_by_sunrise": max(0, later - max(early, sunrise))})
    require(results[-1]["free_matches"][0]["light"] == "day"
            and all(x["yin_overlap_with_day_by_sunrise"] == 0 for x in timings)
            and any(x["yin_overlap_with_day_by_dawn"] > 0 for x in timings)
            and any(x["yin_overlap_with_day_by_dawn"] == 0 for x in timings),
            "dawn versus sunrise has different implications depending on the missing term/time")

    return {"scope": "Named transmission/officer pairs only. No four-lesson selection or historical astronomical assignment.",
            "direction_half": positive_half, "main_count": len(results),
            "main_pair_count": sum(len(x["expected"]) for x in results),
            "earth_matches": len(results), "sky_only_rejected": rejected,
            "examples": results, "separate_reading_not_counted": separate,
            "conditional_v03_44_clock": {"yin_half_open": [early, later], "sample_term_projections": timings,
                                        "assumptions": "V02-B equal hour 500 and zheng-to-next-zheng window. No term/date assigned to the example."}}


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    root = Path(__file__).resolve().parent.parent
    doc = read_json(Path(sys.argv[1]))
    board_for = runpy.run_path(str(root / "实验/神定经五性原例四课复装_codex.py"))["board_for"]
    result = run(doc, read_json(root / doc["references"]["previous_clock"]), board_for)
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
