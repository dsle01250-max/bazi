#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J16: conditional reference-longitude/day-boundary models, NOT historical attribution.
Run with Python standard library: python 实验/历推J16_参考经线与双换日假说负控_chatgpt.py
"""
from fractions import Fraction

def jdn_julian(y, m, d):
    a = (14-m)//12
    yy = y+4800-a
    mm = m+12*a-3
    return d + (153*mm+2)//5 + 365*yy + yy//4 - 32083

JAPAN_LON = Fraction(135, 1)  # conditional, not verified 1113 birthplace
REFS = {
    "Japan": JAPAN_LON,
    "Changan": Fraction(10894,100),
    "Ujjain": Fraction(758,10),
    "Alexandria": Fraction(299187,10000),
}

def shift_for_local_hour(h, reference_lon):
    ref_hour = h + (reference_lon-JAPAN_LON)/15
    if ref_hour < 0:
        return -1
    if ref_hour >= 24:
        return 1
    return 0

def test():
    a,b,c=jdn_julian(1113,1,14),jdn_julian(1113,1,15),jdn_julian(1268,8,6)
    assert (a,b,c)==(2127595,2127596,2184413)
    assert c-a==56818 and 222245-165428==56817
    assert (c-a)%60==58 and (222245-165428)%60==57
    assert b-jdn_julian(660,2,15)==165428
    assert c-jdn_julian(660,2,15)==222245

    hour = Fraction(2)
    assert {name:shift_for_local_hour(hour,lon) for name,lon in REFS.items()} == {
        "Japan":0, "Changan":0, "Ujjain":-1, "Alexandria":-1}
    changan_threshold=(JAPAN_LON-REFS["Changan"])/15
    assert changan_threshold == Fraction(1303,750)
    assert 1 < changan_threshold < 2
    assert [shift_for_local_hour(Fraction(h,2),REFS["Changan"])
            for h in (2,3,4,5,6)] == [-1,-1,0,0,0]
    for name in ("Ujjain","Alexandria"):
        assert [shift_for_local_hour(Fraction(h),REFS[name]) for h in (1,2,3)] == [-1,-1,-1]
    assert all(shift_for_local_hour(Fraction(22),lon)==0 for lon in REFS.values())
    assert 135-15*2==105 and 135-15*1==120 and 135-15*3==90
    print("E1 PASS: Chang'an conditional threshold ~01:44:14; Ujjain full 丑 old day; 1268 亥 same day.")
    print("INTERPRETATION: H2 dawn-vs-midnight and H_geo dual-reference-midnight are not identifiable from these two records.")

if __name__ == "__main__":
    test()
