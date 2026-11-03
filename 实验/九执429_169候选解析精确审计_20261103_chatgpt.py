#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exact-rational audit of the Jiuzhi 429/169/703 omitted-tithi rule.

This script exposes candidate parses; it does NOT claim to resolve the
original syntax. All calendar arithmetic is integer/rational.
"""
from __future__ import annotations
from fractions import Fraction
import json

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SEXAGENARY = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]
WEEKDAYS = ("星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日")


def jdn_julian(year: int, month: int, day: int) -> int:
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - 32083


def weekday_from_jdn(jdn: int) -> str:
    return WEEKDAYS[jdn % 7]


def sexagenary_from_jdn(jdn: int) -> str:
    # Gregorian 2000-01-07 is the conventional 甲子 anchor, JDN 2451551.
    return SEXAGENARY[(jdn - 2451551) % 60]


def divmod_candidate(n_tithi: int, constant: int) -> dict:
    numerator = 11 * n_tithi + constant
    quotient, remainder = divmod(numerator, 703)
    elapsed = n_tithi - quotient
    return {
        "constant": constant,
        "numerator": numerator,
        "quotient": quotient,
        "remainder": remainder,
        "elapsed_days": elapsed,
        "elapsed_mod_60": elapsed % 60,
        "elapsed_mod_7": elapsed % 7,
    }


def candidate_models(n_tithi: int) -> dict:
    q169, r169 = divmod(11 * n_tithi + 169, 703)
    q598, r598 = divmod(11 * n_tithi + 429 + 169, 703)
    q_pre, r_pre = divmod(11 * (n_tithi + 429) + 169, 703)
    models = {
        "A_169_only": (n_tithi, q169, r169),
        "B_429_plus_169_in_numerator": (n_tithi, q598, r598),
        "C_429_as_whole_day_quotient_offset": (n_tithi, 429 + q169, r169),
        "D_429_before_multiplication": (n_tithi, q_pre, r_pre),
        "E_common_integer_origin": (n_tithi + 429, 429 + q169, r169),
        "F_upper_register_only": (n_tithi + 429, q169, r169),
        "G_lower_register_only": (n_tithi, 429 + q169, r169),
    }
    out = {}
    for name, (upper, lower, remainder) in models.items():
        elapsed = upper - lower
        out[name] = {
            "upper": upper,
            "lower_omitted_days": lower,
            "remainder": remainder,
            "elapsed_days": elapsed,
            "elapsed_mod_60": elapsed % 60,
            "elapsed_mod_7": elapsed % 7,
        }
    out["B_429_plus_169_in_numerator"]["normalized_remainder_after_429_mod_703"] = (
        (r598 - 429) % 703
    )
    return out


def first_quotient_divergence() -> dict:
    for n in range(703):
        qa, ra = divmod(11 * n + 169, 703)
        qb, rb = divmod(11 * n + 598, 703)
        if qa != qb:
            return {
                "N_tithi": n,
                "169_only": {"q": qa, "r": ra},
                "429_plus_169": {"q": qb, "r": rb},
            }
    raise AssertionError("No quotient divergence in one 703-tithi cycle")


def run() -> dict:
    base_months = 57 * 12
    leap_months, leap_remainder = divmod(base_months * 7 + 132, 228)
    total_lunations = base_months + leap_months
    n57 = total_lunations * 30
    assert (base_months, leap_months, leap_remainder) == (684, 21, 132)
    assert (total_lunations, n57) == (705, 21150)

    c169 = divmod_candidate(n57, 169)
    c160 = divmod_candidate(n57, 160)
    c429_169 = divmod_candidate(n57, 598)
    c429_160 = divmod_candidate(n57, 589)
    assert (c169["quotient"], c169["remainder"]) == (331, 126)
    assert (c429_169["quotient"], c429_169["remainder"]) == (331, 555)
    assert (c160["quotient"], c160["remainder"]) == (331, 117)
    assert (c429_160["quotient"], c429_160["remainder"]) == (331, 546)
    assert (c429_169["remainder"] - 429) % 703 == 126
    assert (c429_160["remainder"] - 429) % 703 == 117
    assert c169["elapsed_days"] == c429_169["elapsed_days"] == 20819

    models = candidate_models(n57)
    assert models["A_169_only"]["elapsed_days"] == 20819
    assert models["B_429_plus_169_in_numerator"]["elapsed_days"] == 20819
    assert models["E_common_integer_origin"]["elapsed_days"] == 20819
    assert models["C_429_as_whole_day_quotient_offset"]["elapsed_days"] == 20390
    assert models["D_429_before_multiplication"]["elapsed_days"] == 20813
    assert models["F_upper_register_only"]["elapsed_days"] == 21248
    assert models["G_lower_register_only"]["elapsed_days"] == 20390
    assert models["A_169_only"]["elapsed_mod_60"] == 59
    assert models["A_169_only"]["elapsed_mod_7"] == 1
    assert models["B_429_plus_169_in_numerator"]["elapsed_mod_60"] == 59
    assert models["B_429_plus_169_in_numerator"]["elapsed_mod_7"] == 1

    divergence = first_quotient_divergence()
    assert divergence == {
        "N_tithi": 10,
        "169_only": {"q": 0, "r": 279},
        "429_plus_169": {"q": 1, "r": 5},
    }

    jdn_657 = jdn_julian(657, 3, 20)
    jdn_714_feb = jdn_julian(714, 2, 19)
    jdn_714_mar = jdn_julian(714, 3, 20)
    assert (jdn_657, jdn_714_feb, jdn_714_mar) == (1961106, 1981896, 1981925)
    assert jdn_714_mar - jdn_657 == 20819
    assert jdn_714_feb - jdn_657 == 20790
    assert weekday_from_jdn(jdn_657) == "星期一"
    assert weekday_from_jdn(jdn_714_mar) == "星期二"
    assert sexagenary_from_jdn(jdn_714_mar) == "戊午"
    gengshen = SEXAGENARY.index("庚申")
    assert SEXAGENARY[(gengshen + 59 - 1) % 60] == "戊午"

    n152 = 8 * 235 * 30
    q_romaka, r_romaka = divmod(11 * n152 + 514, 703)
    assert (n152, q_romaka, r_romaka) == (56400, 883, 165)
    simple_difference = Fraction(169 - r_romaka, 703)
    assert simple_difference == Fraction(4, 703)
    exact_romaka = Fraction(514, 703) + Fraction(56400 * 16547, 1057500)
    exact_fraction = exact_romaka - (exact_romaka.numerator // exact_romaka.denominator)
    exact_difference = Fraction(169, 703) - exact_fraction
    assert exact_fraction == Fraction(12539, 52725)
    assert exact_difference == Fraction(136, 52725)

    return {
        "57_year_input": {
            "base_months": base_months,
            "intercalary_months": leap_months,
            "intercalary_remainder": leap_remainder,
            "total_lunations": total_lunations,
            "mean_tithis": n57,
        },
        "57_year_candidates": {
            "169_only": c169,
            "160_only": c160,
            "429_plus_169": c429_169,
            "429_plus_160": c429_160,
            "remainder_555_minus_429": (c429_169["remainder"] - 429) % 703,
        },
        "candidate_register_models": models,
        "first_quotient_divergence": divergence,
        "date_bridge": {
            "657_03_20_Julian": {"JDN": jdn_657, "weekday": weekday_from_jdn(jdn_657),
                                  "sexagenary": sexagenary_from_jdn(jdn_657)},
            "714_02_19_Julian": {"JDN": jdn_714_feb, "elapsed": jdn_714_feb - jdn_657},
            "714_03_20_Julian": {"JDN": jdn_714_mar, "elapsed": jdn_714_mar - jdn_657,
                                  "weekday": weekday_from_jdn(jdn_714_mar),
                                  "sexagenary": sexagenary_from_jdn(jdn_714_mar)},
        },
        "romaka_152_year_bridge": {
            "tithis": n152,
            "simple_11_703_quotient": q_romaka,
            "simple_remainder": r_romaka,
            "simple_phase_difference_days": str(simple_difference),
            "simple_phase_difference_seconds": float(simple_difference * 86400),
            "exact_yuga_phase": str(exact_fraction),
            "exact_yuga_difference": str(exact_difference),
            "exact_yuga_difference_seconds": float(exact_difference * 86400),
        },
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
    print("PASS")
