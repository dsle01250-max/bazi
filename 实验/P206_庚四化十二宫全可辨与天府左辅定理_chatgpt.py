#!/usr/bin/env python3
"""P206: conditional ASTROLOGY-ALGORITHM math ONLY, NOT primary manuscript authentication."""
import json
from collections import Counter
STEM="甲乙丙丁戊己庚辛壬癸"
BR="子丑寅卯辰巳午未申酉戌亥"
NA=tuple("金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水")
assert len(NA)==30
TIGER=(2,4,6,8,0,2,4,6,8,0)
JU={"水":2,"木":3,"金":4,"土":5,"火":6}
def mod(a): return a%12
def pair_index(st,br):
    i,j=STEM.index(st),BR.index(br)
    h=[n for n in range(60) if n%10==i and n%12==j]
    if len(h)!=1: raise ValueError("illegal stem-branch pair")
    return h[0]//2
def bureau_for(g,M):
    ps=STEM[(TIGER[STEM.index(g)]+mod(M-2))%10]
    return JU[NA[pair_index(ps,BR[M])]]
def tianfu_from_M_d(g,M,d):
    j=bureau_for(g,M)
    q=(d+j-1)//j
    b=q*j-d
    z=mod(1+q+(b if b%2==0 else -b))
    return mod(4-z)
def main():
    collisions=Counter()
    per_month_ren=Counter()
    for g in STEM:
        for d in range(1,31):
            seen=[]
            for m in range(1,13):
                for h in range(12):
                    M=mod(m+1-h)
                    F=tianfu_from_M_d(g,M,d)
                    L=mod(m+3)
                    if F==L:
                        seen.append((m,h))
                        per_month_ren[m]+=g=="壬"
            assert len(seen)==12,(g,d,seen)
            for M in range(12):
                F=tianfu_from_M_d(g,M,d)
                unique_m=mod(F-3)
                unique_m=unique_m if unique_m!=0 else 12
                unique_h=mod(unique_m+1-M)
                assert (unique_m,unique_h) in seen
            collisions["panels"]+=1
            collisions["hits"]+=len(seen)
            collisions["formal_inputs"]+=144
    assert collisions=={"panels":300,"hits":3600,"formal_inputs":43200}
    assert sorted(per_month_ren.items())==[(1,16),(2,24),(3,20),(4,22),(5,26),(6,32),(7,40),(8,38),(9,42),(10,36),(11,36),(12,28)]
    geng=[]
    for z in range(12):
        moon=mod(5-z)
        tong=mod(z-5)
        xiang=mod(8-z)
        geng.append({"ziwei":BR[z],"three_vol_ke":BR[moon],"seven_vol_ke":BR[tong],"three_vol_ji":BR[tong],"seven_vol_ji":BR[xiang],"ke_same":moon==tong,"ji_same":tong==xiang})
    ke_same=[x["ziwei"] for x in geng if x["ke_same"]]
    ji_same=[x["ziwei"] for x in geng if x["ji_same"]]
    assert ke_same==["巳","亥"] and ji_same==[]
    assert geng[0]["three_vol_ke"]=="巳" and geng[0]["seven_vol_ji"]=="申"
    assert geng[5]["three_vol_ke"]==geng[5]["seven_vol_ke"]=="子" and geng[5]["seven_vol_ji"]=="卯"
    return {"status":"PASS_E1_ONLY","all_year_stem_day_panels":collisions["panels"],"formal_inputs":collisions["formal_inputs"],
        "fu_zuofu_same_palace":collisions["hits"],"exact_rate":"1/12","ren_month_collision_distribution":dict(sorted(per_month_ren.items())),
        "geng_glyphs_unverified":{"ziwei12_palaces":geng,"ke_equal_purple_positions":ke_same,"ji_equal_purple_positions":ji_same},
        "gates":{"Korean_P9_qy_huoling_original":"UNREAD","Korean_P10_Ren_HuaKe":"UNREAD",
                 "Ming_same_locus_original":"UNREAD","three_vol_original":"UNKNOWN","E3_real_history":0}}
if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
