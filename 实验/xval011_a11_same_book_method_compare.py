#!/usr/bin/env python3
"""XVAL-011-A11: compare the natal yellow/black rule with the same-book Anming method.

This is a structural regression, not a claim that either rule is astronomically valid.
The source OCR and the exact use of the yellow/black output remain open.
"""
from itertools import product
import json

STEMS = ("甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸")
BRANCHES = ("子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥")

# One code per adjacent NaYin pair in the 60-year sequence:
# water=1, fire=2, wood=3, metal=4, earth=5.
NAYIN_PAIR_CODES = (
    4, 2, 3, 5, 4, 2, 1, 5, 4, 3,
    1, 5, 2, 3, 1, 4, 2, 3, 5, 4,
    2, 1, 5, 4, 3, 1, 5, 2, 3, 1,
)

SIDEREAL_ROTATION_DEG_PER_MEAN_SOLAR_DAY = 360.98564736629


def legal_year_pillars():
    """Yield all 60 legal sexagenary year pillars with branch, polarity and NaYin code."""
    assert len(NAYIN_PAIR_CODES) == 30
    for cycle_index in range(60):
        stem_index = cycle_index % 10
        branch_index = cycle_index % 12
        sigma = 1 if stem_index % 2 == 0 else -1
        assert stem_index % 2 == branch_index % 2
        yield {
            "cycle_index": cycle_index,
            "stem": STEMS[stem_index],
            "branch": BRANCHES[branch_index],
            "year_branch_index": branch_index,
            "sigma": sigma,
            "nayin_code": NAYIN_PAIR_CODES[cycle_index // 2],
        }


def yellow_black(year_branch, sigma, month, day, hour, nayin):
    """Frozen XVAL-011 formula; hour 子=0, month/day count starts at 1."""
    base = (year_branch + sigma * (month - day + hour)) % 12
    yellow = (base + sigma * (nayin - 1)) % 12
    black = (base - sigma * (nayin - 1)) % 12
    return base, yellow, black


def run_regression():
    years = list(legal_year_pillars())
    assert len(years) == 60

    state_count = 0
    hour_step_tests = 0
    day_step_tests = 0
    month_boundary_tests = 0
    month_start_tests = 0
    polarity_counts = {"+1": 0, "-1": 0}

    for year in years:
        y = year["year_branch_index"]
        sigma = year["sigma"]
        n = year["nayin_code"]
        polarity_counts["+1" if sigma == 1 else "-1"] += 1

        for month, day, hour in product(range(1, 13), range(1, 31), range(12)):
            base, yellow, black = yellow_black(y, sigma, month, day, hour, n)
            state_count += 1

            # Advancing one two-hour branch moves both outputs by sigma.
            next_state = yellow_black(y, sigma, month, day, (hour + 1) % 12, n)
            assert (next_state[0] - base) % 12 == sigma % 12
            assert (next_state[1] - yellow) % 12 == sigma % 12
            assert (next_state[2] - black) % 12 == sigma % 12
            hour_step_tests += 1

            # Inside a month, advancing the day number moves both outputs by -sigma.
            if day < 30:
                next_state = yellow_black(y, sigma, month, day + 1, hour, n)
                assert (next_state[0] - base) % 12 == (-sigma) % 12
                assert (next_state[1] - yellow) % 12 == (-sigma) % 12
                assert (next_state[2] - black) % 12 == (-sigma) % 12
                day_step_tests += 1

        # At a month boundary of length L, the jump is sigma*L branches.
        for month, hour, month_length in product(range(1, 13), range(12), (29, 30)):
            last = yellow_black(y, sigma, month, month_length, hour, n)
            next_month_first = yellow_black(y, sigma, month + 1, 1, hour, n)
            expected = (sigma * month_length) % 12
            for idx in range(3):
                assert (next_month_first[idx] - last[idx]) % 12 == expected
            month_boundary_tests += 1

        # At the same day number (初一), the month index advances one branch.
        for month, hour in product(range(1, 13), range(12)):
            current = yellow_black(y, sigma, month, 1, hour, n)
            next_month = yellow_black(y, sigma, month + 1, 1, hour, n)
            for idx in range(3):
                assert (next_month[idx] - current[idx]) % 12 == sigma % 12
            month_start_tests += 1

    # A method whose only variable inputs are monthly general J and hour H,
    # with a fixed horizon marker, cannot vary when D or N changes at fixed J,H.
    # The yellow/black formula does vary: this is a counterexample to identity
    # between the two methods, not a claim about the exact Anming arithmetic.
    same_j_h_d1 = yellow_black(0, 1, 1, 1, 0, 4)[1:]
    same_j_h_d2 = yellow_black(0, 1, 1, 2, 0, 4)[1:]
    same_j_h_n1 = yellow_black(0, 1, 1, 1, 0, 1)[1:]
    assert same_j_h_d1 != same_j_h_d2
    assert same_j_h_d1 != same_j_h_n1

    nominal_2h_step = 360.0 / 24.0 * 2.0
    sidereal_2h_step = SIDEREAL_ROTATION_DEG_PER_MEAN_SOLAR_DAY / 24.0 * 2.0
    sidereal_daily_excess = SIDEREAL_ROTATION_DEG_PER_MEAN_SOLAR_DAY - 360.0

    return {
        "node": "XVAL-011-A11",
        "legal_year_pillars": len(years),
        "formal_state_grid_count": state_count,
        "day_domain_note": "D=1..30 is a formal algebraic grid; not every actual lunar month has 30 days.",
        "hour_step_tests": hour_step_tests,
        "day_step_tests": day_step_tests,
        "month_boundary_tests": month_boundary_tests,
        "month_start_tests": month_start_tests,
        "polarity_counts": polarity_counts,
        "hour_step": {
            "branches_per_step": 1,
            "nominal_hours_per_step": 2,
            "degrees_per_step": nominal_2h_step,
            "direction": "sigma (reverses with year-stem polarity)",
            "full_cycle": "12 branches = 24 nominal hours = 360 degrees",
        },
        "sidereal_comparison": {
            "sidereal_degrees_per_two_hours": sidereal_2h_step,
            "nominal_minus_sidereal_degrees_per_two_hours": nominal_2h_step - sidereal_2h_step,
            "sidereal_daily_excess_degrees": sidereal_daily_excess,
        },
        "month_boundary": {
            "29_day_month_jump_mod_12": 5,
            "30_day_month_jump_mod_12": 6,
            "same_ordinal_day_one_across_month_starts": 1,
        },
        "same_month_general_and_hour_counterexamples": {
            "vary_day": {"D1": list(same_j_h_d1), "D2": list(same_j_h_d2)},
            "vary_nayin": {"N1": list(same_j_h_n1), "N4": list(same_j_h_d1)},
        },
        "status": "PASS",
        "caveats": [
            "This is an algebraic regression of the frozen formula, not a historical case validation.",
            "The Anming source gives month-general plus birth-hour and horizon 卯; its exact inclusive-count convention is not reconstructed here.",
            "The Xue Fengzuo text is currently available through OCR; exact variants require scan collation.",
            "No positive natal yellow/black label has been established.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_regression(), ensure_ascii=False, indent=2))
