#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推107L：30/35 × 定朔/定望，1183与1185早晚日出区间反证。
仅对金史“未明示的昼/晨界修正”作条件假设 q∈[0,QMAX]，
不是声称古代原本定义了日出后q的唯一修正式。
原文：金史21「二十四气陟降及日出分」，22「月食甚定余」「月食定用分」
「日月出入带食所见分数」；金史四库电子与通行本异文。
不使用NASA/Swiss拟合古常数；独立Fraction脚本由ChatGPT-Web于2026-11-08执行。
"""
from fractions import Fraction as F

D=F(5230)
Y=F(1910224)
L=F(154445)
BASE=88639656
TURN=F(1441106066,10000)
NODE=F(1423199368,10000)
QTERM=Y/24
SOLAR={
    19:("寒露",F(911),F(38576,10000),F(2245,10000)),
    23:("大雪",F(276),F(167852,10000),F(19,100))
}
MOON={
     6:("朓",F(1968),F(141),F(1373)),
    10:("朓",F(1921),-F(258),F(1271)),
    19:("朒",F(1788),F(219),F(1281)),
    24:("朒",F(1870),-F(278),F(1408))
}
SUNRISE={
    1183:(F("1557.52"),F("1567.92")),
    1185:(F("1366.14"),F(1434))
}
QMAX=4*(D/4)**2/F(100000)

def clock(x):
    s=float(x*86400/D)
    return f"{int(s//3600):02d}:{int(s%3600//60):02d}:{s%60:06.3f}"

def compute(year,n):
    t=(BASE+year-1180)*Y
    m0=t-t%L
    full=m0+n*L+L/2
    new=m0+n*L
    season=int((full-t)//QTERM)%24
    name,acc,rate,diff=SOLAR[season]
    age=(full-t)%QTERM
    ndays=int(age//D)
    rem=age%D
    solar=acc-sum((rate+i*diff for i in range(ndays)),F(0))-(rate+ndays*diff)*rem/D
    day=int((full%TURN)//D)+1
    kind,moonbase,moonrate,fullspeed=MOON[day]
    moon=moonbase+moonrate*((full%TURN)%D)/D
    moon_sign=moon if kind=="朒" else -moon
    net=-solar+moon_sign
    ingress=(full%NODE-solar+10*moon_sign/127)%NODE
    near=min(ingress,abs(ingress-NODE/2),NODE-ingress)
    assert F(1700)<near<F(5100)
    mag=(F(5100)-near)/340
    fan=full%D+F(1337)*net/fullspeed
    assert 0<fan<D

    newday=int((new%TURN)//D)+1
    newspeed=MOON[newday][3]
    # Two text axes, NOT four independently attested printed editions:
    # (lunar coefficient 30 vs 35) × (denominator 转定分 at 望 vs 朔).
    alternatives={}
    for c in (30,35):
        for mode,speed in (("望",fullspeed),("朔",newspeed)):
            U=mag*(c-mag)*2100/speed
            earliest=fan-U
            latest=fan+QMAX-U
            alternatives[(c,mode)]=(U,earliest,latest)
    Rmin,Rmax=SUNRISE[year]
    return locals()

def main():
    assert QMAX==F(273529,4000)
    results={}
    for year,n in ((1183,12),(1185,10)):
        r=compute(year,n)
        results[year]=r
        assert abs(r["mag"]-F("7.015467804652498" if year==1183 else "5.11782926287701"))<F(1,10**10)
        print("EVENT",year,"season",r["name"],"full-day",r["day"],"new-day",r["newday"])
        print("  magnitude:",float(r["mag"]),"uncorrected peak:",clock(r["fan"]))
        print("  night-formula maximum q:",float(QMAX),"ancient units")
        print("  old sunrise bounds:",clock(r["Rmin"]),clock(r["Rmax"]))
        for (c,mode),(U,lo,hi) in r["alternatives"].items():
            print(" ",c,"speed at",mode,"U",f"{float(U):.6f}",
                  "initial contact interval",clock(lo),"to",clock(hi))
            if year==1183:
                assert lo>r["Rmax"],("not robust negative",c,mode)
            else:
                assert hi<r["Rmin"],("not robust positive",c,mode)
        if year==1185:
            # The original textual nighttime guard is not resolved by the seasonal
            # sunrise endpoints: even the uncorrected maximum lies inside them.
            assert r["Rmin"]<r["fan"]<r["Rmax"]
            slowest_contact=max(t[2] for t in r["alternatives"].values())
            q_threshold=r["Rmin"]+r["alternatives"][(30,"望")][0]-r["fan"]
            assert q_threshold>QMAX
            print("  latest possible initial contact:",clock(slowest_contact))
            print("  margin to earliest sunrise:",float(r["Rmin"]-slowest_contact),"ancient units")
            print("  q needed to reverse H30/望:",float(q_threshold),"ancient units")
        else:
            earliest_contact=min(t[1] for t in r["alternatives"].values())
            print("  earliest possible initial contact:",clock(earliest_contact))
            print("  margin beyond latest sunrise:",float(earliest_contact-r["Rmax"]),"ancient units")
        print()
    print("PASS 107L: four textual combinations × q∈[0,QMAX] robustly separate 1183 and 1185.")
    print("LIMITATION: q bound for daylight/morning is a declared hypothesis, not historical text.")
    print("LIMITATION: original Jin print and clock epoch/longitude are not authenticated.")

if __name__=="__main__":
    main()
