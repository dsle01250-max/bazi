#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推72：1941梵文校本 vs 唐《九执历》94/95角分及KK双层月亮校正、速度分数。
证据等级：E1数值与文本结构；E2解释为竞争模型；E3天文独立盲测尚缺。
现代月亮平均月长只做敏感性负控，不作为历史原参数。
"""
from fractions import Fraction
from math import sin, pi, floor

ANGLES=(0,15,30,45,60,75,90)
CHINA_SOLAR=(0,35,67,94,116,129,134)
INDIA_SOLAR=(0,35,67,95,116,129,134)
CHINA_MOON=(0,77,148,209,256,286,296)
INDIA_MOON=(0,77,148,209,256,286,296)
CHINA_SOLAR_DELTA=(35,32,27,22,13,5)
INDIA_SOLAR_DELTA=(35,32,28,21,13,5)
LUNAR_DELTA=(77,71,61,47,30,10)
SUN_MAX=Fraction(134)
MOON_MAX=Fraction(296)

def accumulate(a):
    v=[0]
    for n in a:
        v.append(v[-1]+n)
    return tuple(v)
def nearest(x):
    return floor(x+0.5)
def test():
    assert accumulate(CHINA_SOLAR_DELTA)==CHINA_SOLAR
    assert accumulate(INDIA_SOLAR_DELTA)==INDIA_SOLAR
    assert accumulate(LUNAR_DELTA)==CHINA_MOON==INDIA_MOON
    assert sum(a==b for a,b in zip(CHINA_SOLAR,INDIA_SOLAR))==6
    assert CHINA_SOLAR[3]==94 and INDIA_SOLAR[3]==95
    assert tuple(c-i for c,i in zip(CHINA_SOLAR_DELTA,INDIA_SOLAR_DELTA)) == (0,0,-1,1,0,0)

    sine_sun=tuple(nearest(float(SUN_MAX)*sin(a*pi/180)) for a in ANGLES)
    sine_moon=tuple(nearest(float(MOON_MAX)*sin(a*pi/180)) for a in ANGLES)
    assert sine_sun==INDIA_SOLAR
    assert sine_moon==CHINA_MOON
    # No single global floor rule reproduces China solar table:
    assert floor(float(SUN_MAX)*sin(pi*15/180))==34 != CHINA_SOLAR[1]
    # No single global nearest-integer rule reproduces China solar table:
    assert nearest(float(SUN_MAX)*sin(pi*45/180))==95 != CHINA_SOLAR[3]
    assert abs(CHINA_SOLAR[3]-float(SUN_MAX)*sin(pi/4))<1

    # KK I.1.18: conditional addition/subtraction of 1/27 of solar manda to moon.
    # The *maximal local extra term*, not a complete difference in true lunar position.
    one_27=SUN_MAX/27
    assert one_27==Fraction(134,27)
    assert float(one_27)<5

    # KK I.1.19-20: slope correction B*(delta kappa in arcminutes)/900.
    width_arcminutes=15*60
    sun_anomaly_rate_approx=Fraction(60)
    moon_anomaly_rate_approx=Fraction(7,8)*width_arcminutes
    assert sun_anomaly_rate_approx/width_arcminutes==Fraction(1,15)
    assert moon_anomaly_rate_approx/width_arcminutes==Fraction(7,8)
    assert moon_anomaly_rate_approx==Fraction(1575,2)  # 787.5 arcminutes/day
    assert moon_anomaly_rate_approx/60==Fraction(105,8)  # 13.125 degrees/day

    # Purely illustrative modern control — this uses the mean *sidereal* lunar
    # period 27.321661 days with previously reconstructed Jiuzhi apogee rate
    # 401/3600 deg/day; NOT proof of ancient parameter origin.
    modern_lunar=360/27.321661
    candidate_apogee=401/3600
    control_anomaly=modern_lunar-candidate_apogee
    rel=abs(float(moon_anomaly_rate_approx/60)-control_anomaly)/control_anomaly
    assert .003 < rel < .006

    print("Tang solar",CHINA_SOLAR, "KK Sanskrit solar",INDIA_SOLAR)
    print("Moon exact all six nodes:",CHINA_MOON)
    print("sine solar nearest rounding:",sine_sun)
    print("no uniform round-down or round-nearest explains Tang solar 15 and 45 together")
    print("KK maximum 1/27 solar extra lunar term = ",float(one_27),
          "arcmin = ",float(one_27*60),"arcsec")
    print("daily anomaly simplifications Sun/Moon:",
          float(sun_anomaly_rate_approx/60),
          float(moon_anomaly_rate_approx/60), "deg/day")
    print("modern sensitivity lunar anomaly rate deg/day:",control_anomaly)
    print("relative error of 7/8 implied anomaly velocity:",rel)
    print("PASS E1. Do not claim historical manuscript 3-way image checked or lunar E3.")

if __name__=="__main__": test()
