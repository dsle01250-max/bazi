#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P92 strict source-limited E1: ancient degree unit, reverse count, full seven youth cases."""
from fractions import Fraction
from math import ceil
BR="子丑寅卯辰巳午未申酉戌亥"
CIRCUM=Fraction(1461,4) # only if text's 365.25 old-du convention applies
WIDTH=CIRCUM/12
assert WIDTH==Fraction(487,16)
assert WIDTH-30==Fraction(7,16)
assert WIDTH/30==Fraction(487,480)
assert Fraction(360)/CIRCUM==Fraction(480,487)
EXAMPLES=[
    ("事林广记 起安命",3,0,6),
    ("事林广记 推命宫",10,5,8),
    ("张果星宗 安命度法",0,9,6),
]
def birth_at_sun(a,h):
    return (a+3-h)%12
def mao_at_sun_same_direction(a,h):
    return (a+h-3)%12
match=sum(birth_at_sun(a,h)==mao_at_sun_same_direction(a,h)
          for a in range(12) for h in range(12))
assert match==24
assert all(birth_at_sun(a,h)==expect for _,a,h,expect in EXAMPLES)
assert sum(mao_at_sun_same_direction(a,h)==expect
           for _,a,h,expect in EXAMPLES)==1
for name,a,h,m in EXAMPLES:
    print(name,"sun",BR[a],"hour",BR[h],
          "birth-to-mao",BR[birth_at_sun(a,h)],
          "mao-to-birth-conditional",BR[mao_at_sun_same_direction(a,h)])
# Reuse the secondary 午 30-cell sequence; NOT an inspected historical scan.
wu=([("张",i) for i in range(14,0,-1)]
    +[("星",i) for i in range(6,0,-1)]
    +[("柳",i) for i in range(13,3,-1)])
assert len(wu)==30
cases=[
 (("星",5),15), (("柳",3),11), (("柳",4),11),
 (("柳",5),11), (("张",11),20), (("张",12),20),
 (("张",13),20)]
counts={"PASS":0,"CONFLICT":0,"OUT_OF_TABLE":0}
for sym,text_age in cases:
    if sym not in wu:
        counts["OUT_OF_TABLE"]+=1
        print("OUT_OF_TABLE",sym,"book",text_age)
        continue
    col=wu.index(sym)+1
    age=10+ceil((31-col)/3) # P91 tentative, not a validated ancient age rule
    status="PASS" if age==text_age else "CONFLICT"
    counts[status]+=1
    print(status,sym,"col",col,"computed",age,"book",text_age)
assert counts=={"PASS":5,"CONFLICT":1,"OUT_OF_TABLE":1}
assert wu.index(("张",11))+1==4 and ("柳",3) not in wu
print("PASS: 365.25 old du / 12 =",WIDTH,"; 30-cell proportional unit",WIDTH/30)
print("PASS: same-direction formulas agree",match,"/144; 3 examples 3/3 vs 1/3")
print("PASS: seven text cases 5/1/1. E3/E4/E5 and scan-target NOT RUN.")
