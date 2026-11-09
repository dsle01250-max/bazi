#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推144L: 崇天历(1024)与元祐观天历(1092)注历协议对照、混合秒母算例。
Only structural E1 and textual E2. No historical folio reads of 进/退二位 or 27朏.
Sources (electronic witnesses; NOT 2 physical originals):
https://zh.wikisource.org/wiki/宋史/卷071
https://zh.wikisource.org/wiki/宋史/卷072
https://zh.wikisource.org/wiki/宋史/卷077
Physical scan carriers (target leaves NOT READ):
https://commons.wikimedia.org/wiki/File:CADAL06060932_宋史·卷七十六~卷七十七.djvu
https://commons.wikimedia.org/wiki/File:NLC016-HWRB201817020-1836_宋史_四百九十六卷目錄三卷_第17冊.pdf
"""
from fractions import Fraction as F

# 《崇天历》71 (步气朔) 秒法36, 《崇天历》72 (步日躔) 秒法100.
QI_SECOND_RADIX=36
STAR_SECOND_RADIX=100
COMMON_RADIX=QI_SECOND_RADIX*STAR_SECOND_RADIX
def mixed_second_add(star_seconds,qi_seconds):
    """宋史72：先以36乘赤道秒、以100乘气策秒，共母3600."""
    numerator=QI_SECOND_RADIX*star_seconds+STAR_SECOND_RADIX*qi_seconds
    return F(numerator,COMMON_RADIX)
for star in (0,1,57,99):
    for qi in (0,1,12,35):
        assert mixed_second_add(star,qi)==F(star,100)+F(qi,36)
assert mixed_second_add(57,12)==F(57,100)+F(12,36)
# Do NOT transport another calendar's seconds convention to 《观天历》77.
# 《观天历》77 in the seasonal section says "以上秒母同三十六" for
# earlier 步气朔, then prints 日躔 秒五十七 without a confirmed source-page
# radix declaration in this edition. The identity survives ANY shared radix.
TROPICAL=F(4393880)
def solar_clock_fingerprint(radix):
    assert radix>=58  # only normalized fractional 57/radix in this sensitivity.
    frac=F(57,radix)
    sidereal=F(4394034)+frac
    precession=F(154)+frac
    assert sidereal-TROPICAL==precession
    circle_ancient_deg=sidereal/F(12030)
    modern_arcsec_per_yr=F(1296000)*precession/sidereal
    return circle_ancient_deg,modern_arcsec_per_yr
for radix in (60,100,1000):
    solar_clock_fingerprint(radix)
assert F(45)<solar_clock_fingerprint(100)[1]<F(46)
assert abs(float(solar_clock_fingerprint(100)[1])-45.58970049250204)<1e-11
assert solar_clock_fingerprint(100)[1] != solar_clock_fingerprint(60)[1]
# 57/36 would be an improper 'seconds' value. This is a red flag, NOT
# a proof impossible (the transmitted ancient number could be unnormalized).
assert F(57,36)>1
# Textual classifiers: structural continuity != identical implementation.
CALENDARS={
 "崇天历":{
    "specified_epoch":1024,
    "calendar_radix":10590,
    "moon_advance_gate":"sunset_fraction",
    "max_consecutive_big":3,
    "max_consecutive_small":2,
    "eclipse_exception":True,
    "nonlocal_adjustment":"some eclipse cases: consider neighboring 1-2 months"
 },
 "元祐观天历":{
    "specified_epoch":1092,
    "calendar_radix":12030,
    "moon_advance_gate":"autumn_three_quarters_plus_spring_specific",
    "max_consecutive_big":3,
    "max_consecutive_small":2,
    "eclipse_exception":True,
    "nonlocal_adjustment":"not demonstrated in same text"
 }
}
assert set(c["max_consecutive_big"] for c in CALENDARS.values())=={3}
assert set(c["max_consecutive_small"] for c in CALENDARS.values())=={2}
assert len({c["moon_advance_gate"] for c in CALENDARS.values()})==2
assert len({c["calendar_radix"] for c in CALENDARS.values()})==2
if __name__=="__main__":
    print("宋史 71/72 explicit mixed-radix conversion:",
          float(mixed_second_add(57,12)),
          "= (36*57+100*12)/3600")
    for radix in (60,100,1000):
        c,p=solar_clock_fingerprint(radix)
        print("观天步日躔 seconds radix SENSITIVITY ONLY",radix,
              "circle ancient degrees",float(c),
              "modern arcsec/year",float(p))
    print("Calendar protocol categories:",CALENDARS)
    print("PASS 144L structural cross-calendar tests.")
    print("NO manuscript/physical page yet inspected: 进/退 and lunar-turn day27 remain UNREAD.")
