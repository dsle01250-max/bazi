#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P288 standard-library regression: pass-through reflection, opposed lunar directions.
E1 modern modular candidate mathematics ONLY, not ancient exact charts.
"""
from collections import Counter
import json

Z = "子丑寅卯辰巳午未申酉戌亥"
mod = lambda x: x % 12
pairs=[(0,3),(1,2),(4,11),(5,10),(6,9),(7,8)]

def pass_gate(x):
    return mod(3-x)

def ming(s,h):
    return mod(s+3-h)

def body_candidates(s,l,h):
    m=ming(s,h)
    return (m,mod(l+9-h),mod(l+h-9),mod(m+6),l)

def assert_p288():
    # Six couples cover twelve points; involution has no fixed points
    assert len({x for couple in pairs for x in couple})==12
    for x,y in pairs:
        assert pass_gate(x)==y
        assert pass_gate(y)==x
    for x in range(12):
        assert pass_gate(pass_gate(x))==x
        assert pass_gate(x)!=x
    # 144 affine possibilities, the six examples have ONE solution
    fit=[(a,b) for a in range(12) for b in range(12)
         if all(mod(a*x+b)==y for x,y in pairs)]
    assert fit==[(11,3)]
    # Seven concentric groups around mao
    groups={k:[x for x in range(12) if min(mod(x-3),mod(3-x))==k]
            for k in range(7)}
    assert [len(groups[k]) for k in range(7)]==[1,2,2,2,2,2,1]
    # Dihedral representation is *mathematical*, not historical vocabulary
    T=lambda k,x:mod(x+k)
    R=pass_gate
    for k in range(12):
        for x in range(12):
            assert R(T(k,x))==T(-k,R(x))
    rot={tuple(T(k,x) for x in range(12)) for k in range(12)}
    refl={tuple(T(k,R(x)) for x in range(12)) for k in range(12)}
    assert len(rot)==12 and len(refl)==12 and not (rot&refl)
    count=Counter()
    records=[]
    for s in range(12):
        for l in range(12):
            for h in range(12):
                m,lf,lr,b,c=body_candidates(s,l,h)
                assert mod(lr-lf)==mod(2*(h-9))
                assert mod(lf-b)==mod(l-s)
                assert mod(lr-b)==mod(l-s+2*h-6)
                assert (lf==lr)==(h in (3,9))
                count["n"]+=1
                count["LF_eq_LR"]+=lf==lr
                count["LF_eq_B"]+=lf==b
                count["LR_eq_B"]+=lr==b
                count["LF_LR_B"]+=lf==lr==b
                count["LF_LR_B_C"]+=lf==lr==b==c
                records.append((s,l,h,m,lf,lr,b,c))
    expected={"n":1728,"LF_eq_LR":288,"LF_eq_B":144,
              "LR_eq_B":144,"LF_LR_B":24,"LF_LR_B_C":12}
    assert dict(count)==expected,(count,expected)
    assert body_candidates(2,2,0)==(5,11,5,11,2)
    assert body_candidates(4,10,4)==(3,3,5,9,10)
    assert body_candidates(4,9,5)==(2,1,5,8,9)
    return {"status":"E1_PASS","affine_unique":fit,
            "rotation_reflection_transforms":len(rot|refl),
            "group_sizes":[len(groups[k]) for k in range(7)],
            "counts":expected,"S1_original_char_verified":0,
            "E3_independent_historical_birth":0,"E4_full_historical_chart":0}

if __name__ == "__main__":
    print(json.dumps(assert_p288(),ensure_ascii=False,sort_keys=True,indent=2))
