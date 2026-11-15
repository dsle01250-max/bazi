#!/usr/bin/env python3
"""J149: integer modular endpoint constraint for 1497 lunar anomaly labels.
Only exact arithmetic. These endpoint labels are Takesako 2020's reporting,
NOT two independent surviving original manuscript transcriptions.
"""
from math import gcd
MOD=248
q_start=50                       # 1497 正月初一 疾初50
q_end=124-61                     # 1497 二月初一 疾末61 -> q63
delta=(q_end-q_start)%MOD
assert (q_start,q_end,delta)==(50,63,13)
assert gcd(29,MOD)==1
inv=pow(29,-1,MOD)
k=(delta*inv)%MOD
assert inv==77 and k==9
candidates=[x for x in range(MOD) if (29*x-delta)%MOD==0]
assert candidates==[9]
# Negative control: 30-day hypothetical month with the same endpoint tags.
# gcd(30,248)=2, which does not divide delta=13.
assert gcd(30,MOD)==2 and delta%2==1
assert not any((30*x-delta)%MOD==0 for x in range(MOD))
# Distinguish phase-label predictive consistency from position external test.
def correction(q):
    if q<=62: m,s=q,1
    elif q<=124: m,s=124-q,1
    elif q<=186: m,s=q-124,-1
    else: m,s=248-q,-1
    return s*m*(124-m)/700
assert abs(correction(63)-5.49)<1e-12
assert abs(correction(72)-5.348571428571429)<1e-12
print("endpoints q50 -> q63; interval 29d")
print("29^-1 mod248",inv,"unique integer daily advance mod248",k)
print("30-day countermodel no integer solution")
print("second-month day1 and day2 correction predictions",correction(63),correction(72))
print("NOT a lunar-longitude out-of-sample test; original February mansion values unavailable.")
