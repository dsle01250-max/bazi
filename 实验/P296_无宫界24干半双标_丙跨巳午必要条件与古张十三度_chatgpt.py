#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P296 independently test the cross-cusp Bing stem without a palace-cusp value.
All results CONDITIONAL E1, with online Siku E2 transcriptions, no S1 source audit.
Do NOT treat Shang/Bazi/Western/Indian lineages as historically proven by this.
"""
from fractions import Fraction as F
import json
H="斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 角 亢 氐 房 心 尾 箕".split()
X=list(map(F,[24,7,"11.5",9,16,18,15,"17.5",13,"14.5",11,16,"0.5",9,30,3,14,7,19,19,"18.5",13,9,16,5,5,17,10]))
Lraw=[22,6,10,8,15,17,9,17,11,15,10,15,0,9,30,2,12,5,17,19,17,12,8,15,5,6,17,9]
L=[F(w+int(H[i]!="觜")) for i,w in enumerate(Lraw)]
assert sum(X)==F("367.5") and sum(Lraw)==338 and sum(L)==365
S=list("子丑寅卯辰巳午未申酉戌亥")
# Stems leading into each palace, left/right markers from Xingxue Dacheng j.2
G=list("壬癸艮甲乙巽丙丁坤庚辛乾")
LEFT=list(zip("危 牛 箕 心 亢 軫 張 鬼 井 畢 婁 壁".split(),[6,2,6,0,3,1,1,1,2,0,7,2]))
RIGHT=list(zip("女 斗 尾 氐 軫 翼 柳 井 畢 胃 奎 室".split(),[8,10,9,7,16,4,11,15,13,11,9,4]))
assert len(S)==len(G)==len(LEFT)==len(RIGHT)==12
def partitions(w):
    start={};a=F(0)
    for h,v in zip(H,w):start[h]=a;a+=v
    def pos(point):
        h,k=point
        assert F(0)<=k<=w[H.index(h)],point
        return start[h]+F(k)
    def d(a,b):return (pos(a)-pos(b))%sum(w)
    # Note: direction reverses canonical host order
    cores=[d(LEFT[i],RIGHT[i]) for i in range(12)]
    cross=[d(RIGHT[(i-1)%12],LEFT[i]) for i in range(12)]
    assert min(cores)>0 and min(cross)>0
    assert sum(cores)+sum(cross)==sum(w)
    return cores,cross
def run():
    target=F(8)+F("7.5") # adjacent Si (right edge) + Wu (left edge)
    req_zhang=target-(F(4)-F(1))
    assert target==F("15.5") and req_zhang==F("12.5")
    results={}
    for tag,w in [("X_APPROX",X),("L_27_INITIAL",L)]:
        cores,cross=partitions(w)
        g=cross[6];res=g-target
        assert g==w[H.index("張")]+3
        assert res>F(3)
        # 1 old-degree margin for each of two markers plus 0.5 for each
        # of two textual "前後各" figures => total 3 margin.
        margin=F(3)
        min_abs=max(F(0),res-margin)
        explicit={5:(F(30),F(8)),6:(F(30),F("7.5")),10:(F(32),F(8))}
        central=[{"sign":S[i],"in_text_if_edges":str(width-2*side),
                  "from_markers":str(cores[i]),
                  "difference":str(cores[i]-(width-2*side))}
                 for i,(width,side) in explicit.items()]
        assert [r["difference"] for r in central]==(
            ["2","-4","-1/2"] if tag=="X_APPROX" else ["3","-6","0"])
        results[tag]={
            "circle_old_degree":str(sum(w)),
            "stem_spans":[{"stem":G[i],"old_degree":str(v)}
                          for i,v in enumerate(cross)],
            "branch_core_spans":[{"branch":S[i],"old_degree":str(v)}
                               for i,v in enumerate(cores)],
            "sum_stem":str(sum(cross)),"sum_branch":str(sum(cores)),
            "bing_span_without_cusp":str(g),"required_bing_span":str(target),
            "bing_residual":str(res),"bounded_residual_after_2_marks_plus_2_half_widths":str(min_abs),
            "uniform_scale_for_bing_only":str(target/g),
            "uniform_scale_for_circle_to_365_25":str(F("365.25")/sum(w)),
            "three_explicit_branch_cores":central,
        }
    # Kaiyuan Zhanjing juan 63 "古十三度": a LOCAL counterfactual only.
    # "石氏張六星" may refer to a different distance-star or extent object,
    # so it is NOT plugged into an attested 28-mansion full-circle table.
    ancient_local=F(4)+(F(13)-F(1))
    assert ancient_local==16 and ancient_local-target==F("0.5")
    # Formal necessary and sufficient condition for *one shared cusp*:
    # a+B=c, where a=8 and B=7.5, requires the two marker gap be 15.5.
    return {
        "status":"E1_CONDITIONAL_PYTHON_ASSERTIONS_PASS",
        "source_juan2_segments_same_stem":"巳翼四丙之半 / 午張一丙之半",
        "si_right_claim":"8","wu_left_claim":"15/2",
        "cross_cusp_necessary_gap":str(target),
        "cross_cusp_required_zhang_width":str(req_zhang),
        "kaiyuan_ancient_13_local_counterfactual":{
          "source":"唐開元占經卷063 石氏曰張六星十八度〈古十三度〉",
          "provenance":"E2 candidate; not the established Ming mansion-boundary metric",
          "bing_gap":str(ancient_local),"residual":str(ancient_local-target)},
        "p295_cusp_location_used":False,
        "p294_partition_conservation":"identity_not_historical_validation",
        "variants":results,
        "model_M1_M2_strict_edge":"REJECTED_WITHIN_X_AND_L",
        "model_M3_half_as_other_object":"NOT_IDENTIFIED_NO_GENERATIVE_RULE",
        "model_M4_old_13":"CANDIDATE_NOT_HISTORICALLY_ATTRIBUTED",
        "source_E2":True,"S1_original_double_read":0,
        "E3_independent_birth":0,"E4_full_chart":0,"E5_specific_transmission":"OPEN",
        "remote_CI":"NOT_RUN"
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
