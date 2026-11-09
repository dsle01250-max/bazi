#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""143L: 观天历《宋史》77双限/双除数纯数学指纹与版本异文门禁。
This is a rational reconstruction of the common numerator, not an attested
full Song official algorithm or proof of which book reads 进/退二位.
Sources:
https://zh.wikisource.org/wiki/宋史/卷077
https://www.guoxuemi.com/wk/宋史_(四庫全書本)/卷077
https://skqs.dazhishi.com/show_axyqaopbyq.html
https://commons.wikimedia.org/wiki/File:CADAL06060932_宋史·卷七十六~卷七十七.djvu
The Commons file is a later 四库 physical scan. Target image leaf has NOT been
inspected by this research; do not cite it as physical confirmation.
"""
from fractions import Fraction as F

D = F(12030)
EARLY = F(88) + F(10958, D)
LATE = F(93) + F(8552, D)
HALF_YEAR = F(182) + F(7480, D)
Q_EARLY = F(3294)
Q_LATE = F(3659)
T_EARLY = F(366)
T_LATE = F(407)

assert EARLY + LATE == HALF_YEAR
assert Q_EARLY == 9*T_EARLY
assert Q_LATE == 9*T_LATE - 4

def common_register(x, limit):
    assert 0 <= x <= limit
    return x*(2*limit-x)

def degree_and_accum(x, limit, q_degree, q_accum, shift=100):
    """Unit convention candidate only. '进二位' read as ×100 in SAME register."""
    P = common_register(x, limit)
    return P/q_degree, F(shift)*P/q_accum

def solar_phase(season, t, shift=100):
    """Seasonal piecewise shape, continuous phase t in days after solstice.
    winter: 盈初 A then 盈末 B; summer: 缩初 B then 缩末 A.
    Right and left values at the switch differ slightly even before rounding.
    """
    assert season in ("winter","summer")
    assert F(0) <= t <= HALF_YEAR
    first, second = ((EARLY,LATE) if season=="winter" else (LATE,EARLY))
    if t <= first:
        x=t
        limit=first
        qd,qt=((Q_EARLY,T_EARLY) if season=="winter" else (Q_LATE,T_LATE))
    else:
        x=HALF_YEAR-t
        limit=second
        qd,qt=((Q_LATE,T_LATE) if season=="winter" else (Q_EARLY,T_EARLY))
    degree,accum=degree_and_accum(x,limit,qd,qt,shift)
    sign=1 if season=="winter" else -1
    return sign*degree, sign*accum

E_A,S_A=degree_and_accum(EARLY,EARLY,Q_EARLY,T_EARLY)
E_B,S_B=degree_and_accum(LATE,LATE,Q_LATE,T_LATE)
assert S_A/E_A == 900
assert S_B/E_B == F(100*3659,407) == F(900)-F(400,407)
assert abs(E_A-E_B) < F(1,5000)          # 0.0001735 ancient degrees
assert F(2) < abs(S_A-S_B) < F(9,4)       # time: ~15.82 sec; not zero!
assert abs(S_A-S_B)*F(86400)/D < F(16)
assert solar_phase("winter",0)==(0,0)
assert solar_phase("winter",HALF_YEAR)==(0,0)
assert solar_phase("summer",0)==(0,0)
assert solar_phase("summer",HALF_YEAR)==(0,0)
assert solar_phase("winter",EARLY)==(E_A,S_A)
assert solar_phase("summer",LATE)==(-E_B,-S_B)

# The '退二位' same-register test means /100 instead of ×100, a factor 10,000;
# it does NOT show what the real historical 退二位 register/decimal position was.
_,retreat_at_peak=degree_and_accum(EARLY,EARLY,Q_EARLY,T_EARLY,F(1,100))
assert S_A/retreat_at_peak == 10000
# Same-source sidereal/tropical clock separation: 周天分-岁周=岁差.
# Songshi 77: 岁周 4,393,880; 周天分 4,394,034秒57; 岁差 154秒57.
# In this section 秒57 is 57/100 ancient parts (and D parts per degree).
SIDEREAL_UNITS=F(439403457,100)
TROPICAL_UNITS=F(4393880)
PRECESSION_UNITS=F(15457,100)
assert SIDEREAL_UNITS - TROPICAL_UNITS == PRECESSION_UNITS
assert F(365) < TROPICAL_UNITS/D < SIDEREAL_UNITS/D < F(366)
# Songshi's "周天度" is ~365.2564 ANCIENT degrees for a full turn, not 360°.
# Use scale modern_deg_per_ancient_deg=360/(SIDEREAL_UNITS/D).
CIRCLE_ANCIENT_DEGREES=SIDEREAL_UNITS/D
MODERN_DEG_PER_ANCIENT_DEG=F(360)/CIRCLE_ANCIENT_DEGREES
PRECESSION_ANCIENT_DEG_YEAR=PRECESSION_UNITS/D
PRECESSION_MODERN_ARCSEC_YEAR=PRECESSION_ANCIENT_DEG_YEAR*MODERN_DEG_PER_ANCIENT_DEG*F(3600)
assert F(45) < PRECESSION_MODERN_ARCSEC_YEAR < F(46)
assert abs(float(PRECESSION_MODERN_ARCSEC_YEAR)-45.58970049250204)<1e-10
assert abs(float(E_A*MODERN_DEG_PER_ANCIENT_DEG)-2.365325825263361)<1e-12
assert abs(float(E_B*MODERN_DEG_PER_ANCIENT_DEG)-2.365496822980008)<1e-12
# The original calendar applies 岁差×积年 then 统法除 to STAR-LODGE ancient degrees;
# seasonal solar longitude does not require redundant sidereal-precession shifting.
def conditioned_precession_ancient_deg(years):
    assert years >= 0
    return (PRECESSION_UNITS*years % SIDEREAL_UNITS)/D
def conditioned_precession_modern_deg(years):
    return conditioned_precession_ancient_deg(years)*MODERN_DEG_PER_ANCIENT_DEG
assert conditioned_precession_ancient_deg(0)==0
assert conditioned_precession_ancient_deg(1000)==PRECESSION_UNITS*1000/D

# No 1097/1103 historical dates appear anywhere in this pure-parameter test.
if __name__=="__main__":
    print("HALF_YEAR A+B",float(EARLY),"+",float(LATE),"=",float(HALF_YEAR))
    print("E peak A/B (ANCIENT degrees)",float(E_A),float(E_B),
          "seam abs difference",float(abs(E_A-E_B)))
    print("E peak A/B (MODERN degrees)",float(E_A*MODERN_DEG_PER_ANCIENT_DEG),float(E_B*MODERN_DEG_PER_ANCIENT_DEG))
    print("S peak A/B (ancient parts)",float(S_A),float(S_B),
          "seam difference",float(abs(S_A-S_B)),
          "seconds",float(abs(S_A-S_B)*F(86400)/D))
    print("two Sun time/angle ratios",float(S_A/E_A),float(S_B/E_B),
          "difference",float(S_A/E_A-S_B/E_B))
    print("same-register 进二位(×100) vs 退二位(÷100) amplitude ratio",
          float(S_A/retreat_at_peak))
    print("岁周/周天分/岁差 exact",float(TROPICAL_UNITS),float(SIDEREAL_UNITS),float(PRECESSION_UNITS))
    print("年长回归/恒星 (days)",float(TROPICAL_UNITS/D),float(SIDEREAL_UNITS/D))
    print("周天度(ancient degrees per circle)",float(CIRCLE_ANCIENT_DEGREES))
    print("宋术岁差(ancient degree/year)",float(PRECESSION_ANCIENT_DEG_YEAR))
    print("宋术岁差(MODERN arcsec/year)",float(PRECESSION_MODERN_ARCSEC_YEAR),"1000年MODERN度",float(conditioned_precession_modern_deg(1000)))
    print("PASS: exact rational two-piece structural fingerprint.")
    print("HISTORICAL LEAF/TRUE SUN REGISTER, INTEGER ROUNDING: UNVERIFIED")
