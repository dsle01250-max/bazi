#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P68: Futian epoch/counting audit and 930 Total-Turtle Jupiter phase.
Pure stdlib for historical day-count arithmetic.
The Swiss station result in the memo is an independent optional control and is
NOT required by this script.
"""
from decimal import Decimal, getcontext
getcontext().prec = 30

def jdn_julian(y, m, d):
    a = (14-m)//12
    yy = y + 4800 - a
    mm = m + 12*a - 3
    return d + (153*mm+2)//5 + 365*yy + yy//4 - 32083

epoch16 = jdn_julian(660,2,16)
epoch18 = jdn_julian(660,2,18)
epoch15 = jdn_julian(660,2,15)

known = [
    ("930_P4071_birth", (930,10,3), 98848),
    ("1113_Japan", (1113,1,15), 165428),
    ("1129_TotalTurtle_formal", (1129,2,12), 171300),
    ("1268_Japan", (1268,8,6), 222245),
]

rows=[]
for label, dt, target in known:
    jd=jdn_julian(*dt)
    h16_inc=jd-epoch16+1
    h15_zero=jd-epoch15
    h18_inc=jd-epoch18+1
    h18_zero=jd-epoch18
    assert h16_inc == target
    assert h15_zero == target
    assert h18_inc == target-2
    assert h18_zero == target-3
    rows.append((label, jd, target, h16_inc, h18_inc, h18_zero))

P=Decimal("398.8861")
N=Decimal("98848")
r=(N-Decimal("74")) % P
assert r == Decimal("249.1333")
assert r > Decimal("246.38410") and r < Decimal("381.88610")

print("epoch16 JDN", epoch16)
print("epoch18 JDN", epoch18)
for row in rows:
    print(row)
print("930 Total-Turtle r", r, "phase=夕留")
print("PASS: 660-02-16 inclusive / 660-02-15 zero-based closes all four day counts")
