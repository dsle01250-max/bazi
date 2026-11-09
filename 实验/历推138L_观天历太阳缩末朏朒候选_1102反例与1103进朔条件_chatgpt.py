#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""138L: UNVALIDATED candidate for Songshi v77 solar 朏朒, not historical execution."""
from fractions import Fraction as F

D, Y, LUN = 12030, 4393880, 355253
TURN = F(3314820389,10000)
LATE = F(88) + F(10958,D)
MOON = {6:(4546,322), 8:(4959,-154), 10:(4436,-594), 12:(3032,-979)}
STEMS,BRANCHES="甲乙丙丁戊己庚辛壬癸","子丑寅卯辰巳午未申酉戌亥"

def ganzhi(n):
    n %= 60
    return STEMS[n%10]+BRANCHES[n%12]

def calculate(year,k,scale=F(100),coord="winter_distance"):
    # Conditional epoch arithmetic inherited from 137L; source ordinal unresolved.
    winter=(5944808+(year-1092)+1)*Y
    mean=winter-winter%LUN+k*LUN
    turn=F(mean)%TURN
    day=int(turn//D)+1
    initial,rate=MOON[day]  # deliberately no extrapolation to unspecified days
    moon=F(initial)+F(rate)*((turn%D)/D)
    before_winter=F(winter-mean,D)
    x=abs(before_winter)
    assert x<=LATE
    if coord=="elapsed_from_segment_start": x=LATE-x
    elif coord!="winter_distance": raise ValueError(coord)
    signed=(-1 if before_winter>=0 else 1)*scale*x*(2*LATE-x)/366
    full=F(mean%D)+moon+signed
    carry=full//D
    small=full%D
    advance=small>=F(3*D,4)
    return {"mean":ganzhi(mean//D),"moon":moon,"solar":signed,
            "small":small,"hours":small*24/D,"advance":advance,
            "date":ganzhi(mean//D+carry+int(advance))}

t=calculate(1103,0)
assert t["mean"]=="丙子" and t["date"]=="丙子" and not t["advance"]
assert abs(float(t["moon"])-4925.76499117207)<1e-8
assert abs(float(t["solar"])+656.313883454)<1e-7
assert abs(float(t["small"])-8926.451107718)<1e-7
assert calculate(1102,-1)["date"]=="壬子"
assert calculate(1102,0)["date"]=="壬午"
assert calculate(1103,-1)["date"]=="丁未"
assert calculate(1103,1)["date"]=="丙午"
assert calculate(1103,0,scale=F(1,100))["date"]=="丁丑"
assert calculate(1103,0,coord="elapsed_from_segment_start")["date"]=="丙子"

if __name__=="__main__":
    for y,k in ((1102,-1),(1102,0),(1103,-1),(1103,0),(1103,1)):
        r=calculate(y,k)
        print(y,k,r["mean"],r["date"],"moon",float(r["moon"]),
              "solar",float(r["solar"]),"LMT",float(r["hours"]))
    print("PASS conditional Fraction model; original solar register and text unresolved")
