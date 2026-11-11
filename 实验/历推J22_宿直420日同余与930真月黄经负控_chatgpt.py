#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J22: keep cyclic day-lodge names separate from astronomical Moon positions.
Standard library canaries; optional Swiss Ephemeris/Moshier astronomical controls.
Historical date is Julian 930-10-03; 930+420d = Julian 931-11-27.
The Moon's longitude is NOT an input to the 28/60/7 index model.
"""
from fractions import Fraction
from math import lcm
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SOURCE_LODGE = "房日兔"    # P4071 day-name (not measured Moon)
SOURCE_MOON_LODGE = "翼"  # P4071 narrative lunar lodging, suspect as ephemeris
WING_LONGITUDE = (157.21, 174.10)  # Isahaya/Lin 2017 p166, Table 1
MANUSCRIPT_JDN = 2061016

def julian_jdn(y,m,d):
    a = (14-m)//12
    yy, mm = y+4800-a, m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def ganzhi_day(jdn):
    i = (jdn+49)%60  # 甲子 index 0
    return STEMS[i%10]+BRANCHES[i%12]

def lodging_day_index(jdn):
    """P4071 is the observed index22 at 930-10-03, not a derived ancient epoch."""
    return ((jdn - MANUSCRIPT_JDN + 21)%28)+1

def label(jdn):
    k=lodging_day_index(jdn)
    # Only entries checked against Isahaya/Lin 2017 Table 2.
    return {22:"房日兔",23:"心月狐",24:"尾火虎"}.get(k, "unlisted index "+str(k))

def verify():
    j= julian_jdn(930,10,3)
    assert j == MANUSCRIPT_JDN
    assert (j+49)%60==5 and ganzhi_day(j)=="己巳"
    assert j%7==6                 # Monday=0, so Sunday
    assert lcm(28,60)==420
    assert lodging_day_index(j)==22 and label(j)==SOURCE_LODGE
    assert lodging_day_index(j+1)==23 and label(j+1)=="心月狐"
    assert lodging_day_index(j+2)==24 and label(j+2)=="尾火虎"
    assert lodging_day_index(j+28)==22 and ganzhi_day(j+28)!="己巳"
    assert lodging_day_index(j+60)!=22 and ganzhi_day(j+60)=="己巳"
    assert lodging_day_index(j+420)==22 and ganzhi_day(j+420)=="己巳"
    assert (j+420)%7==6
    assert julian_jdn(931,11,27)-j==420
    # Different historical calendar algorithms: avoid overwriting text's labels.
    dawn=Fraction(52,200)
    assert dawn==Fraction(13,50) and 1-dawn==Fraction(37,50)
    assert SOURCE_MOON_LODGE=="翼" and WING_LONGITUDE[1]<175
    print("PASS | JDN=2061016; day 己巳, Sunday, 房日兔 (28-day table index22)")
    print("PASS | +28 repeats day-lodge only; +60 repeats ganzhi only; +420 all repeat")
    try:
        import swisseph as swe
    except ImportError:
        print("SKIP | Swiss Ephemeris not installed; manuscript/cycle canaries passed")
        return
    def moon_lon(y,m,d,utc_hour):
        jd=swe.julday(y,m,d,utc_hour,swe.JUL_CAL)
        return swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
    moon930=moon_lon(930,10,3,9)
    moon931=moon_lon(931,11,27,9)
    moon_before=moon_lon(930,10,2,8)
    shift=(moon931-moon930)%360
    assert 293<moon930<297
    assert moon930-WING_LONGITUDE[1]>119
    assert moon_before-WING_LONGITUDE[1]>100
    assert 120<shift<135
    print("PASS | 930 lunar longitude %.6f degrees, not P4071 wing 157-174" % moon930)
    print("PASS | 420-day return in DAY labels but true Moon shifts %.6f degrees" % shift)
    print("UNRESOLVED | Dayan full 930 Moon ephemeris; day/epoch of 實仇15873")
if __name__ == "__main__":
    verify()
