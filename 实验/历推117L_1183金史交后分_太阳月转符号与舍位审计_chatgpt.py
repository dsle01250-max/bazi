#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推117L：1183-06金大明历月食食既边界的原文合同/有理数审计。
纯标准库，不从NASA或历史实测反调历元、交终或分界。
作者：ChatGPT-Web；2026-11-08。
"""
from fractions import Fraction as F
from itertools import product

D=F(5230); Y=F(1910224); L=F(154445); BASE=88639656
NODE=F(1423199368,10000); TURN=F(1441106066,10000)
LIMIT=F(1700)

def verify():
    t=(BASE+3)*Y
    m0=t-t%L
    z=m0+6*L+L/2
    assert (z-t)//(Y/24)==11       # 芒种
    age=(z-t)%(Y/24)
    n=int(age//D); rem=age%D
    assert n==6
    sun=F(276)-sum((F("16.7852")+i*F("0.19") for i in range(n)),F(0))
    sun-=(F("16.7852")+n*F("0.19"))*rem/D
    assert int((z%TURN)//D)+1==22
    mx=z%TURN%D
    moon=F(2140)-F(86)*mx/D      # 月转22日：朒2140、损86
    mean=z%NODE
    # Two arithmetic paths of 经望 mod 交终; one is sequential 交朔进位.
    assert mean==((m0%NODE)+6*(L%NODE)+L/2)%NODE
    assert L%NODE==F("12125.0632")
    correction=10*moon/127      # 进一位如127而一，不是 moon/127
    d=mean+sun+correction       # 太阳朒加、月转朒加
    assert 0<d<D<NODE/2        # 交后，一古历日内，无交中折返
    assert abs(d-F("1859.578010852691"))<F(1,10**8)
    assert d>LIMIT
    # 另一个“求定朔望加时入交”使用全月转修正；不可与食分的
    # “求朔望加时入交常日及定日”10/127算子混用。
    generic=mean+sun+moon
    assert generic>d
    assert mean<LIMIT and mean+sun<LIMIT
    assert mean+correction>LIMIT
    print("mean",float(mean),"sun+",float(sun),"moon+",float(moon))
    print("moon *10/127",float(correction),"corrected d",float(d))
    print("margin above eclipse-totality limit",float(d-LIMIT))
    print("mean only",float(mean),"sun only",float(mean+sun),
          "moon only",float(mean+correction))
    print("generic full-moon correction (wrong for eclipse step)",float(generic))
    # Counterfactuals only: stages quantized to whole 古分 in 27 combinations.
    def floor(q): return F(q.numerator//q.denominator)
    def near(q): return F((2*q.numerator+q.denominator)//(2*q.denominator))
    ops=[lambda v:v, floor, near]
    all_out=[a(mean)+b(sun)+c(correction)
             for a,b,c in product(ops,repeat=3)]
    assert len(all_out)==27 and min(all_out)>LIMIT
    print("27 integer-quantization stress results min/max",
          float(min(all_out)),float(max(all_out)))
    # Hypothetical transcription ±1, not claims about surviving ancient copies.
    alt=[mean+sun+F(10,127)*(F(acc)-F(rate)*mx/D)
         for acc,rate in product((2139,2140,2141),(85,86,87))]
    assert len(alt)==9 and min(alt)>LIMIT
    print("9 Moon-table +/-1 stress results min/max",
          float(min(alt)),float(max(alt)))
    # Frozen held-out controls. These are not recalibrated from eclipse magnitude.
    for year,n,signed_sun,signed_moon,expected in [
        (1182,6,-F("50.650322065"),F("993.579673423"),True),
        (1182,12,-F("54.3853949649"),-F("1707.5397880688"),True),
        (1183,6,sun,moon,False),
    ]:
        t=(BASE+year-1180)*Y
        m0=t-t%L
        z=m0+n*L+L/2
        phase=(z%NODE+signed_sun+F(10,127)*signed_moon)%NODE
        cross=min(phase,abs(phase-NODE/2),NODE-phase)
        assert (cross<=LIMIT)==expected,(year,n,float(cross))
        print("regression",year,n,"cross",float(cross),"total?",expected)
    print("PASS: source-sign/units/rounding/transcription sensitivity and 3 controls")

if __name__=="__main__":
    verify()
