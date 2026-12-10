"""Separate trine membership, transmission order, and day-address reads."""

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
    ring = phase_data["branch_cycle"]
    phase = phase_data["element_by_branch"] | dict(zip("甲乙丙丁戊己庚辛壬癸", "木木火火土土金金水水", strict=True))
    seats = read(root / refs["seats"])["stem_seats"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]
    ops = runpy.run_path(str(root / refs["board"]))

    def board_read(day, hour, general, group):
        stem, branch = day
        board = ops["board_for"](ring, general, hour)
        lessons = ops["four_lessons"](board, stem, seats[stem], branch)
        gate, pick = ops["select_initial"](list(dict.fromkeys(lessons)), phase, phase_data["overcomes"])
        first = pick[0] if pick else None
        chain = first + board[first] + board[board[first]] if first else None
        anchors = [board[seats[stem]], board[branch]]
        return {
            "general": general, "hour": hour, "rotation": ring.index(board["子"]),
            "lessons": ["".join(pair) for pair in lessons], "gate": gate, "passes": chain,
            "day_address_upper": anchors, "any_address_member": any(x in group for x in anchors),
            "all_group_in_passes": set(chain) == set(group) if chain else None,
        }

    out = {}
    for item in doc["case_sources"]:
        c, dipper = item["case"], item["dipper"]
        group = item["pattern"]["group"]
        require(len(set(group)) == 3, "group keeps three separate addresses")
        anchor = ring.index(dipper["anchor"])
        exclusive = ring[(anchor + 5) % 12] + ring[(anchor - 5) % 12]
        inclusive = ring[(anchor + 4) % 12] + ring[(anchor - 4) % 12]
        written_neighbors = dipper["front_fifth"] + dipper["rear_fifth"]
        require(inclusive == written_neighbors
                and set(dipper["anchor"] + inclusive) == set(group)
                and exclusive != written_neighbors,
                item["id"] + " front/rear fifth positions count anchor inclusively")

        nominal = board_read(c["day"], c["hour"], generals[c["month"] - 1], group)
        offset_from_ground = (ring.index(c["upper"]) - ring.index(c["ground"])) % 12
        implied_general = ring[(ring.index(c["hour"]) + offset_from_ground) % 12]
        by_placement = board_read(c["day"], c["hour"], implied_general, group)
        literal = c["claimed_first"] + c["middle"] + c["last"]
        deltas = [(ring.index(b) - ring.index(a)) % 12 for a, b in zip(literal, literal[1:])]
        out[item["id"]] = {
            "group": group, "inclusive_front_rear": inclusive, "exclusive_front_rear": exclusive,
            "nominal_month": nominal, "by_textual_placement": by_placement,
            "literal_use_as_first_reading": literal, "literal_steps": deltas,
            "literal_can_be_uniform_rotation": deltas[0] == deltas[1],
            "by_placement_matches_literal": by_placement["passes"] == literal,
        }

    water = out["V04-94"]
    require(water["by_textual_placement"]["passes"] == "子申辰" and water["by_placement_matches_literal"]
            and water["nominal_month"]["rotation"] == 9
            and not water["nominal_month"]["all_group_in_passes"], "V04-94 only placement supports the full reading")
    fire = out["V04-95"]
    require(fire["literal_steps"] == [2, 8] and not fire["literal_can_be_uniform_rotation"]
            and fire["by_textual_placement"]["passes"] == "戌午寅"
            and fire["by_textual_placement"]["all_group_in_passes"]
            and not fire["by_placement_matches_literal"]
            and fire["nominal_month"]["passes"] == "寅午戌"
            and fire["nominal_month"]["all_group_in_passes"], "V04-95 preserve conflict despite matching membership")

    c = doc["case_sources"][0]["case"]
    synthetic = board_read(c["day"], doc["synthetic_control"]["modified_hour"],
                           generals[c["month"] - 1], water["group"])
    require(synthetic["passes"] == "酉丑巳" and synthetic["any_address_member"]
            and not synthetic["all_group_in_passes"], "address-only comparator must differ from all transmissions")
    return {"cases": out, "synthetic_water_address_only": synthetic,
            "historical_date_or_alternative_trigger_proven": False}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
