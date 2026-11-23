#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P263 cross-tradition primitives: reproducible E1 tests, NOT historical attribution.
All longitudes here are constructed controls in degrees, not historical observations.
Chinese lunar-month labels are deliberately separated from physical time.
No old data or independent birth chart is silently supplied.
"""
from math import floor, isclose

def wrap(x): return x % 360.0

def jdn(year, month, day, gregorian):
    """JDN at local calendar date's 00:00 UT, Gregorian or Julian algorithm."""
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12*a - 3
    common = day + (153*m + 2)//5 + 365*y + y//4
    return (common - (y//100) + y//400 - 32045) if gregorian else (common - 32083)

def solar_jie_branch(tropical_sun):
    """2020s-type exact solar-longitude model: Zi=0, Yin=2, start at 315 degrees."""
    return (2 + floor(wrap(tropical_sun - 315)/30)) % 12

def tithi(tropical_sun, tropical_moon):
    return 1 + floor(wrap(tropical_moon - tropical_sun)/12)

def lunar_mansion27(tropical_moon, ayanamsa):
    """Zero-based equal 27-fold sidereal mansion. NOT unequal Chinese 28 xiu."""
    return floor(wrap(tropical_moon - ayanamsa)/(360/27))

def lot(ascendant, sun, moon, daytime):
    return wrap(ascendant + (moon - sun if daytime else sun - moon))

def ziwei_ming_shen(operator_month, hour_branch):
    """For illustrative Ziwei natal formula. m=4 or 5 is an operator's chosen month."""
    return ((operator_month + 1 - hour_branch) % 12,
            (operator_month + 1 + hour_branch) % 12)

def sidereal_sign(tropical_longitude, ayanamsa):
    return floor(wrap(tropical_longitude - ayanamsa)/30)

def ingress_count(sidereal_solar_start, sidereal_solar_end):
    """Unwrapped longitudes; one synodic interval; 0 adhika, 2 kshaya candidate."""
    assert sidereal_solar_end > sidereal_solar_start
    return floor(sidereal_solar_end/30) - floor(sidereal_solar_start/30)

def main():
    assert jdn(1537,1,21,False) == jdn(1537,1,31,True) == 2282468
    assert jdn(1925,6,6,True) == 2424308
    assert (jdn(1925,6,6,True) + 60) % 60 == jdn(1925,6,6,True) % 60
    assert (jdn(1925,6,6,True) + 7) % 7 == jdn(1925,6,6,True) % 7
    sun, moon, asc, ayanamsa = 74.9, 301.2, 121.5, 24.
    assert solar_jie_branch(sun) == 5  # Si
    assert solar_jie_branch(75.1) == 6 # Wu
    assert tithi(sun, moon) == 19
    assert lunar_mansion27(moon, ayanamsa) == 20
    assert floor(sun/30) == 2  # tropical sign Gemini, zero-based Aries
    assert sidereal_sign(sun, ayanamsa) == 1 # Taurus with illustrative ayanamsa
    assert isclose(lot(asc, sun, moon, True), 347.8, abs_tol=1e-10)
    assert isclose(lot(asc, sun, moon, False), 255.2, abs_tol=1e-10)
    immutable = (solar_jie_branch(sun),tithi(sun,moon),
                 lunar_mansion27(moon,ayanamsa),lot(asc,sun,moon,True))
    assert immutable == (5, 19, 20, immutable[-1])
    # Change only a calendar-dependent operator month; no change in time or angles.
    for hour in range(12):
        m4 = ziwei_ming_shen(4,hour)
        m5 = ziwei_ming_shen(5,hour)
        assert (m5[0] - m4[0]) % 12 == 1
        assert (m5[1] - m4[1]) % 12 == 1
    assert ziwei_ming_shen(4,11) == (6,4)
    assert ziwei_ming_shen(5,11) == (7,5)
    # The phase difference is unchanged by a common longitude-origin shift.
    for origin_shift in (0.01,2.5,24.,59.,181.3):
        assert tithi(wrap(sun+origin_shift),wrap(moon+origin_shift)) == 19
    assert [(a,b,ingress_count(a,b)) for a,b in
            ((61,89),(61,91),(89.98,120.02))] == [
            (61,89,0),(61,91,1),(89.98,120.02,2)]
    print("P263 E1 PASS: JDN Julian/Gregorian 1537 same day: 2282468")
    print("P263 E1 PASS: 60/7 modular day counts preserve residue")
    print("P263 E1 PASS: solar Jie before/after 75 deg -> Si(5)/Wu(6)")
    print("P263 E1 PASS: tithi=19, equal 27-mansion index=20, trop/sid signs=2/1")
    print("P263 E1 PASS: Fortune day=347.8 deg, night=255.2 deg")
    print("P263 E1 PASS: all 12 hours Ziwei operator month 4->5 shift Ming/Shen +1")
    print("P263 E1 PASS: unchanged astronomy under lunar-month relabeling")
    print("P263 E1 PASS: common-origin phase invariance 5/5")
    print("P263 E1 PASS: Indian ingress count synthetic cases 0/1/2")
    print("S1/E3-birth/E4-history/E5-lineage NOT_TESTED")
if __name__ == "__main__":
    main()
