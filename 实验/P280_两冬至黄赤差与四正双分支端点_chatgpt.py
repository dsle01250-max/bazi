#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P280 typed ancient Yuan winter-solstice Huangchi delta + two branches.
E1 ancient arithmetic, E2 textual table; not a verified 1281 ephemeris.
Requires this repo's P273, P274, P276; no third-party Python dependencies.
"""
from pathlib import Path
import csv, runpy, math

ROOT = Path(__file__).resolve().parents[1]
p273 = runpy.run_path(str(ROOT/"实验/P273_元史黄赤道率_周应无拟合及十二次单锚_chatgpt.py"))
p274 = runpy.run_path(str(ROOT/"实验/P274_明史割圆弧矢_92黄赤率与元史全链实算_chatgpt.py"))
C,Y,A,B,EPOCH = 365.2575,365.2425,88.909225,93.712025,2188925.56
T=[A,B,B,A]; EDGE=[0,A,A+B,A+2*B,Y]
DAY_RATE=[1.051085,1.0,0.951516,1.0,1.051085]
XI_RAW=[90.400935,91.5987,91.5987,91.401441]

def circ(x):return (x+C/2)%C-C/2
def F(x):return (5133200-(31*x+24600)*x)*x/1e8
def S(x):return (4870600-(27*x+22100)*x)*x/1e8
def raw(k,u):return [u+F(u),u-S(B)+S(B-u),u-S(u),u+F(A)-F(A-u)][k]
def solstice():
    red=p273["RED"]; name=p273["NAMES"]
    r_zero=sum(red[:name.index("虛")])+6+315.1075
    r0=(r_zero-sum(red[:name.index("箕")]))%C
    assert abs(r0-10)<1e-10
    r1=r0+Y-C
    h0=(-p273["to_y"](-r0))%C
    h1=h0+circ(p273["to_y"](Y-C))
    delta=(r0-h0)-(r1-h1)
    return r0,r1,h0,h1,delta
def build(targets):
    ds=[(targets[k]-(targets[k-1] if k else 0)-raw(k,T[k]))/T[k] for k in range(4)]
    def pos(t):
        k=3 if t==Y else next(k for k in range(4) if EDGE[k]<=t<EDGE[k+1])
        return (targets[k-1] if k else 0)+raw(k,t-EDGE[k])+ds[k]*(t-EDGE[k])
    return pos,ds
def invert(f,b):
    a,z=0.,Y
    for _ in range(68):
        m=(a+z)/2
        if f(m)<b:a=m
        else:z=m
    return (a+z)/2

def main():
    r0,r1,h0,h1,d=solstice()
    assert abs(d-.0011942015646866)<1e-10
    dg=(C-Y)*(1-1/p274["red"](1))
    assert abs(d-dg)<1e-6
    dates=[EPOCH+t for t in EDGE]
    jdn=[math.floor(x+.5) for x in dates]
    fraction=[(x+.5)%1 for x in dates]
    gaps=[jdn[i+1]-jdn[i] for i in range(4)]
    assert gaps==[88,94,94,89]
    qs={"A_C4_literal_3_reanchor":C/4+d/4,
        "B_Y4_annual_4_equal":Y/4+d/4}
    ends={}; conditions={}
    for key,q in qs.items():
        targets=[q,2*q,3*q,Y+d]
        pos,_=build(targets)
        ends[key]=pos
        angles=[h0+x for x in [0]+targets]
        midnight=[angles[k]-fraction[k]*DAY_RATE[k] for k in range(5)]
        dist=[midnight[k+1]-midnight[k] for k in range(4)]
        conditions[key]=(angles,midnight,dist,[(dist[k]-XI_RAW[k])/gaps[k] for k in range(4)])
        assert abs(sum(dist)-(midnight[4]-midnight[0]))<1e-10
        assert abs(pos(Y)-(Y+d))<1e-9
    old,_=build([C/4,C/2,3*C/4,C])
    table=list(csv.DictReader((ROOT/"原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv").open(encoding="utf-8-sig")))
    shifts=[]
    for r in table:
        b=float(r["palace_boundary_old"])
        a=invert(ends["A_C4_literal_3_reanchor"],b)
        z=invert(ends["B_Y4_annual_4_equal"],b)
        shifts.append((z-a)*1440)
    assert len(table)==12 and abs(max(map(abs,shifts))-15.26036127546)<.002
    assert abs(qs["A_C4_literal_3_reanchor"]-qs["B_Y4_annual_4_equal"]-.00375)<1e-10
    print("P280 E1 PASS: annual delta old",format(d,'.12f'),"geometry route",format(dg,'.12f'))
    print("R0 R1 H0 H1",r0,r1,h0,h1)
    print("local JDN days",jdn,"midnight day gaps",gaps,"fractions",fraction)
    for key in conditions:
        print(key,"night interval D",conditions[key][2],"per-day corrections",conditions[key][3])
    print("max 12-ci conditional minutes A vs B",max(map(abs,shifts)))
    print("S1 source facsimile NOT VERIFIED; real 1281 day-by-day ingress NOT VERIFIED; remote CI NOT RUN")
if __name__ == "__main__":
    main()
