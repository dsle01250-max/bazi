#!/usr/bin/env python3
"""J159: 1018 tenth-month calendar-boundary counterfactual and identifiability.
Day dates are Julian calendar; standard datetime arithmetic below uses Gregorian
calendar as a SURROGATE solely for within-year differences, which agree with
Julian offsets for the given months. Never present Gregorian formatted dates
as the original Julian dates.
Data: NAOJ calendar database, Senmyoreki page; source-level calendar compilation
not a newly extracted primary diary.
"""
from datetime import date
from math import isclose
# the synthetic date objects encode Julian year/month/day but only differences are used
julian_labels = {
    "8":(1018,9,12), "9":(1018,10,12),
    "10_old":(1018,11,10), "10_recorded":(1018,11,11),
    "11":(1018,12,10), "12":(1019,1,9)
}
def elapsed(a,b):
    # All selected dates are away from any leap-day boundary, so naive
    # Gregorian differences coincide with Julian calendar differences.
    return (date(*julian_labels[b])-date(*julian_labels[a])).days
assert elapsed("8","9")==30
assert elapsed("9","10_old")==29
assert elapsed("10_old","11")==30
assert elapsed("9","10_recorded")==30
assert elapsed("10_recorded","11")==29
assert elapsed("9","11")==59
assert elapsed("11","12")==30
assert elapsed("9","10_old")+elapsed("10_old","11")==elapsed("9","10_recorded")+elapsed("10_recorded","11")==59
# The absolute new-moon instant at Nov 26 in Julian is transformed only by
# the civil calendar day label. It is NOT an independent physical prediction.
assert (date(1018,11,26)-date(1018,11,10)).days+1==17
assert (date(1018,11,26)-date(1018,11,11)).days+1==16
print("A (old): month9 29d, month10 30d")
print("B (recorded): month9 30d, month10 29d")
print("both 59d total; Nov26 is calendar day17 (A) / day16 (B)")
print("identification failure: fixed month boundaries are common to")
print("alternative causes for selecting Nov11; need original unadjusted")
print("conjunction times, rule threshold, or independent reason-for-change testimony.")
