"""Check whether operator facing can substitute for the plate's hour key."""

import json
from pathlib import Path
import sys


def relative_position(direction, faces):
    compass = ("北", "東北", "東", "東南", "南", "西南", "西", "西北")
    relative = ("前", "右前", "右", "右後", "後", "左後", "左", "左前")
    return relative[(compass.index(direction) - compass.index(faces)) % len(compass)]


def read_sky(index, general, hour, size, earth_frame=0, sky_frame=0):
    # Both coordinates rotate with the observer. Shifting one label alone changes the chart.
    hour_in_frame = hour + earth_frame
    general_in_frame = general + sky_frame
    return (index + earth_frame + general_in_frame - hour_in_frame - sky_frame) % size


def shift_hour(hour, earth_frame, size):
    return (hour + earth_frame) % size


def require(ok, failure):
    if not ok:
        raise ValueError(failure)


def run(data, house):
    branches = data["branch_cycle"]
    n = len(branches)
    half = n // 2
    positions = data["readings_clockwise"]
    morning, evening = (data["operator_faces"][x] for x in "朝暮")
    directions = data["four_directions"]
    orientation = {
        facing: sum(relative_position(d, facing) == body for body, d in directions.items())
        for facing in (morning, evening)
    }
    grip = next(row["direction"] for row in positions if row["door"] == data["named_grip"])
    grip_relative = {f: relative_position(grip, f) for f in (morning, evening)}
    only_one_shared_endpoint = [row["door"] for row in positions
                                if len(set(row["ms"]) & set(row["print"])) == 1]
    all_pairs = [(i, g, h) for i in range(n) for g in range(n) for h in range(n)]
    changed_both = sum(read_sky(i, g, h, n)
                       != read_sky(i, g, h, n, half, half) for i, g, h in all_pairs)
    changed_hour_only = sum(read_sky(i, g, h, n)
                            != read_sky(i, g, shift_hour(h, half, n), n)
                            for i, g, h in all_pairs)
    g, h = (branches.index(house[x]) for x in ("month_general", "hour"))

    def house_check(transform):
        def read(site):
            return branches[transform(branches.index(site))]

        house_upper = read(house["day_branch"])
        return {
            "text_upper": house_upper,
            "text_match": house_upper == house["expected_house_upper"],
            "image_matches": sum(read(site) == upper for site, upper in house["pairs_ground_sky"]),
        }

    native = house_check(lambda i: read_sky(i, g, h, n))
    rotated_view = house_check(lambda i: read_sky(i, g, h, n, half, half))
    contaminated_hour = house_check(lambda i: read_sky(i, g, shift_hour(h, half, n), n))
    require(orientation == {"南": 4, "北": 0}, "body-frame control")
    require(len(only_one_shared_endpoint) == 4, "witness comparison")
    require(changed_both == 0 and changed_hour_only == len(all_pairs), "key perturbation control")
    require(native["text_match"] and native == rotated_view
            and native["image_matches"] == len(house["pairs_ground_sky"]), "source control")
    require(not contaminated_hour["text_match"] and contaminated_hour["image_matches"] == 0,
            "shifted hour control")
    return {
        "scope": "Conditional discrete coordinate model. Not a reconstruction of the physical hold or a proven dawn/dusk case.",
        "body_direction_matches_of_4": orientation,
        "northeast_in_body_frame_if_plate_is_geographically_aligned": grip_relative,
        "door_interval_strings_share_exactly_one_endpoint_in_print": only_one_shared_endpoint,
        "pairs_same_between_print_and_typed": sum(row["print"] == row["typed"] for row in positions),
        "coordinate_comparisons": len(all_pairs),
        "different_when_both_frames_rotate": changed_both,
        "different_when_only_hour_key_changes_by_6": changed_hour_only,
        "house_case": {
            "input": house,
            "original": native,
            "same_plate_different_view": rotated_view,
            "incorrect_hour": branches[shift_hour(h, half, n)],
            "incorrect_hour_only": contaminated_hour,
        },
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: script EVIDENCE_INDEX.json")
    index = Path(sys.argv[1])
    doc = json.loads(index.read_text(encoding="utf-8"))
    old_source = index.parents[2] / "house-case-run.json"
    house = json.loads(old_source.read_text(encoding="utf-8"))["input"]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(run(doc["experiment_inputs"], house), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
