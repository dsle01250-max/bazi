#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推93L：金史21/22、元史56/57更点的纯Fraction条件复算。
作者 ChatGPT-Web，2026-11-08。
只验证原文编码的运算，不模拟1220年撒马尔罕实际金历观测与月食定望。
"""
from fractions import Fraction as Q
from math import acos, cos, degrees, radians, sin

DAY = Q(5230)
DAWN_DUSK_OFFSET = Q(13075, 100)  # 昏明分 130分75秒，秒母100
KE_DIVISOR_IN_SIXFOLD = Q(3138, 10)  # 刻法 313分80秒
CHEN_DIVISOR_IN_SIXFOLD = Q(2615)
HALF_CHEN_IN_SIXFOLD = Q(2615, 2)
SUMMER_RISE_YUAN56 = Q(104707, 100)  # 夏至 1047分07秒，同系列表，非1220本地真测

def solar_registers(rise):
    """Ancient times in fractions of DAY from 子正; no longitude / time equation applied."""
    day_set = DAY - rise
    dawn = rise - DAWN_DUSK_OFFSET
    dusk = DAY - dawn
    geng = 2 * dawn / 5
    dian = geng / 5
    old_first_end = day_set + 2 * rise / 5  # 92L: divided geometric sunset->sunrise
    jin_first_end = dusk + geng
    return locals()

def seconds_from_midnight(ancient_register):
    return ancient_register * Q(86400) / DAY

def fmt_clock(sec):
    f = float(sec)
    hour = int(f // 3600)
    minute = int((f % 3600) // 60)
    return f"{hour:02d}:{minute:02d}:{f%60:05.2f}"

def geo_first_watch_end(latitude_deg, solar_decl_deg, h0_deg, jin_twilight=False):
    """Sunset equals apparent-solar-time geometric intersection (unadjusted Eq of Time).
    Jin twilight=36m only as a TRANSPORTED-CONDITIONAL model; ancient location law not computed.
    """
    phi, delta, h0 = map(radians, (latitude_deg, solar_decl_deg, h0_deg))
    h_angle = degrees(acos((sin(h0) - sin(phi)*sin(delta))/(cos(phi)*cos(delta))))
    daylight_h = 2*h_angle/15
    sunrise_h = (24-daylight_h)/2
    first_end_h = 24 - 3*sunrise_h/5
    if jin_twilight:
        first_end_h += float(DAWN_DUSK_OFFSET / DAY * 24 * Q(3,5))
    return sunrise_h, first_end_h

def test_and_report():
    # 6*D ancient subunits; one of 100 ke is 6*D/100 = 313.8.
    assert KE_DIVISOR_IN_SIXFOLD == 6*DAY/100
    # 辰刻八，一百四分六十秒 = 8 ke +104.60 = 2615.
    assert CHEN_DIVISOR_IN_SIXFOLD == 8*KE_DIVISOR_IN_SIXFOLD + Q(10460,100)
    # 昏明刻二刻一百五十六分九十秒 = 6*昏明分.
    assert 6*DAWN_DUSK_OFFSET == 2*KE_DIVISOR_IN_SIXFOLD + Q(15690,100)
    assert DAWN_DUSK_OFFSET/DAY * 24 * 60 == 36
    assert HALF_CHEN_IN_SIXFOLD/6/DAY*24 == 1
    # One 四库电子转录出现2115: 与12辰的机械关系不符，不直接认定古刻错。
    assert CHEN_DIVISOR_IN_SIXFOLD != Q(2115)
    assert 6*DAY / Q(2115) != 12
    print("一日：5230古分；昏明分：130.75古分；每端修正36分钟")
    print("辰法=2615=8×313.8+104.6；昏明刻=2×313.8+156.9=6×130.75")
    print("半辰法1307.5放入[小余×6]分子时对应1现代小时；不是6小时")
    r = solar_registers(SUMMER_RISE_YUAN56)
    assert r["day_set"] + SUMMER_RISE_YUAN56 == DAY
    assert r["dusk"] == DAY-r["dawn"]
    assert r["dusk"]+5*r["geng"] == DAY+r["dawn"]
    assert r["dian"]*5 == r["geng"]
    assert r["jin_first_end"] - r["old_first_end"] == Q(3,5)*DAWN_DUSK_OFFSET
    assert seconds_from_midnight(r["jin_first_end"]-r["old_first_end"]) == 1296
    print("同系列元史56夏至 R=1047.07，仅算日法内条件模型：")
    for key in ("day_set", "dusk", "old_first_end", "jin_first_end"):
        print(" ",key,fmt_clock(seconds_from_midnight(r[key])))
    print(" 日出",fmt_clock(seconds_from_midnight(SUMMER_RISE_YUAN56)),
          "明界",fmt_clock(seconds_from_midnight(r["dawn"])))
    print(" 初更结束相对92L的日落直接五等分 +21:36；独立于所选R")
    latitude = 39.654167
    decl = 23+30/60+24.2/3600
    for h0 in (0, -0.833):
        sunrise, end_solar = geo_first_watch_end(latitude,decl,h0,False)
        _, end_cond_jin = geo_first_watch_end(latitude,decl,h0,True)
        assert abs((end_cond_jin-end_solar)*60 - 21.6) < 1e-8
        print(f"撒马尔罕模型 h0={h0:+.3f}，初更末日落五等分 "
              f"{fmt_clock(end_solar*3600)}；条件移植36分钟昏明 "
              f"{fmt_clock(end_cond_jin*3600)}（真太阳时，无均时差）")
        if h0 == -0.833:
            assert abs(end_cond_jin*3600 - (21*3600+39*60+22)) < 1
    print("警告：金史另有'求四方所在漏刻'，需当地实测；不能把古夏至R当1220撒马尔罕实际R")
    print("警告：郭2021的食甚约21:40≠这里条件更末21:39；两种不同事件，不得以近似相等当因果")
    print("PASS: exact rational ancient modular identities and conditional regression tests")

if __name__ == "__main__":
    test_and_report()
