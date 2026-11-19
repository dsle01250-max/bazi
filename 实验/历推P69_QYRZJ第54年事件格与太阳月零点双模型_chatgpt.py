#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P69: QYRZJ Jupiter year-54 event-cell and solar-month origin audit.
No external astronomy package is required.
"""
from decimal import Decimal, getcontext
getcontext().prec = 30

def solar_cell(month:int, day:int)->int:
    assert 1 <= month <= 12 and 1 <= day <= 30
    return (month-1)*30 + (day-1)

# 930 -> Jupiter cycle year 54
idx = ((930-794) % 83) + 1
assert idx == 54
assert 1096-930 == 2*83

# Internal event-cell reconstruction.
appearance = solar_cell(1,6)
first_station = solar_cell(4,29)
second_station = solar_cell(8,17)

assert first_station - appearance == 113
assert (first_station - appearance) + 1 == 114
assert second_station - first_station == 108
assert (second_station - first_station) + 1 == 109
assert abs(Decimal(109) - (Decimal(27)+Decimal("82.5"))) == Decimal("0.5")
assert solar_cell(9,17)-second_station == 30

# Under direct-text JIE model:
# month 8 starts Bai-lu, month 9 starts Han-lu; Sun Jiao9 = Han-lu day 2.
birth_jie = solar_cell(9,2)
elapsed_since_qyrzj_station = birth_jie-second_station
assert elapsed_since_qyrzj_station == 15
assert elapsed_since_qyrzj_station < 27  # still stationary in QYRZJ

tt_into_leave = Decimal("2.74920")
modern_after_birth = Decimal("6.485201642")
assert Decimal(elapsed_since_qyrzj_station) - tt_into_leave == Decimal("12.25080")
assert Decimal(elapsed_since_qyrzj_station) + modern_after_birth == Decimal("21.485201642")
assert tt_into_leave + modern_after_birth == Decimal("9.234401642")

# Under Yano's first-month-at-Yushui model, month 8 starts at autumn equinox;
# Han-lu day 2 is exactly m8 d17, i.e. the transition cell itself.
birth_yano = solar_cell(8,17)
assert birth_yano == second_station

print("PASS")
print("Jupiter cycle year", idx)
print("m1d6 -> m4d29 labeled days", first_station-appearance+1)
print("m4d29 -> m8d17 labeled days", second_station-first_station+1)
print("H_YANO: birth cell == second-station cell", birth_yano == second_station)
print("H_JIE: birth is", elapsed_since_qyrzj_station, "solar days after second-station cell")
print("Do not choose H_YANO/H_JIE without aligned manuscript/version evidence.")
