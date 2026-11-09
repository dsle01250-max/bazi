#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推140L：1097正月朔《观天历》入交的条件复算与139L阈差勘误。
This tests the frozen 137-139L candidate parameters, NOT an authenticated Song execution.
Sources:
https://zh.wikisource.org/wiki/宋史/卷077
https://zh.wikisource.org/wiki/宋史/卷078
https://zh.wikisource.org/wiki/宋史/卷018
https://mail.eclipsewise.com/solar/SEprime/1001-1100/SE1097Jan16Aprime.html
"""
from fractions import Fraction as F

D=12030
Y=4393880
SYNODIC=355253
TURN=F(3314820389,10000)
JIAO=F(3273619944,10000)  # 交终分 327361 + 9944/10000
JIAO_MIDDLE=JIAO/2
SOLAR_LIMIT=F(88)+F(10958,D)
SUN_COEFFICIENT=F(100,366)
SUN_MOON_JIAO=F(183,2331)
ADVANCE_LIMIT=F(3*D,4)

def winter_and_mean(y,k):
    T=(5944808+(y-1092)+1)*Y
    M=T-(T%SYNODIC)+k*SYNODIC
    return T,M

def inner_1097():
    T,M=winter_and_mean(1096,2)  # Gregorian year 1097 January, Julian Jan16
    turn=F(M)%TURN
    row=int(turn//D)+1
    assert row==5
    moon=F(3986)+F(560)*(turn%D)/D  # Songshi 77 lunar turn day 5: 朒
    x=F(M-T,D)
    assert x>0 and x<SOLAR_LIMIT
    n=int(x)
    u=x-n
    f=lambda day:SUN_COEFFICIENT*day*(2*SOLAR_LIMIT-day)
    S_cont=f(x)
    S_lin=(1-u)*f(n)+u*f(n+1)
    p=(F(M)%JIAO)
    p_fixed=(p+S_lin+SUN_MOON_JIAO*moon)%JIAO
    small_lin=(F(M%D)+moon+S_lin)%D
    small_cont=(F(M%D)+moon+S_cont)%D
    return locals()

r=inner_1097()
assert abs(float(r["p"]/D)-6.02426859517872)<1e-10
assert abs(float(r["p_fixed"]/D)-6.15807955558377)<1e-10
assert abs(float(JIAO_MIDDLE/D)-13.60606793017456)<1e-10
assert r["p_fixed"]<JIAO_MIDDLE
assert abs(float((JIAO_MIDDLE-r["p_fixed"])/D)-7.44798837459079)<1e-10
assert abs(float(r["small_cont"]-ADVANCE_LIMIT)-14.622199034906636)<1e-9
assert abs(float(r["small_lin"]-ADVANCE_LIMIT)-14.592583907659275)<1e-9

# Explicitly CONDITIONAL magnitude bound for the three additional eclipse
# corrections (气/刻/时三差), not a full reproduction of their ancient rounding.
# Assumes solar phase input 0<=q<=half heavenly revolution, and the
# day-time ratios are in their normal [0,1] or [0,6015/3700.5] ranges.
HALF_HEAVEN=F(439403457,100)/(2*D)  # 周天分 4,394,034.57 / (2*统法)
GAS_MAX=max(F(4010),F(100)*HALF_HEAVEN**2/197-4010)
KE_MAX=F(100)*HALF_HEAVEN**2/(4*209)*F(6015)/F(7401,2)
SHI_MAX=F(6015**2,4*18045)
TOTAL_BOUND=GAS_MAX+KE_MAX+SHI_MAX
assert TOTAL_BOUND<F(2*D)           # conservative bound < two days
assert JIAO_MIDDLE-r["p_fixed"]>TOTAL_BOUND

if __name__=="__main__":
    for key in ("T","M","turn","moon","x","S_cont","S_lin","p","p_fixed","small_lin","small_cont"):
        value=r[key]
        print(key,"exact =",value,"approx =",float(value))
    print("JIAO middle",float(JIAO_MIDDLE/D),"days; entry",float(r["p_fixed"]/D),"days",
          "minimum gap",float((JIAO_MIDDLE-r["p_fixed"])/D),"days")
    print("conditional 三差 upper bound",float(TOTAL_BOUND),
          "ancient units =",float(TOTAL_BOUND/D),"days")
    print("139L ERRATUM: continuous margin",float(r["small_cont"]-ADVANCE_LIMIT),
          "daily linear margin",float(r["small_lin"]-ADVANCE_LIMIT))
    print("PASS: 1097 original-calculus eclipse-gate failed in the frozen candidate.")
    print("HISTORICAL EXCEPTION: UNPROVEN; SOURCE REGISTERS & integer rounding UNRESOLVED.")
