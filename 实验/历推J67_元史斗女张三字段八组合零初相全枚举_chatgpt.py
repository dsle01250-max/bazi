#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J67 finite 2^3 textual variants; E1 numerical consistency not E3 woodblock autopsy.
Inputs are Yuan 28 ecliptic mansions + twelve cusp table from digital witnesses.
No inference that an imprinted text actually reads the best-fitting combination.
"""
import json
from fractions import Fraction as Q
from itertools import product
from math import sqrt

MANSIONS="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
HOSTS="危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split()
MANSION_DEGREES="12.87 9.56 16.4 5.48 6.27 17.95 9.59 23.47 6.9 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.5 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75"
CUSP_BASE="12.6491 1.7363 3.7456 6.8805 8.3494 3.8680 15.2606 10.0797 1.1452 3.0115 2.7685 2.0638"

def fractions(s):
    return [Q(x) for x in s.split()]

def metrics(dou, nu, zhang_fen):
    c=fractions(CUSP_BASE)
    c[10]+=Q(dou-2)
    c[11]+=Q(nu-2)
    c[6]+=Q(zhang_fen-26,100)
    pos={}
    whole=Q(0)
    for name, length in zip(MANSIONS, fractions(MANSION_DEGREES)):
        pos[name]=whole
        whole+=length
    assert whole==Q("365.2575")
    b=[pos[h]+v for h,v in zip(HOSTS,c)]
    w=[(b[(i+1)%12]-b[i]) % whole for i in range(12)]
    assert sum(w,Q(0))==whole
    width_diff=[w[i]-w[i+6] for i in range(6)]
    half_diff=[(b[i+6]-b[i])%whole - whole/2 for i in range(6)]
    rms=lambda values: sqrt(sum(float(v*v) for v in values)/len(values))
    return rms(width_diff),rms(half_diff)

def main():
    cases=[]
    for dou,nu,z in product((2,3),(1,2),(26,36)):
        width,half=metrics(dou,nu,z)
        cases.append({"dou":dou,"nu":nu,"zhang_fen":z,
                      "six_opposite_width_RMSE_old_degree":round(width,12),
                      "six_halfturn_cusp_RMSE_old_degree":round(half,12)})
    cases.sort(key=lambda row:row["six_opposite_width_RMSE_old_degree"])
    assert len(cases)==8
    assert (cases[0]["dou"],cases[0]["nu"],cases[0]["zhang_fen"])==(3,2,26)
    assert abs(cases[0]["six_opposite_width_RMSE_old_degree"]-0.006690166914)<1e-9
    assert abs(cases[1]["six_opposite_width_RMSE_old_degree"]-0.054541345173)<1e-9
    assert all(cases[i]["six_opposite_width_RMSE_old_degree"]<cases[i+1]["six_opposite_width_RMSE_old_degree"] for i in range(7))
    print(json.dumps({"evidence":"E1 all 8 combinations of E2 electronic number variants, not E3 print verification",
       "source_fields":"斗二/三, 女一/二, 张二十六/三十六分",
       "metric_note":"necessary antipodal symmetry only, not unique proof of equal right-ascension houses",
       "results_sorted":cases,
       "best_over_second_ratio":round(cases[1]["six_opposite_width_RMSE_old_degree"]/cases[0]["six_opposite_width_RMSE_old_degree"],6),
       "limitations":["Printed Yuan 1370 glyphs not seen; do not emend historical sources from RMSE",
                      "The observed 2^3 set was chosen from textual variants; it is not a blind statistical significance test",
                      "A single current electronic edition is not independent of its underlying printed source",
                      "Original 1370 carved plate may have been printed later; distinguish plate date vs impression date",
                      "No cloud CI claim"]},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
