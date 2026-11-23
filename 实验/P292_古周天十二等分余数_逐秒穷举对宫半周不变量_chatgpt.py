#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P292 exact old-second quotient/remainder, opposed-house symmetry and exhaustive boundary controls.
Only synthetic ROUND_12_EQUAL from Xingxue Dacheng's E2 text; not attested real mansion boundaries.
"""
import json
from bisect import bisect_right
from fractions import Fraction

def audit():
    # 100 old minutes / degree; 100 old seconds / minute.
    totals={"vol1_text":3652050,"vol13_approx":3652500,
            "twelve_item_sum":3652550,"yuan_vol54":3652575}
    quot={k:{"quotient":v//12,"remainder":v%12} for k,v in totals.items()}
    assert quot["twelve_item_sum"]=={"quotient":304379,"remainder":2}
    w=[304380 if i in (0,6) else 304379 for i in range(12)]
    C=sum(w); assert C==totals["twelve_item_sum"]
    B=[0]
    for value in w: B.append(B[-1]+value)
    assert B[-1]==C and C%2==0
    half=C//2
    assert all(w[i+6]==w[i] for i in range(6))
    assert all(B[i+6]-B[i]==half for i in range(7))
    deviations=[Fraction(12*B[i]-i*C,12) for i in range(13)]
    maxdev=max(abs(v) for v in deviations)
    assert maxdev==Fraction(5,6) # under 1 ancient second of ideal 12th division
    def palace(x):
        return bisect_right(B,x%C)-1
    one_bad=[]
    half_bad=[]
    for x in range(C):
        p=palace(x)
        if palace(x+w[0])!=(p+1)%12: one_bad.append(x)
        if palace(x+half)!=(p+6)%12: half_bad.append(x)
    assert len(one_bad)==10 and len(half_bad)==0
    assert one_bad==[304379,608758,913137,1217516,1521895,
                     2130654,2435033,2739412,3043791,3348170]
    return {"status":"E1_PASS","grid_N":C,"old_second_widths":w,
            "boundaries":B,"half_circle_old_seconds":half,
            "max_deviation_from_ideal_12th_in_old_second":str(maxdev),
            "quotients":quot,"single_palace_shift_first_width_mismatches":len(one_bad),
            "single_palace_mismatch_positions":one_bad,
            "half_circle_shift_mismatches":len(half_bad),
            "S1_two_independent_prints_verified":0,
            "E3_independent_historical_birth":0,
            "E4_full_body_degree_chart":0,"E5_provenance":"OPEN"}
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,sort_keys=True,indent=2))
