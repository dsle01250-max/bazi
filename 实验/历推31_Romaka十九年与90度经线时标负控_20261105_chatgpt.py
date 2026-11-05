#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推31：Romaka十九年内生率、90E参考经线与JD条件时标负控。只用标准库。"""
from fractions import Fraction
from math import floor
S=Fraction(150,54787)
M=Fraction(38100,1040953)
A=Fraction(110,3031)
N=-Fraction(24,163111)
E=Fraction(190558875,100)
C=Fraction(108958,1000)
def conj(k):
    t=(k-Fraction(1984,1040953)+Fraction(65,54787))/(M-S)
    return E+t
def target_clock(jd,ref):
    loc=jd-Fraction(str(ref))/360+C/360
    return float(((loc+Fraction(1,2))%1)*1440),floor(loc+Fraction(1,2))
def main():
    assert 1040953==19*54787
    assert (M-S)/S==Fraction(235,19)
    assert abs(float(1/(M-S))-29.530581560283693)<1e-12
    jd=conj(1880)
    assert abs(float(jd)-1961106.2645815604)<1e-8
    raw,d0=target_clock(jd,0)
    ninety,d90=target_clock(jd,90)
    ninety9,d909=target_clock(jd,90.9)
    assert d0==d90+1==d909+1
    assert 96<raw<98 and 1175<ninety<1178 and 1172<ninety9<1175
    dt=(C-Fraction(90))/360
    assert abs(float(dt*1440)-75.832)<1e-9
    rates={"sun":S*360,"moon":M*360,"apogee":(M-A)*360,"node":N*360}
    want={"sun":0.05190464891306332,"moon":0.6938832012588464,
          "apogee":0.005866045204738905,"node":-0.0027894623906419553}
    for x in want:
        assert abs(float(rates[x]*dt)-want[x])<1e-9
    print("PASS 内生的19年235月，不增历史独立证据")
    print("PASS 第1880次平合朔形式JD1961106.26458")
    print("PASS JD直接UT与90E地方时解释导致长安跨日结果反转")
    print("PASS 90E至长安75.832分钟与四角度条件位移")
    print("HOLD 原始JD时标、九执三历元常数及真正历史盲测")
if __name__=="__main__":
    main()
