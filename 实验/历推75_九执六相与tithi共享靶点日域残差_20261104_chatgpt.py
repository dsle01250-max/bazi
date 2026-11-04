#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推75：以同一180度=15×12度靶点公平比较九执均分两法。

Printed 第1法 “以日减除之”, 第2法 “以日域乘之”.
“日减=r”与输出均作同刻绝对黄经，均是待校勘条件。
不能把数学“月域”候选声称是已存在的古文异本。
无657/714真实古历回算，不是天象E3。
"""
from fractions import Fraction

HALF=10800           # arcminutes = 6 signs
TITHI=720            # arcminutes = 12 degrees
TICKS_PER_DAY=60
MINUTES_PER_DAY=1440

def first_target_delta(P):
    return Fraction(HALF)-Fraction(P)

def future_tithi_delta(P):
    return (-Fraction(P)) % TITHI

def past_tithi_delta(P):
    return -(Fraction(P) % TITHI)

def compare(P,s=60,m=790):
    P,s,m=map(Fraction,(P,s,m))
    r=m-s
    assert r>0
    E=first_target_delta(P)
    t=E/r
    K=TICKS_PER_DAY*t
    first_s,first_m=K,E+K
    printed_second_s,printed_second_m=s*t,r*t
    hypothesis_m=m*t
    return (E,t,K,
            HALF-(P+first_m-first_s),
            HALF-(P+printed_second_m-printed_second_s),
            HALF-(P+hypothesis_m-printed_second_s))

def test():
    assert HALF==15*TITHI
    P=HALF-365   # 173deg55min; next tithi boundary is FULL MOON 180deg
    assert future_tithi_delta(P)==365
    assert compare(P)==(365,Fraction(1,2),30,0,30,0)
    P=HALF+365
    assert past_tithi_delta(P)==-365
    assert compare(P)==(-365,Fraction(-1,2),-30,0,-30,0)
    # Noncommon event example: P=5 degrees
    assert first_target_delta(300)==10500 and future_tithi_delta(300)==420
    for s in range(57,62):
        for e in (-700,-365,-100,0,100,365,700):
            P=HALF-e
            E,t,K,a,b,c=compare(P,s,730+s)
            assert E==e and a==0 and b==Fraction(s*e,730) and c==0
            if e>0: assert future_tithi_delta(P)==e
            if e<0: assert past_tithi_delta(P)==e
    # Only a conditional error scale; not a historical predicted eclipse error.
    delta_min=(Fraction(365,670)-Fraction(365,730))*1440
    assert delta_min==Fraction(4320,67)
    print("Fair shared 180-degree target, starting 173deg55min:")
    print("E 365 arcmin, event t 0.5 day = 30 Indian ticks")
    print("first-method residual 0; literal second 日域 residual 30 arcmin")
    print("hypothetical 月域 residual 0; NOT attested as a real variant")
    print("reverse signed test residual -30 arcmin")
    print("5-degree phase: toward 180-degree target 175deg vs next tithi 7deg")
    print("35 exact Fraction controls pass")
    print("spurious rerooting discrepancy",float(delta_min),"minutes (not E3)")
    print("PASS E1; no manuscript emendation and no observed eclipse claimed")

if __name__=="__main__":
    test()
