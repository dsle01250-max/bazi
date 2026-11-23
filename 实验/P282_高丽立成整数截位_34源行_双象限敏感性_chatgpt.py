#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P282 strict integers: truncate positive Ying/Suo difference before +/-.
Uses P277 samples and P280 endpoints + P276 ancient palace boundaries.
E1 own arithmetic; S1 source original facsimile and E5 propagation unknown.
"""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def source(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))
def fn(n):return (5133200-(31*n+24600)*n)*n
def sn(n):return (4870600-(27*n+22100)*n)*n
def integer_rate(stage,n):
    num=(fn(n+1)-fn(n)) if stage=="winter_ying" else (sn(n+1)-sn(n))
    assert num>=0
    # Ancient positive correction first; discard remainder at 1e-6 old degree
    return (1000000+(num//100 if stage=="winter_ying" else -(num//100)))/1_000_000
def original_rate(stage,n):
    num=(fn(n+1)-fn(n)) if stage=="winter_ying" else (sn(n+1)-sn(n))
    return 1+(num/1e8 if stage=="winter_ying" else -num/1e8)
def segments(quantized):
    v=integer_rate if quantized else original_rate
    return [[v("winter_ying",i) for i in range(88)],
            [1]+[v("summer_suo",i) for i in range(93,0,-1)],
            [v("summer_suo",i) for i in range(94)],
            [1]+[v("winter_ying",i) for i in range(88,0,-1)]]
def solve(branch,seg,endpoints,boundaries):
    er=[x for x in endpoints if x["branch"]==branch]
    D=[float(x["night_distance_D_old"]) for x in er]
    ds=[(D[i]-sum(seg[i]))/len(seg[i]) for i in range(4)]
    p=[float(er[0]["night_L_first_old"])]
    V=[]
    for i in range(4):
        for x in seg[i]:
            V.append(x+ds[i]);p.append(p[-1]+V[-1])
    assert len(V)==365
    assert all(abs(p[n]-float(er[i]["night_L_next_old"]))<1e-7 for i,n in enumerate([88,182,276,365]))
    H0=float(er[0]["instant_H_first_old"]);out=[]
    for b in boundaries:
        target=H0+float(b["palace_boundary_old"])
        idx=next(k for k in range(365) if p[k]-1e-10<=target<p[k+1]-1e-10)
        out.append(idx+(target-p[idx])/V[idx]-.06)
    return out
def main():
    sample=source("原证/P277_高丽立成34行原证差分审计_chatgpt.csv")
    matches=[abs(float(x["published_e2"])-integer_rate(x["stage"],int(x["day"])))<1e-10 for x in sample]
    assert len(sample)==34 and sum(matches)==33
    bad=[x for x,ok in zip(sample,matches) if not ok]
    assert len(bad)==1 and bad[0]["stage"]=="summer_suo" and bad[0]["day"]=="28"
    assert fn(89)==240144161 and sn(94)==240135032
    assert abs((91.401427-91.350342)-fn(1)/1e8+0.00000069)<1e-9
    assert abs((91.647201-91.598717)-sn(1)/1e8+0.00000073)<1e-9
    assert abs(23774.7125+49.9363-23824.6488)<1e-8
    assert abs(23868.7719-44.1231-23824.6488)<1e-8
    ep=source("原证/P280_四正8段晨前夜半相距度_双象限分支_chatgpt.csv")
    bounds=source("原证/P276_元史四正盈缩_十二次相对历元条件日_chatgpt.csv")
    out={}
    for b in ["A_C4_literal_3_reanchor","B_Y4_annual_4_equal"]:
        a=solve(b,segments(False),ep,bounds)
        z=solve(b,segments(True),ep,bounds)
        out[b]=max(abs((z[i]-a[i])*86400) for i in range(12))
        assert out[b]<.14
    print("P282 E1 PASS: fixed point source rate 33/34, sole exception summer day28")
    print("F89 numerator",fn(89),"S94 numerator",sn(94))
    print("Korean paired sums: winter-autumn=0.051085, spring-summer=0.048484")
    print("max 12-ci within-model quantization effect seconds",out)
    print("3 official E2 transcription anomalies candidates, original facsimile NOT checked")
    print("Independent 1281 historical 12-ci ingress observations: ZERO")
if __name__=="__main__":main()
