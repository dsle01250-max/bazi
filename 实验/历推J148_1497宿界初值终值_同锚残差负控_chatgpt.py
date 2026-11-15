#!/usr/bin/env python3
"""J148: initial vs tuned lunar mansion offsets, Takesako 2024 slides 68–70.
E1 mathematical replay of published derived values, NOT independent manuscript E3.
Source: https://www.kotenmon.com/dld/20241222/謎の暦法_符天暦.pdf
The URL above is descriptive only; see J148 memo for canonical percent-encoded URL.
"""
from fractions import Fraction as F
from math import sqrt

# Public presentation slides 68/69: A = lunar mansion boundary X + manuscript
# within-mansion sexagesimal-decimal hundredths (deg+min/100+sec/10000).
# Tabulated A values in original (initial) and final adjusted boundary versions.
initial=list(map(F, "331.2868 344.8129 358.1443 5.9943 18.8629 31.0000 43.4057 55.0800 67.0229 78.8743 91.9457 104.2485 116.7827 129.5481 142.5457".split()))
final=list(map(F, "332.0368 345.5629 358.8943 6.7443 19.6129 32.2500 44.6557 56.8300 68.7729 80.6243 92.6957 104.9985 117.5327 130.2981 143.2957".split()))
period=F("365.25")
def unwrap(a):
    v=[]
    for value in a:
        if v and value<v[-1]-period/2:
            value+=period
        v.append(value)
    return v
def delta(q):
    q%=248
    if q<=62: m,s=q,1
    elif q<=124: m,s=124-q,1
    elif q<=186: m,s=q-124,-1
    else: m,s=248-q,-1
    return s*F(m*(124-m),700)
def residuals(a):
    a=unwrap(a)
    phase=[delta(50+9*i) for i in range(15)]
    # FIX SAME day-2 anchor and daily 13.37 for both, no optimize parameters
    anchor=a[1]-phase[1]
    return [a[i]-(anchor+F("13.37")*(i-1)+phase[i]) for i in range(15)]
def metrics(a):
    r=residuals(a)[1:]
    return sqrt(sum(float(x*x) for x in r)/len(r)),max(abs(float(x)) for x in r)
assert len(initial)==len(final)==15
assert [final[i]-initial[i] for i in range(15)]==[F("0.75")]*5+[F("1.25")]*2+[F("1.75")]*3+[F("0.75")]*5
a,b=metrics(initial),metrics(final)
assert .49 < a[0] < .51
assert .0001 < b[0] < .0002
print("initial RMSE, max residual",a)
print("adjusted RMSE, max residual",b)
print("improvement ratio",a[0]/b[0])
print("NOTE: Both derived columns share the same ancient original, and the final boundary was tuned using lunar smoothness. Not an external prediction.")
