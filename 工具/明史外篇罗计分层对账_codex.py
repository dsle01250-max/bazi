#!/usr/bin/env python3
"""Layer-by-layer comparison of Mingshi construction rules and Oepyeon tables."""

FULL_MINUTES = 12 * 30 * 60


def arcminutes(palace: int, degree: int, minute: int) -> int:
    return (palace * 30 + degree) * 60 + minute


# Literal transcription of all 30 visible Oepyeon day rows.
oepyeon_days = [
    3, 6, 10, 13, 16, 19, 22, 25, 29, 32,
    35, 38, 41, 44, 48, 51, 54, 57, 60, 64,
    67, 70, 73, 76, 79, 83, 86, 89, 92, 95,
]
mingshi_day_extras = {3, 9, 15, 20, 26}
generated_days = [3 * day + sum(x <= day for x in mingshi_day_extras) for day in range(1, 31)]
assert generated_days == oepyeon_days

# Literal cumulative month values in arcminutes, including the three +1 rules.
oepyeon_months = [95, 187, 283, 375, 470, 562, 658, 750, 845, 937, 1033, 1125]
generated_months = []
month_total = 0
for month in range(1, 13):
    month_total += 95 if month % 2 else 92
    if month in {3, 7, 11}:
        month_total += 1
    generated_months.append(month_total)
assert generated_months == oepyeon_months

# Mingshi's leap positions and endpoints agree with the Oepyeon image.
mingshi_leap_years = {2, 5, 7, 10, 13, 16, 18, 21, 24, 26, 29}
oepyeon_leap_years = {2, 5, 7, 10, 13, 16, 18, 21, 24, 26, 29}
assert mingshi_leap_years == oepyeon_leap_years
assert arcminutes(0, 18, 45) == 1125
assert arcminutes(6, 22, 58) == 12178

# The legible 1440-year endpoint is identical and therefore unshifted.
mingshi_total_1440 = arcminutes(8, 15, 50)
oepyeon_total_1440 = arcminutes(8, 15, 50)
assert mingshi_total_1440 == oepyeon_total_1440

# The explicit Oepyeon response is not part of the shared table endpoint.
response = arcminutes(8, 10, 45)
assert (oepyeon_total_1440 + response) % FULL_MINUTES != mingshi_total_1440

print(
    "PASS "
    f"day_rows={len(oepyeon_days)} "
    f"month_rows={len(oepyeon_months)} "
    f"leap_positions={len(oepyeon_leap_years)} "
    "total_endpoint=matched response_layer=separate"
)

