#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P289: a typed Upper/Lower plate reconstruction, E1 only.
Book text E2: 星學大成卷10/11/12. No historical chart or source-image claims.
"""
from collections import Counter
import json

Z="子丑寅卯辰巳午未申酉戌亥"
def mod(x):return x%12
PAIRS10={"亥":"申","子":"酉","丑":"戌","寅":"亥",
         "戌":"未","卯":"子","酉":"午","辰":"丑",
         "申":"巳","未":"辰","午":"卯","巳":"寅"}
def ming(s,h,r=3):return mod(s+r-h)
def top_to_ground(top,m,r=3):return mod(top+m-r)
def ground_to_top(earth,m,r=3):return mod(earth+r-m)
def hour_only(earth,h):return mod(earth+3-h)

CASES=[
 {"id":"Yu", "s":9,"h":6,"m":6,"events":[("Sun",9,6,"DIRECT"),("Moon",10,7,"DIRECT")]},
 {"id":"Cai","s":0,"h":8,"m":7,"events":[("Venus",2,10,"COMPOSED_CHAPTER"),("Mars",1,9,"COMPOSED_CHAPTER")]}
]
def run():
    assert len(PAIRS10)==12
    for upper,lower in PAIRS10.items():
        assert top_to_ground(Z.index(upper),0)==Z.index(lower)
    models=Counter()
    for c in CASES:
        assert ming(c["s"],c["h"])==c["m"]
        for name,earth,sky,status in c["events"]:
            models["events"]+=1
            models["M_anchor"]+=int(ground_to_top(earth,c["m"])==sky)
            models["hour_only"]+=int(hour_only(earth,c["h"])==sky)
    assert dict(models)=={"events":4,"M_anchor":4,"hour_only":2}
    total=0; ambiguous=0
    for s in range(12):
        for l in range(12):
            for h in range(12):
                m=ming(s,h)
                assert ground_to_top(s,m)==h
                assert ground_to_top(l,m)==mod(l+h-s)
                assert (ground_to_top(l,m)==hour_only(l,h))==(m==h)
                ambiguous+=(m==h)
                total+=1
    assert (total,ambiguous)==(1728,144)
    variable=0
    for s in range(12):
        for h in range(12):
            for r in (2,3,4):
                m=ming(s,h,r)
                for x in range(12):
                    assert ground_to_top(x,m,r)==mod(x+h-s)
                    assert mod(ground_to_top(x,m,3)-ground_to_top(x,m,r))==mod(3-r)
                    variable+=1
    assert variable==5184
    return {"result":"E1_PASS","vol10_12_pair_matches":12,"events":dict(models),
            "twelve_cubed":total,"M_equal_H":ambiguous,
            "rising_reference_checks":variable,
            "S1_original_print_verified":0,"E3_independent_birth":0,"E4_full_historical_chart":0}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,sort_keys=True,indent=2))
