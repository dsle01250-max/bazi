"""Replay the source cases without treating every keyed role as an initial trigger."""

import json
from pathlib import Path
import runpy
import sys


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def replay(doc, root):
    r = doc["references"]
    cfg = read(root / r["phase"])["experiment_inputs"]
    generals = read(root / r["generals"])["experiment_inputs"]["nominal_generals"]
    seats = read(root / r["seats"])["stem_seats"]
    guard = read(root / r["officers"])
    direction_half = read(root / r["officer_check"])["direction_half"]
    high_cover = read(root / r["mount_reference"])["native_cases"]
    ops = runpy.run_path(str(root / r["board"]))
    ring = cfg["branch_cycle"]
    idx = ring.index
    stems = "甲乙丙丁戊己庚辛壬癸"
    phase = cfg["element_by_branch"] | dict(zip(stems, "木木火火土土金金水水", strict=True))
    cyc60 = [stems[i % 10] + ring[i % 12] for i in range(60)]
    names = {x["offset"] % 12: x["name"] for x in guard["officers"]}

    def over(a, b):
        return cfg["overcomes"][phase[a]] == phase[b]

    def cast(case):
        stem, branch = case["day"]
        general = case.get("general") or generals[case["month"] - 1]
        plate = ops["board_for"](ring, general, case["hour"])
        earth = {s: g for g, s in plate.items()}
        lessons = ops["four_lessons"](plate, stem, seats[stem], branch)
        low = list(dict.fromkeys(s for s, g in lessons if over(g, s)))
        high = list(dict.fromkeys(s for s, g in lessons if over(s, g)))
        cand = low or high
        remote = []
        if not cand and case.get("allow_remote"):
            toward_day = list(dict.fromkeys(s for s, _ in lessons if over(s, stem)))
            from_day = list(dict.fromkeys(s for s, _ in lessons if over(stem, s)))
            remote = toward_day or from_day
            cand = remote
        parity = [s for s in cand if idx(s) % 2 == stems.index(stem) % 2]
        selected = cand if len(cand) == 1 else parity
        require(len(selected) == 1, "only source cases with a unique winner under the selected rule")
        first = selected[0]
        passes = first + plate[first] + plate[plate[first]]
        grp = next(x for x in guard["grouped_noble_anchors"] if stem in x[0])
        placement = {}
        for k, noble in (("day", grp[2]), ("night", grp[4])):
            direction = 1 if earth[noble] in direction_half else -1
            placement[k] = [names[(direction * (idx(s) - idx(noble))) % 12] for s in passes]
        return plate, {"day": case["day"], "month": case.get("month"), "hour": case["hour"], "general": general,
                       "shift": (idx(general) - idx(case["hour"])) % 12, "lessons": [s + g for s, g in lessons],
                       "lower": low, "upper": high, "remote": remote, "survivors": selected, "passes": passes,
                       "earth_under_passes": "".join(earth[s] for s in passes), "officer_candidates": placement}

    y = doc["travel"]
    month_marker = lambda m: ring[(idx(y["month_horse_start"]) + 2 * (m - 1)) % 12]
    head = cyc60[(cyc60.index(y["old"]["day"]) // 10) * 10]
    ding = cyc60[cyc60.index(head) + 3]
    old_board, travel = cast(y["old"])
    forced_board, no_horse = cast(y["same_plate_counterfactual"])
    mid_horse = month_marker(y["old"]["month"])
    other_horse = month_marker(no_horse["month"])
    passes = travel["passes"]
    require(passes == y["old"]["passes"] and travel["lower"] == ["未", "申"] and ding[1] == passes[0]
            and mid_horse == y["old"]["stated_horse"] == passes[1] != passes[0], "Ding initial, separate horse middle")
    require([k for k, tags in travel["officer_candidates"].items() if tags[1] == y["old"]["mid_officer"]] == ["day"],
            "middle transmission officer")
    require(old_board == forced_board and no_horse["passes"] == passes and other_horse not in passes,
            "same plate and day do not force the month horse into the transmissions")
    jan = next(x for x in high_cover if x["id"] == "V03-56")
    require(month_marker(jan["month"]) == jan["passes"][0] != mid_horse, "reuse the earlier named high-cover horse")

    cross = doc["cross"]
    cards = set(cross["cardinals"])
    doors = set(cross["door_officers"])

    def cross_row(c):
        _, d = cast(c)
        return d | {"all_sky_cardinal": set(d["passes"]) <= cards,
                    "all_underlying_cardinal": set(d["earth_under_passes"]) <= cards,
                    "initial_named_door_modes": [k for k, v in d["officer_candidates"].items() if v[0] in doors],
                    "any_pass_named_door_modes": [k for k, v in d["officer_candidates"].items() if doors.intersection(v)]}

    a, b, late = (cross_row(cross[key]) for key in ("old_gate", "old_group", "late_joint"))
    require(a["passes"][0] == cross["old_gate"]["initial"] and a["earth_under_passes"][0] == cross["old_gate"]["ground"]
            and a["officer_candidates"]["day"][0] == cross["old_gate"]["officer"] and not a["all_sky_cardinal"],
            "old door case is not three cardinal transmissions")
    require(b["passes"] == cross["old_group"]["passes"] and b["earth_under_passes"][0] == cross["old_group"]["ground"]
            and b["all_sky_cardinal"] and b["all_underlying_cardinal"] and not b["initial_named_door_modes"],
            "old all-cardinal case need not have a named officer on its initial")
    require(late["passes"] == cross["late_joint"]["passes"] and late["earth_under_passes"][0] == cross["late_joint"]["ground"]
            and late["all_sky_cardinal"] and late["remote"] == [late["passes"][0]] and
            [v for v in late["officer_candidates"].values() if v == cross["late_joint"]["officers"]],
            "later joint example as positive comparison")

    seasons = set(y["season_branches"])
    require(seasons == {s for s in ring if phase[s] == "土"}, "earth group is the four named Ji branches only")

    def invariant_shifts(group):
        return [q for q in range(12) if {ring[(idx(s) + q) % 12] for s in group} == group]

    require(invariant_shifts(seasons) == invariant_shifts(cards) == [0, 3, 6, 9], "three-step cosets")
    return {"batch": doc["batch"], "travel": {"native": travel, "head_of_xun": head, "xun_ding": ding,
                         "month_horse": mid_horse, "first_six_horse_values": [month_marker(i) for i in range(1, 7)],
                         "same_plate_synthetic_month": no_horse | {"month_horse": other_horse},
                         "high_cover_first_month_horse": month_marker(jan["month"])},
            "cross": {"old_door_officer_case": a, "old_cardinal_group_case": b, "late_joint_case": late,
                      "cardinal_and_earth_group_invariant_shifts": invariant_shifts(cards)}}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
