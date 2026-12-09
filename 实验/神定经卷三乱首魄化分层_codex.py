"""Separate directed overcoming, officer placement, and month-marker addresses."""

import json
from pathlib import Path
import runpy
import sys


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, err):
    if not ok:
        raise ValueError(err)


def replay(doc, cfg, seats, generals, guards, positive_half, ops):
    ring = cfg["branch_cycle"]
    pos = ring.index
    phases = cfg["element_by_branch"] | dict(zip("甲乙丙丁戊己庚辛壬癸", "木木火火土土金金水水", strict=True))
    officers = {row["offset"] % 12: row["name"] for row in guards["officers"]}

    def over(a, b):
        return cfg["overcomes"][phases[a]] == phases[b]

    def chart(c):
        stem, branch = c["day"]
        seat = seats[stem]
        general = generals[c["month"] - 1]
        board = ops["board_for"](ring, general, c["hour"])
        earth = {sky: ground for ground, sky in board.items()}
        lessons = ops["four_lessons"](board, stem, seat, branch)
        lower = sorted({sky for sky, below in lessons if over(below, sky)})
        upper = sorted({sky for sky, below in lessons if over(sky, below)})
        pool = lower or upper
        first = pool[0] if len(pool) == 1 else None
        passes = first + board[first] + board[board[first]] if first else None
        day_attacks_stem = over(branch, stem)
        stem_on_branch = board[branch] == seat
        branch_on_stem = board[seat] == branch
        return board, earth, {"day": c["day"], "general": general, "hour": c["hour"], "stem_seat": seat,
                             "stem_on_day_branch": stem_on_branch, "day_branch_on_stem": branch_on_stem,
                             "day_branch_overcomes_stem": day_attacks_stem,
                             "old_luanshou_shape": stem_on_branch and day_attacks_stem,
                             "later_incoming_shape": branch_on_stem and day_attacks_stem,
                             "lessons": [sky + ground for sky, ground in lessons],
                             "lower": lower, "upper": upper, "passes": passes}

    def officer_rows(day, earth, addressed):
        a = next(x for x in guards["grouped_noble_anchors"] if day[0] in x[0])
        result = []
        for light, noble in zip(("day", "night"), (a[2], a[4]), strict=True):
            sign = 1 if earth[noble] in positive_half else -1
            names = [officers[sign * (pos(x) - pos(noble)) % 12] for x in addressed]
            result.append({"light": light, "noble_sky": noble, "noble_earth": earth[noble],
                           "sign": sign, "names": names})
        return result

    old = doc["luanshou"]["old"]
    old_board, earth, row = chart(old)
    old_na = officer_rows(old["day"], earth, row["passes"])
    require(row["old_luanshou_shape"] and not row["later_incoming_shape"] and row["passes"][0] == old["initial"]
            and [x["light"] for x in old_na if x["names"] == old["officers"]] == ["night"],
            "native reverse-role example and officer sequence")
    probe_board, _, probe = chart(doc["luanshou"]["geometry_only"])
    require(probe_board == old_board and probe["stem_on_day_branch"] and not probe["old_luanshou_shape"],
            "geometry alone must not suffice")

    seeds = doc["pohua"]["monthly_seeds"]
    cases = []
    for c in doc["pohua"]["old"]:
        _, ground_for, d = chart(c)
        tiger = c["tiger_sky"]
        rows = officer_rows(c["day"], ground_for, d["passes"])
        at = d["passes"].index(tiger)
        tiger_modes = [x["light"] for x in rows if x["names"][at] == "白虎"]
        require(d["passes"][0] == c["initial"] and
                tiger_modes == c["compatible_noble_modes"],
                "first transmission and independent white-tiger slot")
        points = {k: ring[(pos(seed) + c["month"] - 1) % 12] for k, seed in seeds.items()}
        require(tiger == c["later_tiger_sky"] and ground_for[tiger] == c["ground_of_tiger"],
                "same symbolic officer slot and inverse ground position")
        cases.append(d | {"tiger_sky": tiger, "tiger_ground": ground_for[tiger], "tiger_transmission": at + 1,
                          "officer_rows": rows, "tiger_compatible_noble_modes": tiger_modes,
                          "named_side": c["side"], "monthly_points": points,
                          "qi_matches_named_side": points["ms_death_qi"] ==
                          (tiger if c["side"] == "sky" else ground_for[tiger]),
                          "shen_matches_sky": points["late_death_shen"] == tiger})

    feb, june = cases
    require(feb["lower"] == ["戌"] and not feb["old_luanshou_shape"] and not feb["qi_matches_named_side"] and
            feb["shen_matches_sky"] and feb["tiger_transmission"] == 2, "separate February readout")
    require(june["qi_matches_named_side"] and june["shen_matches_sky"] and june["tiger_transmission"] == 1,
            "June overlap cannot distinguish the two rules")
    require(june["day"] == row["day"] and june["later_incoming_shape"] and not june["old_luanshou_shape"],
            "same stem-branch under opposite placement")
    return {"batch": doc["batch"], "scope": "Symbolic source cases only; no regional clock, actual dates or prognostic tests.",
            "luanshou": {"original": row | {"officer_rows": old_na}, "same_board_geometry_only": probe,
                         "comparison_same_day_reverse_placement": june["day"]}, "pohua": cases}


def main():
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    doc = load(Path(sys.argv[1]))
    r = doc["references"]
    data = replay(doc, load(root / r["phase"])["experiment_inputs"], load(root / r["seats"])["stem_seats"],
                  load(root / r["generals"])["experiment_inputs"]["nominal_generals"], load(root / r["officers"]),
                  load(root / r["earlier_officer_output"])["direction_half"], runpy.run_path(str(root / r["board"])))
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
