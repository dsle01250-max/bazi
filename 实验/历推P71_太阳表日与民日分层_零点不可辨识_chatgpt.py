#!/usr/bin/env python3
"""P71: keep 360 solar-table days and civil days as separate typed coordinates."""
from fractions import Fraction
def slot(month, day):
    assert 1 <= month <= 12 and 1 <= day <= 30
    return 30*(month-1)+day-1
a,b,c,d=(slot(1,6),slot(4,29),slot(8,17),slot(9,2))
assert (a,b,c,d)==(5,118,226,241)
assert b-a+1 == 114
assert c-b+1 == 109
assert d-c == 15
year_mean=Fraction(36525,100)
solar_day_civil_mean=year_mean/360
assert solar_day_civil_mean==Fraction(487,480)
assert 15*solar_day_civil_mean==Fraction(487,32)
# Internal differences are invariant under arbitrary solar-month origin shift.
for origin in range(360):
    mapped=[origin+x for x in (a,b,c,d)]
    assert tuple(mapped[i+1]-mapped[i] for i in range(3)) == (113,108,15)
print("PASS: origin-unidentifiable by differences, 15 solar days =",float(Fraction(487,32)),"mean civil days")
print("H_YANO: 930 candidate = second-station cell")
print("H_JIE: 930 candidate = 15 solar-table days after that cell")
print("NO CLAIM: calendar date or actual station fixed")
