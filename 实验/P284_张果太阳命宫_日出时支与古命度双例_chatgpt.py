#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P284 E1: Zhangguo M=(sun+3-hour)%12; candidate Wan sunrise branch.
Checks two source worked examples and 144 pairs; ideal sunrise latitude controls.
Historic chart provenance remains E2 partial, no S1/E4/E5 promotion.
Requires repo's P273 Yuan 28 yellow mansion widths.
"""
from math import acos,atan,cos,degrees,floor,pi,radians,sin,tan
from pathlib import Path
import runpy
ROOT=Path(__file__).resolve().parents[1]
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
def ming(s,h,r=3):return (s+r-h)%12
def sunrise(lat,declination):
    x=-tan(radians(lat))*tan(radians(declination))
    if abs(x)>1: return None
    return 12-degrees(acos(x))/15
def solar_time_branch(hour):return int(floor((hour+1)/2))%12
def locate(lam,starts,stars,C):
    x=lam%C
    i=next(k for k in range(28) if starts[k]<=x<starts[k+1])
    return stars[i],x-starts[i]
def main():
    assert BRANCHES[ming(0,9)]=="午"
    assert BRANCHES[ming(0,8)]=="未"
    assert (BRANCHES[ming(0,8,2)],BRANCHES[ming(0,8,3)],BRANCHES[ming(0,8,4)])==("午","未","申")
    all_cells=[(s,h) for s in range(12) for h in range(12)]
    assert len(all_cells)==144
    assert all((ming(s,h,4)-ming(s,h,3))%12==1 for s,h in all_cells)
    assert all((ming(s,h,2)-ming(s,h,3))%12==11 for s,h in all_cells)
    epsilon=23.4393
    geo={}
    for lat in (0,20,40,55):
        for season,dec in (("winter",-epsilon),("spring",0),("summer",epsilon),("autumn",0)):
            t=sunrise(lat,dec)
            geo[(lat,season)]=(t,BRANCHES[solar_time_branch(t)])
    assert geo[(40,"winter")][1]=="辰" and geo[(40,"summer")][1]=="寅"
    assert geo[(20,"winter")][1]==geo[(20,"summer")][1]=="卯"
    threshold=degrees(atan(sin(radians(15))/tan(radians(epsilon))))
    assert abs(threshold-30.8360087429)<1e-7
    yuan=runpy.run_path(str(ROOT/"实验/P273_元史黄赤道率_周应无拟合及十二次单锚_chatgpt.py"))
    stars=yuan["NAMES"];widths=yuan["YELLOW"];C=yuan["C"]
    starts=[0.]
    for w in widths:starts.append(starts[-1]+w)
    assert abs(starts[-1]-C)<1e-8
    checks=[]
    for solarstar,degree,expectedStar,expectedDegree in (("虛",6,"星",5),("女",3,"柳",4)):
        sol=starts[stars.index(solarstar)]+degree
        star,frac=locate(sol+C/2,starts,stars,C)
        checks.append((star,frac))
        assert star==expectedStar and floor(frac)==expectedDegree
        assert round(frac)!=expectedDegree
    # Important negative control: author's sun 斗19 -> alleged 张1 cannot be
    # interpreted as automatic sky antipode without knowing his birth hour.
    sunDou=starts[stars.index("斗")]+19
    star,d=locate(sunDou+C/2,starts,stars,C)
    assert star=="井" and 23<d<24
    print("P284 E1 PASS: Zhangguo source example 子/酉→午, Cai 子/申→未")
    print("144x dawn shifts seasonal at winter +1 and summer -1")
    print("40N geometric winter summer sunrise",geo[(40,"winter")],geo[(40,"summer")])
    print("threshold latitude degree",threshold)
    print("2 source life-degree examples opposite + floor",checks)
    print("Dou19 naive anti-sun",star,d,"does not equal Zhang1 without birth hour")
    print("S1 original birth record E3, full E4 and direct astrology lineage E5 all OPEN")
if __name__=="__main__":main()
