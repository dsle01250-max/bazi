#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P293: 24-symbol topology, 12 approximate widths and a non-historical negative control."""
import json
from fractions import Fraction
Z=list("子丑寅卯辰巳午未申酉戌亥")
G=list("癸艮甲乙巽丙丁坤庚辛乾壬")
W=[126,111,114,118,123,120,120,110,112,110,128,130] # 1/4 old-degree proxy
def audit():
    ring=[c for i,z in enumerate(Z) for c in [z,G[i]]]
    assert len(set(ring))==24 and ring==list("子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬")
    opp=[(ring[i],ring[i+12]) for i in range(12)]
    C=sum(W)
    bounds=[0]
    for w in W: bounds.append(bounds[-1]+w)
    assert C==1422 and bounds[6]==712 and C//2==711
    diffs=[W[i]-W[i+6] for i in range(6)]
    assert diffs==[6,1,2,8,-5,-10]
    def bin_at(x):
        x=x%C
        for i in range(12):
            if bounds[i]<=x<bounds[i+1]:return i
        raise AssertionError(x)
    bad=[x for x in range(C) if bin_at(x+C//2)!=(bin_at(x)+6)%12]
    assert len(bad)==94 and bad[0]==0 and bin_at(C//2)==5
    return {"status":"E1_PASS","ring":"".join(ring),"opposite_symbol_pairs":opp,
            "source_widths_proxy_sum":str(Fraction(C,4)),
            "source_proxy_gap_from_365_25":str(Fraction(36525,100)-Fraction(C,4)),
            "first_six_sum":str(Fraction(bounds[6],4)),
            "last_six_sum":str(Fraction(C-bounds[6],4)),
            "opposite_width_diff_quarter_old_degree":diffs,
            "conditional_quarter_degree_grid":C,"conditional_half_mismatches":len(bad),
            "model_cautions":"太=.75、前後=30 conditional only, NOT historical chart errors",
            "S1_original_double_read":0,"E3_independent_birth":0,"E4_full_chart":0,"E5_transmission":"OPEN"}
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,sort_keys=True,indent=2))
