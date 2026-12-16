#!/usr/bin/env python3
"""XVAL-011-A12: exact bridge between Bazi Mingong, yellow/black base and stem derivations."""
from itertools import product
import json

STEMS = ("甲","乙","丙","丁","戊","己","庚","辛","壬","癸")
BRANCHES = ("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")


def mingong_from_plate(month, hour):
    """三命通会: 正月从子起逆数；出生时加在生月位，顺行至地盘卯。"""
    month_slot = (1 - month) % 12
    return (hour + 3 - month_slot) % 12


def mingong_closed(month, hour):
    """Closed form using month=1..12 and 子时=0."""
    return (month + hour + 2) % 12


def yellow_base(year_branch, sigma, month, day, hour):
    return (year_branch + sigma * (month - day + hour)) % 12


def reflection(g, x):
    return (g - 1 - x) % 12


def tiger_rat(anchor_stem, branch):
    """Both 五虎遁 and 五鼠遁 use this same affine operator."""
    return (2 * anchor_stem + branch) % 10


def run_regression():
    plate_tests = 0
    for month, hour in product(range(1, 13), range(12)):
        assert mingong_from_plate(month, hour) == mingong_closed(month, hour)
        plate_tests += 1

    identity_tests = 0
    for cycle_index in range(60):
        year_stem = cycle_index % 10
        year_branch = cycle_index % 12
        sigma = 1 if year_stem % 2 == 0 else -1
        for month, day, hour in product(range(1, 13), range(1, 31), range(12)):
            g = mingong_closed(month, hour)
            b1 = yellow_base(year_branch, sigma, month, day, hour)
            b2 = (year_branch + sigma * (g - day - 2)) % 12
            assert b1 == b2
            identity_tests += 1

    reflection_tests = 0
    for month, day, hour, first_day_branch in product(
        range(1, 13), range(1, 31), range(12), range(12)
    ):
        g = mingong_closed(month, hour)
        day_branch = (first_day_branch + day - 1) % 12
        q1 = (month - day + hour) % 12
        q2 = (reflection(g, day_branch) + first_day_branch - 2) % 12
        assert q1 == q2
        reflection_tests += 1

    involution_tests = 0
    for g, x in product(range(12), range(12)):
        assert reflection(g, reflection(g, x)) == x
        involution_tests += 1

    tiger_tests = rat_tests = anchor_pair_tests = 0
    preimages = {}
    for anchor_stem, branch in product(range(10), range(12)):
        derived = tiger_rat(anchor_stem, branch)
        assert derived % 2 == branch % 2
        assert tiger_rat((anchor_stem + 5) % 10, branch) == derived
        preimages[(derived, branch)] = preimages.get((derived, branch), 0) + 1
        tiger_tests += 1
        rat_tests += 1
        anchor_pair_tests += 1

    assert len(preimages) == 60
    assert set(preimages.values()) == {2}

    # Conditional C002 control values from XVAL-011-A8.
    month, day, hour = 11, 17, 10
    year_branch, sigma, nayin_month = 9, -1, 2
    g = mingong_closed(month, hour)
    base = yellow_base(year_branch, sigma, month, day, hour)
    yellow = (base + sigma * (nayin_month - 1)) % 12
    black = (base - sigma * (nayin_month - 1)) % 12

    return {
        "node": "XVAL-011-A12",
        "plate_operation_tests": plate_tests,
        "yellow_base_identity_tests": identity_tests,
        "day_branch_reflection_tests": reflection_tests,
        "reflection_involution_tests": involution_tests,
        "five_tiger_tests": tiger_tests,
        "five_rat_tests": rat_tests,
        "anchor_pair_invariance_tests": anchor_pair_tests,
        "valid_derived_pillar_pairs": len(preimages),
        "preimages_per_derived_pair": sorted(set(preimages.values())),
        "c002_conditional": {
            "bazi_mingong_index": g,
            "bazi_mingong": BRANCHES[g],
            "recorded_astrological_mingong": "午",
            "branch_gap": (6 - g) % 12,
            "yellow_black_base": BRANCHES[base],
            "month_nayin_pair": [BRANCHES[yellow], BRANCHES[black]],
            "status": "CONDITIONAL; original C002 microfilm not yet inspected",
        },
        "status": "PASS",
        "caveats": [
            "Algebraic identities do not prove historical transmission.",
            "D=1..30 is a formal state grid, not a claim that every lunar month has 30 days.",
            "C002 date/time remains conditional pending original three-frame microfilm.",
            "No primary natal case with an explicit yellow/black output has been found.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_regression(), ensure_ascii=False, indent=2))
