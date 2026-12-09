"""Replay the native branch reads; do not infer missing birthdays or outcomes."""

import json
from pathlib import Path
import runpy
import sys
from itertools import product


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def replay(doc, root):
    refs = doc["references"]
    phases = read(root / refs["phase"])["experiment_inputs"]
    ring = phases["branch_cycle"]
    element = phases["element_by_branch"]
    overcomes = phases["overcomes"]
    generates = dict(zip("木火土金水", "火土金水木", strict=True))
    board_for = runpy.run_path(str(root / refs["board"]))["board_for"]
    generals = read(root / refs["generals"])["experiment_inputs"]["nominal_generals"]

    def relation(x, y):
        a, b = element[x], element[y]
        if a == b:
            return "same"
        for word, mapping in (("generates", generates), ("overcomes", overcomes)):
            if mapping[a] == b:
                return "forward_" + word
            if mapping[b] == a:
                return "reverse_" + word
        raise ValueError("missing element relationship")

    def pair(x, y):
        return {"branches":x + y, "phases":element[x] + element[y], "relation":relation(x, y)}

    def relocation(board, case):
        h, w = (token[-1] for token in case["year_tokens"])
        lower = {dst:src for src, dst in board.items()}
        return {
            "given_year_tokens":case["year_tokens"],
            "delta":ring.index(board[ring[0]]),
            "horizontal_start_h_sky_w_ground":pair(h, board[w]),
            "horizontal_end_h_ground_w_sky":pair(board[h], w),
            "vertical_at_each_ground":[pair(board[b], b) for b in (h, w)],
            "vertical_at_each_sky":[pair(b, lower[b]) for b in (h, w)],
            "both_ground_only_control":pair(board[h], board[w]),
            "unprojected_tokens_control":pair(h, w),
        }

    s = doc["separation"]
    v = s["vertical_case"]
    fixed = board_for(ring, v["anchor"]["sky"], v["anchor"]["ground"])
    first = relocation(fixed, v)
    require(first["vertical_at_each_ground"][1]["branches"][0] == v["second_expected_sky"],
            "V04-78 second address in vertical case")
    require([x["relation"] for x in first["vertical_at_each_ground"]] == v["old_directions"]
            and first["unprojected_tokens_control"]["relation"] == "reverse_overcomes",
            "V04-78 vertical and remote readings in first example")
    require(all(first[k]["relation"] == "same" for k in
                ("horizontal_start_h_sky_w_ground", "horizontal_end_h_ground_w_sky")),
            "V04-78 projection from the second example disagrees with the first on both phases")

    def from_month(case):
        return relocation(board_for(ring, generals[case["month"] - 1], case["hour"]), case)

    h = s["crossed_case"]
    second = from_month(h)
    start, end = second["horizontal_start_h_sky_w_ground"], second["horizontal_end_h_ground_w_sky"]
    require((start["branches"], end["branches"], start["relation"], end["relation"]) ==
            (h["start_pair"], h["end_pair"], h["start_relation"], h["end_relation"]),
            "V04-78 crossed start and end")
    require("".join(x["branches"][1] for x in second["vertical_at_each_sky"]) == h["sky_lookup_earth"]
            and second["vertical_at_each_sky"][1]["relation"] == h["wife_upon_earth"],
            "V04-78 inverse addresses and side reading")
    require(second["both_ground_only_control"]["relation"].endswith("_generates")
            and second["unprojected_tokens_control"]["relation"].endswith("_generates"),
            "V04-78 uniform directions do not reproduce both source clashes")
    l = s["late_case"]
    late = from_month(l)
    ls, le = late["horizontal_start_h_sky_w_ground"], late["horizontal_end_h_ground_w_sky"]
    require((ls["branches"], le["branches"]) == (l["start_pair"], l["end_pair"])
            and all(x["relation"].endswith("_" + l["expected_relation_type"]) for x in (ls, le))
            and first["delta"] == second["delta"] == late["delta"],
            "V04-78 later example exercises new addresses at the same rotation")

    c = doc["conception"]
    group = {b:g for g, bs in c["groups"].items() for b in bs}
    require(set(group) == set(ring) and sum(map(len, c["groups"].values())) == len(ring),
            "V04-79 group partition")
    require(c["old"]["season"] == "春", "V04-79 spring is the only sourced season table in this batch")
    spring_rank = {phase:rank for rank, phase in c["spring"].items()}

    def seasonal_pair(branches):
        x, y = branches
        delta = (ring.index(y) - ring.index(x)) % len(ring)
        shared = group[x] if group[x] == group[y] else None
        return {"branches":branches, "personal_phases":element[x] + element[y],
                "steps_forward":delta, "inclusive_distance":min(delta, len(ring) - delta) + 1,
                "distinct_same_group":shared is not None and x != y,
                "shared_group":shared, "spring_status_of_shared_group":spring_rank.get(shared),
                "combined_gate":x != y and shared in spring_rank}

    native = seasonal_pair(c["old"]["year_branches"])
    require(native["distinct_same_group"] and native["spring_status_of_shared_group"] == "相"
            and native["inclusive_distance"] == 5 and native["combined_gate"], "V04-79 spring pair")
    pairs = [seasonal_pair(x + y) for x, y in product(ring, repeat=2)]
    require(all(x["distinct_same_group"] == (x["inclusive_distance"] == 5) for x in pairs),
            "V04-79 spacing and group are redundant under this partition")
    controls = {k:seasonal_pair(v) for k, v in c.items() if k.startswith("negative_")}
    require(not any(x["combined_gate"] for x in controls.values())
            and controls["negative_same_group_without_spring_gate"]["distinct_same_group"]
            and not controls["negative_same_position"]["distinct_same_group"],
            "V04-79 spacing and seasonal conditions can be separated")

    # Use the one-step age candidates tested in V02-F, not a fitted birth year.
    stems = "甲乙丙丁戊己庚辛壬癸"
    sexagenary = [stems[i % 10] + ring[i % 12] for i in range(60)]

    def age(age, token, anchor_age, direction):
        return sexagenary[(sexagenary.index(token) + (age - anchor_age) * direction) % 60]

    a = c["late_ages"]
    late_age_checks = {
        "male_forward_from_one":age(a["male"], "丙寅", 1, 1),
        "female_reverse_from_one":age(a["female"], "壬申", 1, -1),
        "female_forward_from_one":age(a["female"], "壬申", 1, 1),
        "female_reverse_from_two":age(a["female"], "壬申", 2, -1),
        "original_divergence_reverse_age_eleven":age(11, "壬申", 1, -1),
    }
    require("".join(late_age_checks[k][-1] for k in ("male_forward_from_one", "female_reverse_from_one"))
            == c["old"]["year_branches"] and
            all(late_age_checks[k][-1] != c["old"]["year_branches"][1]
                for k in ("female_forward_from_one", "female_reverse_from_two")),
            "V04-79 later age annotation discriminates the tested candidates only")
    return {
        "scope":"Named textual examples only; no real births, civil-hour reconstruction or empirical prediction.",
        "V04-78":{"first_fixed_anchor":first, "second_native_crossed":second,
                  "later_new_addresses_same_delta":late},
        "V04-79":{"native":native, "controls":controls, "late_age_annotation_comparison":late_age_checks,
                  "ordered_pair_counts":{"total":len(pairs),
                                         "distinct_same_group":sum(x["distinct_same_group"] for x in pairs),
                                         "combined_gate":sum(x["combined_gate"] for x in pairs)}}
    }


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: script EVIDENCE_INDEX.json [REPO_ROOT]")
    root = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parents[1]
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    print(json.dumps(replay(read(Path(sys.argv[1])), root), ensure_ascii=False, indent=2))
