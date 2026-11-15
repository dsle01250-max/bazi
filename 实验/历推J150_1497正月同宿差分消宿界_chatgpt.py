#!/usr/bin/env python3
"""J150: three 1497 same-mansion consecutive day pairs.
Source: Takesako 2020, table 2 (printed p9), mirrored at
https://www.wagoyomi.info/futenreki/futenreki_moon.html .
Only standard library; no independent manuscript blind sample.
"""
from fractions import Fraction as F
from math import sqrt
rows = [
    # day number, lunar mansion, original within-mansion degrees
    (1,"危",F("5.3468")), (2,"室",F("1.8729")),
    (3,"室",F("15.2043")), (4,"奎",F("1.3043")),
    (5,"奎",F("14.1729")), (6,"婁",F("9.3100")),
    (7,"胃",F("8.7157")), (8,"昴",F("6.3900")),
    (9,"畢",F("7.3329")), (10,"參",F("2.1843")),
    (11,"井",F("5.2557")), (12,"井",F("17.5585")),
    (13,"鬼",F("0.0927")), (14,"柳",F("9.8581")),
    (15,"張",F("1.8557")),
]
assert len(rows)==15
assert len(set(row[1] for row in rows))==12
pairs = [(a,b) for a,b in zip(rows,rows[1:]) if a[1]==b[1]]
assert [(a[0],b[0]) for a,b in pairs]==[(2,3),(4,5),(11,12)]

def correction(q):
    q %= 248
    if q <= 62: m,s=q,1
    elif q <= 124: m,s=124-q,1
    elif q <= 186: m,s=q-124,-1
    else: m,s=248-q,-1
    return s*F(m*(124-m),700)

errors=[]
for a,b in pairs:
    i,j=a[0],b[0]
    obs=b[2]-a[2]
    pred=F("13.37")+correction(50+9*(j-1))-correction(50+9*(i-1))
    err=obs-pred
    errors.append(err)
    print(a[1], i,j, "obs",float(obs),"pred",float(pred),"err",float(err))
assert errors==[-F(1,35000),F(1,35000),-F(2,35000)]
rmse=sqrt(sum(float(e*e) for e in errors)/len(errors))
assert 0.000040 < rmse < 0.000041
assert max(abs(float(e)) for e in errors)==float(F(2,35000))
print("same-mansion pairs:",len(pairs),"unique mansions:",12,"pair RMSE:",rmse)
print("CAUTION: Three constraints are within the original training sample;")
print("this cancels mansion-boundary offsets, not parameter fitting or source dependence.")
