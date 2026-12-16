#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent audit for XVAL-011-A26 finite affine algebra."""
from collections import Counter
from pathlib import Path
import csv, json, argparse, itertools

ROOT = Path(__file__).resolve().parent

def mm(A, B, p):
    a,b,c,d=A; e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)

def det(A,p):
    a,b,c,d=A
    return (a*d-b*c)%p

def inv(A,p):
    a,b,c,d=A; z=pow(det(A,p),-1,p)
    return (d*z%p,(-b)*z%p,(-c)*z%p,a*z%p)

def neg(A,p): return tuple((-x)%p for x in A)
def conjugate(P,A,p): return mm(mm(P,A,p),inv(P,p),p)

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--fiber",default="xval011_a26_fiber_profile.csv")
    ap.add_argument("--stable",default="xval011_a26_stable_restriction.csv")
    args=ap.parse_args()
    A=(1,1,1,4); S1=(4,0,0,1); S2=(1,0,0,4)
    GL=[M for M in itertools.product(range(5),repeat=4) if det(M,5)!=0]
    assert len(GL)==480
    C=[P for P in GL if mm(P,A,5)==mm(A,P,5)]
    N=[P for P in GL if conjugate(P,A,5) in (A,neg(A,5))]
    NP=[P for P in N if conjugate(P,S1,5) in (S1,S2) and conjugate(P,S2,5) in (S1,S2)]
    assert (len(C),len(N),len(NP))==(24,48,8)
    centralizer_formula=set()
    for u in range(5):
        for v in range(5):
            if (u,v)!=(0,0):
                centralizer_formula.add(((u+v)%5,v,v%5,(u+4*v)%5))
    assert set(C)==centralizer_formula
    P=(0,1,4,0)
    assert conjugate(P,A,5)==neg(A,5)
    assert conjugate(P,S1,5)==S2 and conjugate(P,S2,5)==S1
    assert {4*pow(r,-1,5)%5 for r in range(1,5)}=={1,2,3,4}
    assert {tuple(sorted((r,4*pow(r,-1,5)%5))) for r in range(1,5)}=={(1,4),(2,2),(3,3)}

    fiber=read_csv(ROOT/args.fiber)
    assert len(fiber)==16
    size_by_ratio={1:267840,2:267840,3:258624,4:263808}
    expected={
      1:{"rank9_fiber":"100:2304","rank18_fiber":"22:1152","rank36_fiber":"8:1152","rank72_fiber":"2:1152","rank144_fiber":"1:576","reverse_fiber_hist":"288:540;432:260"},
      2:{"rank9_fiber":"100:2304","rank18_fiber":"22:1152","rank36_fiber":"8:1152","rank72_fiber":"2:1152","rank144_fiber":"1:576","reverse_fiber_hist":"288:540;432:260"},
      3:{"rank9_fiber":"100:2304","rank18_fiber":"16:1152","rank36_fiber":"6:1152","rank72_fiber":"2:1152","rank144_fiber":"1:576","reverse_fiber_hist":"288:604;432:196"},
      4:{"rank9_fiber":"100:2304","rank18_fiber":"20:1152","rank36_fiber":"5:576;8:576","rank72_fiber":"2:1152","rank144_fiber":"1:576","reverse_fiber_hist":"288:568;432:232"}}
    ratio_counts=Counter()
    for row in fiber:
        b,c,r=map(int,(row["b"],row["c"],row["ratio"]))
        assert r==c*pow(b,-1,5)%5
        assert int(row["semigroup_size"])==size_by_ratio[r]
        assert int(row["c12_projection"])==6336 and int(row["c5_projection"])==800
        assert int(row["minusA_zero_translation_present"])==0
        for key,val in expected[r].items(): assert row[key]==val,(r,key,row[key],val)
        ratio_counts[r]+=1
    assert ratio_counts==Counter({1:4,2:4,3:4,4:4})

    stable=read_csv(ROOT/args.stable)
    assert len(stable)==36
    for row in stable:
        assert int(row["extra_restrictions"])==0
        assert int(row["missing_generated"])==0
        assert int(row["distinct_C15_restrictions"])==int(row["C15_generated_group"])
        assert int(row["stable_preserving_elements"])>=int(row["distinct_C15_restrictions"])

    result={
      "status":"PASS","GL2_F5_order":480,
      "centralizer_order":24,"normalizer_of_cyclic_A_order":48,
      "normalizer_of_A_and_unordered_coordinate_reflections_order":8,
      "centralizer_formula":"{uI+vA : (u,v)!=(0,0)}; determinant u^2-2v^2",
      "A_characteristic_polynomial":"x^2-2 irreducible over F5",
      "normalizer_witness":"P=[[0,1],[4,0]], PAP^-1=-A, PS1P^-1=S2, PS2P^-1=S1",
      "ratio_action":"r -> 4/r=-1/r mod5; orbits {1,4},{2},{3}",
      "paired_minus_A_zero_translation_present":"FALSE_IN_ALL_16_NONZERO_OFFSET_CASES",
      "fiber_cases":16,"ratio_counts":dict(ratio_counts),
      "stable_restriction_cases":36,"stable_restriction_set_equality":"PASS_36_OF_36",
      "historical_search":"NOT_RUN","XVAL_015":"UNTOUCHED"}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__": main()
