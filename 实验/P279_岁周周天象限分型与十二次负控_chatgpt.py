#!/usr/bin/env python3
# P279: Q_YEAR vs Q_CELESTIAL, E1 CONTINUOUS PROXY ONLY.
# Real 1281 delta and ancient midnight solar L0,v remain unknown.
import csv
from pathlib import Path
C,Y,A,B=365.2575,365.2425,88.909225,93.712025
F=lambda t:(5133200-(31*t+24600)*t)*t/1e8
S=lambda t:(4870600-(27*t+22100)*t)*t/1e8
T=[A,B,B,A]; E=[0,A,A+B,A+2*B,Y]
def raw(k,u):
    return [u+F(u),u-S(B)+S(B-u),u-S(u),u+F(A)-F(A-u)][k]
def make(q):
    delta=[(q-raw(k,t))/t for k,t in enumerate(T)]
    def pos(t):
        k=3 if t==Y else next(k for k in range(4) if E[k]<=t<E[k+1])
        return k*q+raw(k,t-E[k])+delta[k]*(t-E[k])
    return pos,delta
def inv(fn,angle):
    l,r=0.,Y
    for _ in range(68):
        t=(l+r)/2
        if fn(t)<angle:l=t
        else:r=t
    return (l+r)/2
def main():
    here=Path(__file__).resolve().parents[1]
    input=here/'原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv'
    data=list(csv.DictReader(input.open(encoding='utf-8-sig')))
    qs=[C/4,Y/4,Y/4+0.0012/4]
    models=[make(q)[0] for q in qs]
    shifts=[]
    for r in data:
        b=float(r['palace_boundary_old'])
        tt=[inv(f,b) for f in models]
        shifts.append(((tt[1]-tt[0])*1440,(tt[2]-tt[0])*1440))
    assert len(shifts)==12
    assert abs(max(abs(a) for a,b in shifts)-19.429)<0.002
    assert abs(max(abs(b) for a,b in shifts)-17.875)<0.002
    assert abs((4*qs[2]-C)-(-0.0138))<1e-10
    assert abs((Y+0.0012-C)-(-0.0150+0.0012))<1e-10
    print('P279 E1 PASS: Q_C, Q_Y and Xing example, 12 typed conditional crossings')
    print('maximum conditional time shift (min)',max(abs(a) for a,b in shifts),max(abs(b) for a,b in shifts))
    print('1281 historical solar ingress: NOT VERIFIED (needs authentic annual Huang-Chi delta and nightly L0/v)')
if __name__=='__main__':main()
