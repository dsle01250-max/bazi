#!/usr/bin/env python3
"""J170: exact integer modular epoch-variant diagnostic; no external dependencies."""
from fractions import Fraction
U,C,M,R=8400,44055,248057,91371
def calc(n):
    w=n*C%(60*U)
    l=(n%M)*R%M
    s=(w-l)%(60*U)
    return w,l,s
for n in (7070130,7070138):
    w,l,s=calc(n)
    print(n,"winter",divmod(w,U),"leap",l,"mean_new_moon",divmod(s,U))
assert calc(7070130)==(57150,173467,387683)
assert calc(7070138)==(409590,160264,249326)
assert Fraction(calc(7070130)[2]-calc(7070138)[2],U)==Fraction(138357,8400)
print("difference",Fraction(138357,8400))
