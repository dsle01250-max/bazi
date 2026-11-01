#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理26：固定上元积算的太阳冬至日干支、月球平均经朔双负对照。
Reproduction: Python 3 + pyswisseph 2.10.x; no external ephemeris files.
Julian civil year (proleptic Julian), longitude=108.94E as Chang'an example.
Local mean solar time, NOT modern Beijing civil time; historical DeltaT uncertain.
Historic sources: 旧唐书34, 新唐书28上, 元史52, Wang/Yuan (2025).
"""
import math
from fractions import Fraction
import swisseph as swe

S, D, L = 1110343, 3040, 89773
OLD, NEW, QING = 96661740, 96961740, 97961740
LONGITUDE = 108.94
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
HISTORICAL = {722:"癸酉", 723:"戊寅", 724:"癸未"}


def sexagenary(index):
    return STEMS[index%10] + BRANCHES[index%12]


def accumulated(year, source_n):
    # The Kaiyuan 12 original epoch term is the winter of 723;
    # next winter, AD724, increments the accumulated year by one.
    n = source_n + year - 723
    total = n*S
    days, small = divmod(total, D)
    return dict(n=n, day=days, cycle=days%60,
                hour=small*24/D, moon_phase=Fraction(total%L,D))


def solstice(year):
    base=swe.julday(year,12,15,0,swe.JUL_CAL)
    jd=swe.solcross_ut(270.0,base,swe.FLG_MOSEPH)
    local=jd+LONGITUDE/360
    jdn=math.floor(local+0.5)
    return jd,(jdn+49)%60,swe.revjul(local,swe.JUL_CAL)[3]


def elongation(jd):
    moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
    sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
    return (moon-sun+180)%360-180


def last_true_new_moon(jd):
    matches=[]
    for i in range(46):
        a=jd-46+i
        b=a+1
        fa,fb=elongation(a),elongation(b)
        if -30<fa<0<fb<30:
            for _ in range(45):
                mid=(a+b)/2
                if elongation(mid)>0:
                    b=mid
                else:
                    a=mid
            matches.append((a+b)/2)
    if not matches:
        raise AssertionError("no lunar conjunction")
    return matches[-1]


def main():
    print("Swiss Ephemeris",swe.version,"MOSEPH; Julian years; local mean solar time")
    for year in range(722,727):
        jd,actual_cycle,actual_hour=solstice(year)
        new=accumulated(year,NEW)
        old=accumulated(year,OLD)
        assert new["cycle"]==actual_cycle
        if year in HISTORICAL:
            assert sexagenary(new["cycle"])==HISTORICAL[year]
        assert abs(new["hour"]-actual_hour)<0.6
        print("WINTER",year,
              "historical model",sexagenary(new["cycle"]),round(new["hour"],4),
              "solar ephemeris",sexagenary(actual_cycle),round(actual_hour,4),
              "minutes",round((actual_hour-new["hour"])*60,3),
              "old-cycle",sexagenary(old["cycle"]))
        if year<=725:
            true_new_moon=last_true_new_moon(jd)
            lunar_age=jd-true_new_moon
            delta_new=24*(float(new["moon_phase"])-lunar_age)
            delta_old=24*(float(old["moon_phase"])-lunar_age)
            print("  TRUE_MOON_AGE",round(lunar_age,5),
                  "NEW_MEAN_AGE_ERROR_H",round(delta_new,3),
                  "OLD_MEAN_AGE_ERROR_H",round(delta_old,3))
            assert abs(delta_new)<10 and abs(delta_old)>20

    # Independent published 435 accumulated-year value (Wang and Yuan, 2025).
    check435=accumulated(435,NEW)
    assert check435["n"]==96961452 and sexagenary(check435["cycle"])=="戊辰"
    # Late-Qing compilation preserves a distinct, worse-fitting textual variant.
    assert sexagenary(accumulated(723,QING)["cycle"])=="丙寅"
    assert sexagenary(accumulated(723,OLD)["cycle"])=="丙子"
    assert sexagenary(accumulated(724,OLD)["cycle"])=="辛巳"
    # Xu fractional du has ALREADY entered a circle defined as K / D.
    xufrac=Fraction(3119,12160)
    circumference=Fraction(4441519,4*D)
    assert circumference==365+xufrac
    print("PASS: 722..726 solar cycle, 722..725 distinct lunar mean-phase")
    print("CAVEAT: lunar mean conjunction is not a true observed conjunction;")
    print("CAVEAT: don't subtract Xu fraction twice after full-circle modulo.")


if __name__ == "__main__":
    main()
