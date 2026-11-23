#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P295: independent half-segment falsifiers across two E2 Siku e-texts.
The four combinations are deliberately cross-source CONDITIONAL models;
they are not historical predictions or attested chart error rates.
Sources: Xingxue Dacheng juan 1+2; Liuren Daquan juan 11.
"""
import json
from fractions import Fraction as F
H="斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕".split()
XW=list(map(F,[24,7,"11.5",9,16,18,15,"17.5",13,"14.5",11,16,"0.5",9,30,3,14,7,19,19,"18.5",13,9,16,5,5,17,10]))
# Liuren Daquan 11 printed positive degrees. Zui/觜 attached to Shen/參.
Lraw=dict(zip(H,[22,6,10,8,15,17,9,17,11,15,10,15,0,9,30,2,12,5,17,19,17,12,8,15,5,6,17,9]))
assert sum(Lraw.values())==338
LW=[F(Lraw[h]+int(h!="觜")) for h in H]
assert sum(LW)==365 and sum(XW)==F("367.5") and len([h for h in H if h!="觜"])==27
Z=list("子丑寅卯辰巳午未申酉戌亥")
XC=list(zip(["女","斗","尾","氐","軫","張","柳","井","畢","胃","奎","危"],[1,3,3,1,9,14,3,8,6,3,1,12]))
LC=list(zip(["女","斗","尾","氐","軫","張","柳","井","畢","胃","奎","危"],[0,3,2,1,9,14,3,8,6,3,0,12]))
LEFT=list(zip(["危","牛","箕","心","亢","軫","張","鬼","井","畢","婁","壁"],[6,2,6,0,3,1,1,1,2,0,7,2]))
RIGHT=list(zip(["女","斗","尾","氐","軫","翼","柳","井","畢","胃","奎","室"],[8,10,9,7,16,4,11,15,13,11,9,4]))
ROUGH=list(map(F,["31.5","27.75","28.5","29.5","30.75",30,30,"27.5",28,"27.5",32,"32.5"]))
# Explicit "前後各" read literally as edges from precise palace boundary.
EXPLICIT={5:(F(8),F(8)),6:(F("7.5"),F("7.5")),10:(F(8),F(8))}
def audit(widths,cusps):
    C=sum(widths);start={};acc=F(0)
    for h,w in zip(H,widths):start[h]=acc;acc+=w
    def pos(p):
        h,n=p
        assert F(0)<=F(n)<=widths[H.index(h)],(h,n)
        return start[h]+F(n)
    def arc(p,q): return (pos(p)-pos(q))%C
    w=[];tri=[]
    for i in range(12):
        past=cusps[(i-1)%12];now=cusps[i]
        t=(arc(past,LEFT[i]),arc(LEFT[i],RIGHT[i]),arc(RIGHT[i],now))
        width=arc(past,now)
        assert min(t)>0 and sum(t)==width
        w.append(width);tri.append(t)
    assert sum(w)==C
    exact=sum(x==y for x,y in zip(w,ROUGH))
    mae=sum(abs(x-y) for x,y in zip(w,ROUGH))/12
    explicit_match=sum(tri[i][k]==target[j]
                       for i,target in EXPLICIT.items()
                       for j,k in enumerate((0,2)))
    return C,w,tri,exact,mae,explicit_match
def check():
    assert sum(a==b for a,b in zip(XC,LC))==9
    assert [Z[i] for i,(a,b) in enumerate(zip(XC,LC)) if a!=b]==["子","寅","戌"]
    results={}
    for wname,w in [("XUE_APPROX",XW),("LIUREN_27_INITIAL",LW)]:
        for cname,c in [("XUE_CUSPS",XC),("LIUREN_CUSPS",LC)]:
            C,ws,tri,hit,mae,stemhit=audit(w,c)
            key=wname+"__"+cname
            results[key]={
                "circle":str(C),"width_exact_out_of_12":hit,"width_MAE":str(mae),
                "explicit_half_exact_out_of_6":stemhit,
                "noon_left":str(tri[6][0]),"noon_right":str(tri[6][2]),
                "si_left_right":[str(tri[5][0]),str(tri[5][2])],
                "xu_left_right":[str(tri[10][0]),str(tri[10][2])]}
            assert tri[6][0]==13 and tri[6][2]==8
    assert [results["XUE_APPROX__XUE_CUSPS"][k] for k in
            ("width_exact_out_of_12","width_MAE","explicit_half_exact_out_of_6")]==[1,str(F(19,12)),2]
    assert [results["LIUREN_27_INITIAL__XUE_CUSPS"][k] for k in
            ("width_exact_out_of_12","width_MAE","explicit_half_exact_out_of_6")]==[3,str(F(23,24)),4]
    same_host_gap=F(14)-F(1)
    assert same_host_gap==13
    expected=F(15,2)
    residual=same_host_gap-expected
    assert residual==F(11,2) and same_host_gap-2-expected==F(7,2)
    return {
       "status":"E1_CONDITIONAL_PASS",
       "xingxue_verse_circle":str(sum(XW)),
       "liuren_positive_sum":sum(Lraw.values()),
       "liuren_initial_count":27,
       "liuren_circle":str(sum(LW)),
       "cusp_same_text":9,"cusp_one_mark_diff":["子","寅","戌"],
       "noon_Zhang14_to_Zhang1":str(same_host_gap),
       "noon_claim_per_edge":str(expected),
       "noon_residual":str(residual),
       "noon_min_residual_with_each_endpoint_one_degree_perturbation":str(F(7,2)),
       "model_note":"P294 W=A+B+D is tautological: use source-stated edge constraints, not conservation, for falsification",
       "four_fixed_models":results,
       "S1_original_fine_read":0,"E3_independent_birth":0,
       "E4_full_historical_chart":0,"E5_transmission":"OPEN"}
if __name__=="__main__":
    print(json.dumps(check(),ensure_ascii=False,sort_keys=True,indent=2))
