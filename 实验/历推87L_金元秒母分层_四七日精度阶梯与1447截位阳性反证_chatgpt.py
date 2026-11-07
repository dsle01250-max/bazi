#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推87L：古“秒”不统一 / 同模块有余秒微继承 / 两段朓朒精度阶梯。

不将现代 decimal-floor/nearest 反事实称为元代真实商舍法；
1447《交食推步法·假令下》的明确“度外六位以下弃之”作为不同
时代及不同模块的阳性截位对照，不反向归属庚午元历。
日期与模型沿用旧61L/86L冻结1297中望，不重拟合任何常数。
仅标准库，作者 ChatGPT-Web 2026-11-08。
"""
from fractions import Fraction as F

DAY=5230
TURN=F("144110.60206")
NODE=F("142319.93062")
SOLAR_S=F("-895.5708116220522")  # frozen61L value to displayed precision
M=F(77460911958705,2)          # frozen61L exact 1297-10-02 conditional mean integral
SUN_MOON_SCALE=F(10,127)

# C is signed: 朓 positive, 朒 negative (distinct from time correction A=-C).
BOUNDARIES={
    14: (F(403),F(4065),F(1165),F(-403),F(-117)),
    21: (F(-2124),F(3483),F(1747),F(-27),F(11))
}

def quotient_floor(x):
    return x.numerator//x.denominator

def quotient_nearest(x):
    return quotient_floor(x+F(1,2))

def quantize_nonnegative(x,units,policy):
    assert x>=0 and units>=1
    fn=quotient_floor if policy=="floor" else quotient_nearest
    return F(fn(x*units),units)

def special(day,x,units=None,policy="floor"):
    """Stage-local positive quotient quantization; exact if units is None."""
    assert day in BOUNDARIES
    start,a,b,p,q=BOUNDARIES[day]
    x=F(x)
    assert 0<=x<=a+b
    if x<=a:
        numerator=F(abs(p))*x/a
        piece=(numerator if units is None else
               quantize_nonnegative(numerator,units,policy))
        return start+piece*(1 if p>=0 else -1)
    numerator=F(abs(q))*(x-a)/b
    piece=(numerator if units is None else
           quantize_nonnegative(numerator,units,policy))
    return start+p+piece*(1 if q>=0 else -1)

def frozen_1297():
    assert M%TURN == F("26200.84138")
    x=F("50.84138")
    C0=F(1968)
    q=F(141)*x/DAY
    exact=C0+q
    assert abs(float(exact)-1969.3706758279159)<1e-12
    return exact,q

def time_in_seconds(parts):
    return parts*F(86400,DAY)

def calc_day_moon(precision=None,policy="floor"):
    exact,q=frozen_1297()
    c=exact if precision is None else F(1968)+quantize_nonnegative(q,precision,policy)
    A=-c
    t=(M+SOLAR_S+A)%TURN
    day=quotient_floor(t/DAY)+1
    x=t%DAY
    assert day==5
    D_original=F("4263.780018773857") # 61L frozen displayed value; NOT reevaluated
    # local D response to A correction is signed under frozen nearest-node branch.
    D_result=D_original+(c-exact)*SUN_MOON_SCALE
    m_result=(F(5100)-D_result)/340
    dt=time_in_seconds(exact-c)
    return c,day,x,dt,D_result,m_result

def test_units():
    # Different 'seconds' have distinct radix and underlying dimensions.
    assert F(1,90)!=F(1,10000)
    assert time_in_seconds(1)==F(86400,DAY)
    assert time_in_seconds(F(1,90))==F(86400,DAY*90)
    assert time_in_seconds(F(1,10000))==F(86400,DAY*10000)
    assert time_in_seconds(F(1,1000000))==F(86400,DAY*1000000)
    print("BASE RATE 1 Yuan-time-part =",float(time_in_seconds(1)),"SI seconds")
    print("QI-SHUO ancient 1/(90 parts) =",float(time_in_seconds(F(1,90))),"SI seconds")
    print("YUE-LI ancient 1/(10000 parts) =",float(time_in_seconds(F(1,10000))),"SI seconds")
    print("YUE-LI ancient micro 1/(1000000 parts) =",float(time_in_seconds(F(1,1000000))),"SI seconds")
    print("NOTE: angular 分秒母100 is degree subunit, NOT a calendar-day ancient part.")

def test_special():
    for day,xx in ((14,(4064,4065,4066,4070)),
                   (21,(3482,3483,3484,3563))):
        for x in xx:
            exact=special(day,x)
            floor1=special(day,x,1,"floor")
            near1=special(day,x,1,"nearest")
            sec4=special(day,x,10000,"floor")
            micro6=special(day,x,1000000,"floor")
            err4=abs(exact-sec4)
            err6=abs(exact-micro6)
            assert err4<F(1,10000) and err6<F(1,1000000)
            print("BOUNDARY",day,x, "exact",float(exact), "floor1",float(floor1),
                  "nearest1",float(near1),"floor秒",float(sec4),"floor微",float(micro6))
    assert special(14,4064)==F(403,4065)
    assert special(14,4064,1,"floor")==1
    assert special(14,4064,1,"nearest")==0
    assert special(21,3482,1,"floor")==-2150
    assert special(21,3482,1,"nearest")==-2151
    assert special(14,4065)==0
    assert special(21,3483)==-2151

def test_1297():
    c0,day0,x0,dt0,d0,m0=calc_day_moon()
    assert day0==5
    assert abs(float(x0)-2415.899892550032)<1e-9
    assert abs(float(d0)-4263.780018773857)<1e-9
    tests=(
        (1,"floor",6.123593027137891),
        (10000,"floor",0.0012526829696302769),
        (10000,"nearest",-0.00039932467855327954),
        (1000000,"floor",0.000013677233492609558),
        (1000000,"nearest",-0.0000028428429892260054),
    )
    for unit,policy,expect_s in tests:
        c,d,x,dt,D,m=calc_day_moon(unit,policy)
        assert d==5
        assert abs(float(dt)-expect_s)<1e-10,(unit,policy,dt,expect_s)
        print("1297",unit,policy,"C",float(c),"time_delta(s)",float(dt),
              "corrected_day",d,"corrected_x",float(x),"D",float(D),"M",float(m))
    assert abs(float(time_in_seconds(F(1,10000))))<0.002
    assert abs(float(time_in_seconds(F(1,1000000))))<0.00002

def test_korean_positive_control():
    """1447 Korean *different* tradition gives explicit degree truncation example.
    《交食推步法/假令下》: 20.5320 + 23670.9991, wan yue -> degree,
    '度外六位已下弃之' -> 2.369153, unlike retaining 2.36915311.
    """
    raw=(F("20.5320")+F("23670.9991"))/10000
    assert raw == F("2.36915311")
    text_output=F(quotient_floor(raw*1000000),1000000)
    assert text_output==F("2.369153")
    # Another actual operation in the same independent worked example.
    assert F("15.9277255")+20*F("14.7652965")==F("311.2336555")
    assert F("311.2336555")%60==F("11.2336555")
    print("1447 DIFFERENT ALGORITHM / explicit truncated angular six places",
          float(raw), "->", float(text_output))
    print("1447 worked calendrical fraction 15.9277255+20*14.7652965=311.2336555 mod60=11.2336555")
    print("CAUTION: does NOT establish 1220 Yuan moon-defect quotient precision.")

if __name__=="__main__":
    test_units()
    test_special()
    test_1297()
    test_korean_positive_control()
    print("PASS E1 conditional arithmetic; OPEN historical stage-specific truncation and original ancient leaves.")
