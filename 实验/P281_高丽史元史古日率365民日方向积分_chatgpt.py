#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P281 independent stdlib E1 reproduction. S1/E4/E5 unresolved; CI NOT_RUN."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as fp:return list(csv.DictReader(fp))
def F(t):return (5133200-(31*t+24600)*t)*t/1e8
def S(t):return (4870600-(27*t+22100)*t)*t/1e8
def vf(n):return 1+F(n+1)-F(n)
def vs(n):return 1-S(n+1)+S(n)
def vector():
    return [[vf(i) for i in range(88)],
            [1]+[vs(i) for i in range(93,0,-1)],
            [vs(i) for i in range(94)],
            [1]+[vf(i) for i in range(88,0,-1)]]
def wrong():
    return [vector()[0],vector()[2],vector()[2],[vf(i) for i in range(89)]]
def reconstruct(branch,seq,ep,bounds):
    rows=[r for r in ep if r["branch"]==branch]
    raw=[sum(s) for s in seq]
    delta=[(float(r["night_distance_D_old"])-raw[k])/len(seq[k]) for k,r in enumerate(rows)]
    P=[float(rows[0]["night_L_first_old"])];V=[]
    for k,segment in enumerate(seq):
        for r in segment:
            v=r+delta[k]
            assert v>0
            V.append(v);P.append(P[-1]+v)
    assert len(V)==365
    assert all(abs(P[idx]-float(rows[k]["night_L_next_old"]))<1e-7 for k,idx in enumerate([88,182,276,365]))
    H=float(rows[0]["instant_H_first_old"])
    t=[]
    for b in bounds:
        L=H+float(b["palace_boundary_old"])
        n=next(i for i in range(365) if P[i]-1e-9<=L<P[i+1]-1e-9)
        f=(L-P[n])/V[n]
        t.append(n+f-.06)
    return delta,t
def main():
    ep=load("原证/P280_四正8段晨前夜半相距度_双象限分支_chatgpt.csv")
    b=load("原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv")
    seq=vector()
    assert list(map(len,seq))==[88,94,94,89]
    sums=list(map(sum,seq))
    assert all(abs(x-y)<1e-8 for x,y in zip(sums,[90.40093568,91.64713441,91.59864968,91.35035592]))
    a,ta=reconstruct("A_C4_literal_3_reanchor",seq,ep,b)
    c,tb=reconstruct("B_Y4_annual_4_equal",seq,ep,b)
    _,wrongta=reconstruct("A_C4_literal_3_reanchor",wrong(),ep,b)
    maxAB=max(abs(1440*(x-y)) for x,y in zip(ta,tb))
    maxNeg=max(abs(1440*(x-y)) for x,y in zip(ta,wrongta))
    assert abs(maxAB-15.1884305935)<.002
    assert abs(maxNeg-1645.395977)<.002
    print("P281 E1 PASS: 365 daily increments 4/4 endpoint closure per A and B")
    print("raw sums",sums,"A daily corrections",a,"B daily corrections",c)
    print("max A/B shift minutes",maxAB,"wrong direction max minutes",maxNeg)
    print("historical external ingress verified: ZERO / remote CI NOT_RUN")
if __name__=="__main__":main()
