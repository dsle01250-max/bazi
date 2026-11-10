#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J14 pre-registered contradiction from Japanese natal horoscopes.
No external packages or ephemeris; historical transcription is not modified.
Run: python 实验/历推J14_日本双宿曜干支积日同余反证_chatgpt.py
"""
GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = tuple(GAN[i % 10] + ZHI[i % 12] for i in range(60))

def jdn_julian(y, m, d):
    a = (14 - m) // 12
    y1 = y + 4800 - a
    m1 = m + 12 * a - 3
    return d + (153 * m1 + 2)//5 + 365*y1 + y1//4 - 32083

def from_julian_jdn(jdn):
    c = jdn + 32082
    y = (4*c + 3)//1461
    d = c - (1461*y)//4
    m = (5*d + 2)//153
    day = d - (153*m + 2)//5 + 1
    month = m + 3 - 12*(m//10)
    year = y - 4800 + m//10
    return year, month, day

def test():
    # 2015 academic transcription, not a verified handwritten witness.
    first_day, second_day = "戊申", "丙午"
    first_count, second_count = 165428, 222245
    needed_diff_mod60 = (CYCLE.index(second_day) - CYCLE.index(first_day))%60
    counted_diff = second_count-first_count
    assert needed_diff_mod60 == 58
    assert counted_diff == 56817 and counted_diff%60 == 57
    assert (needed_diff_mod60-counted_diff)%60 == 1

    d1 = jdn_julian(1113, 1, 14)
    d1_later = jdn_julian(1113, 1, 15)
    d2 = jdn_julian(1268, 8, 6)
    assert (d1,d1_later,d2) == (2127595,2127596,2184413)
    assert d2-d1==56818 and d2-d1_later==56817
    # An independent sexagenary anchor from 930-10-03, whose day is 己巳.
    anchor = (CYCLE.index("己巳")-jdn_julian(930,10,3))%60
    assert CYCLE[(d1+anchor)%60] == "戊申"
    assert CYCLE[(d1_later+anchor)%60] == "己酉"
    assert CYCLE[(d2+anchor)%60] == "丙午"

    e1,e2=d1-first_count,d2-second_count
    assert from_julian_jdn(e1)==(660,2,14)
    assert from_julian_jdn(e2)==(660,2,15)
    # Conditional minimal repairs, not proposed transcription edits.
    assert d1-(first_count-1) == e2
    assert d2-(second_count+1) == e1
    assert ((second_count+1)-(first_count+1)) == counted_diff
    # Ratio cannot become consistent with one shared inclusive/exclusive rule.
    print("PASS: 2015 date/day-name channel requires 56818d; counts give 56817d; 1-day conflict remains.")
    print("Original counts imply:",from_julian_jdn(e1),from_julian_jdn(e2))

if __name__=="__main__":
    test()
