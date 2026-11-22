#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P199: three-day discriminator from same-book E2 左辅右弼/三台八座口诀.
NO source-image decoding, NO independent S1 ancient ink, NO historical E3.
"""
import json

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def branch(i):
    return BRANCHES[i % 12]

def assistants(operational_month):
    if type(operational_month) is not int or not 1 <= operational_month <= 12:
        raise ValueError("Operational month m must be an integer in 1..12; no leap month inferred")
    # 正月左辅辰(4)顺行；正月右弼戌(10)逆行
    left = (4 + (operational_month - 1)) % 12
    right = (10 - (operational_month - 1)) % 12
    return left, right

def day_stars(operational_month, lunar_day):
    if type(lunar_day) is not int or not 1 <= lunar_day <= 30:
        raise ValueError("Lunar day must be a valid day 1..30")
    left, right = assistants(operational_month)
    tai = (left + lunar_day - 1) % 12
    ba = (right - (lunar_day - 1)) % 12
    return {"month": operational_month, "day": lunar_day,
            "左辅": branch(left), "右弼": branch(right),
            "三台": branch(tai), "八座": branch(ba),
            "三台_index": tai, "八座_index": ba}

def purple_gold_four(lunar_day):
    # Frozen P184/P196 scheme: quotient and odd/even complement.
    k = 4
    q = (lunar_day + k - 1) // k
    e = q * k - lunar_day
    return branch(2 + q - 1 + (e if e % 2 == 0 else -e))

def run():
    result = [day_stars(11, d) for d in (14, 24, 27)]
    assert [(r["三台"],r["八座"]) for r in result] == [
        ("卯","亥"), ("丑","丑"), ("辰","戌")]
    assert all(r["左辅"] == "寅" and r["右弼"] == "子" for r in result)
    assert [purple_gold_four(d) for d in (14,24,27)] == ["未"] * 3
    assert (day_stars(1,1)["三台"], day_stars(1,1)["八座"]) == ("辰","戌")
    assert (day_stars(11,1)["三台"], day_stars(11,1)["八座"]) == ("寅","子")
    # Universal 12-month x 30-day exact arithmetic test.
    tests = 0
    for m in range(1, 13):
        l, r = assistants(m)
        assert (l + r) % 12 == 2
        for d in range(1,31):
            x = day_stars(m,d)
            assert (x["三台_index"] + x["八座_index"]) % 12 == 2
            tests += 1
    assert tests == 360
    # Pairs contain only d mod 12 (not unique birth-day among 1..30).
    assert all(day_stars(11,d)["三台"] == day_stars(11,d+12)["三台"]
               for d in range(1,19))
    assert all(day_stars(11,d)["八座"] == day_stars(11,d+12)["八座"]
               for d in range(1,19))
    assert len({day_stars(11,d)["三台"] for d in range(1,31)}) == 12
    for z in range(12):
        # Separate fixed reflection identity in previously frozen main-star chain:
        sun = (z-3) % 12
        moon = (5-z) % 12
        assert (sun+moon) % 12 == 2
    return {
        "stage":"P199", "grade":"E1 arithmetic + same-source E2 operational rules",
        "operational_month":11,
        "candidate_days":[14,24,27],
        "candidate_predictions":result,
        "tests_passed":tests,
        "universal_pair_axis": "(三台+八座) mod 12 = 2 (子0)",
        "second_pair_axis": "(太阳+太阴) mod 12 = 2 (子0)",
        "caution": "Shared axis is a derived involution, not independent historical-lineage evidence",
        "day_identifiability":"unique among the three prefiltered days; only d mod 12 in full 1..30 range",
        "historical_month_label_verified":False,
        "source_image_absolute_star_read":False,
        "s1_day_original_text_verified":False,
        "historical_birth_E3":False,
        "prospective_blind_test":False
    }

if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
