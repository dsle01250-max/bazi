#!/usr/bin/env python3
"""Minimal reconstruction of the Chiljeongsan Oepyeon node epoch interface."""

ARCSEC_PER_PALACE = 30 * 60 * 60
FULL_CIRCLE = 12 * ARCSEC_PER_PALACE


def sexa(palace: int, degree: int, minute: int, second: int = 0) -> int:
    return palace * ARCSEC_PER_PALACE + degree * 3600 + minute * 60 + second


def unpack(value: int) -> tuple[int, int, int, int]:
    value %= FULL_CIRCLE
    palace, value = divmod(value, ARCSEC_PER_PALACE)
    degree, value = divmod(value, 3600)
    minute, second = divmod(value, 60)
    return palace, degree, minute, second


# Direct transcription from Sejong sillok vol. 159 table images.
total_780 = sexa(3, 20, 25)
zero_5 = sexa(3, 3, 50)
epoch_response = sexa(8, 10, 45)

oepyeon_785 = (total_780 + zero_5 + epoch_response) % FULL_CIRCLE
assert unpack(oepyeon_785) == (3, 5, 0, 0)

# Qizheng Tuibu says to sum the four tables directly. If, and only if, its
# missing table used the same increments, the fixed response must have been
# folded into one table. This is a candidate conversion, not a recovered row.
candidate_qizheng_total_780 = (total_780 + epoch_response) % FULL_CIRCLE
assert unpack(candidate_qizheng_total_780) == (0, 1, 10, 0)
assert (candidate_qizheng_total_780 + zero_5) % FULL_CIRCLE == oepyeon_785

# The Oepyeon integer-minute day table follows nearest-minute rounding of
# the explicit 3'11" daily motion, with exact half minutes rounded down.
# These selected entries are visible in 0104_h.
visible_day_minutes = {1: 3, 2: 6, 3: 10, 10: 32, 19: 60, 30: 95}
for day, shown in visible_day_minutes.items():
    calculated = (day * 191 + 29) // 60
    assert calculated == shown, (day, calculated, shown)

print(
    "PASS "
    f"oepyeon_785={unpack(oepyeon_785)} "
    f"candidate_folded_total_780={unpack(candidate_qizheng_total_780)} "
    f"day_checks={len(visible_day_minutes)}"
)
