#!/usr/bin/env python3
"""P205. Only E1 formal math; Korean original glyph variants are UNVERIFIED."""
import json
from collections import Counter
STEM="甲乙丙丁戊己庚辛壬癸"
BR="子丑寅卯辰巳午未申酉戌亥"
TIGER=(2,4,6,8,0,2,4,6,8,0)
NAYIN_ELEMENT=tuple("金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水")
BUREAU={"水":2,"木":3,"金":4,"土":5,"火":6}
def cyc(stem,branch):
    i,j=STEM.index(stem),BR.index(branch)
    hit=[n for n in range(60) if n%10==i and n%12==j]
    if len(hit)!=1:raise AssertionError("illegal Ganzhi")
    return hit[0]
def stars(year_stem,month,hour,day):
    assert year_stem in STEM and 1<=month<=12 and 0<=hour<12 and 1<=day<=30
    M=(month+1-hour)%12
    palace_stem=STEM[(TIGER[STEM.index(year_stem)]+((M-2)%12))%10]
    ju=BUREAU[NAYIN_ELEMENT[cyc(palace_stem,BR[M])//2]]
    q=(day+ju-1)//ju
    borrow=q*ju-day
    purple=(1+q+(borrow if borrow%2==0 else -borrow))%12
    fu=(4-purple)%12
    zuo=(month+3)%12
    return {"ming":BR[M],"ju":ju,"ziwei":BR[purple],"tianfu":BR[fu],"zuofu":BR[zuo]}
def evaluate():
    masks=Counter()
    for year in range(60):
        g,z=STEM[year%10],BR[year%12]
        masks[(g in "丙丁",z in "巳酉丑",g=="壬")]+=1
    pair_hk=sum(n for (q,f,k),n in masks.items() if q or k)
    all_three=sum(n for (q,f,k),n in masks.items() if q or f or k)
    both=sum(n for (q,f,k),n in masks.items() if q and f)
    assert (pair_hk,all_three,both)==(18,30,3)
    assert set(("卯","戌"))==set(("戌","卯"))
    assert ("卯","戌")!=("戌","卯")
    assert {"亥","戌"}!={"亥","酉"}
    count=Counter()
    for y in range(60):
        if STEM[y%10]!="壬":continue
        for m in range(1,13):
            for h in range(12):
                for d in range(1,31):
                    s=stars("壬",m,h,d)
                    count["same" if s["tianfu"]==s["zuofu"] else "different"]+=1
    assert count=={"same":2160,"different":23760}
    pos=stars("壬",1,0,1)
    neg=stars("壬",1,0,5)
    assert (pos["ju"],pos["ziwei"],pos["tianfu"],pos["zuofu"])==(4,"亥","巳","辰")
    assert (neg["ju"],neg["ziwei"],neg["tianfu"],neg["zuofu"])==(4,"子","辰","辰")
    assert cyc("丁","巳")==53 and cyc("壬","申")==8
    return {"status":"PASS_E1_ONLY",
      "year_cycle":{"n":60,"quyue_or_huake_conditional":pair_hk,"all_three_assuming_firebell_role_order":all_three,"quyue_firebell_overlap":both},
      "year_hour_formal_grid":{"n":720,"quyue_or_huake_conditional":pair_hk*12,"three_including_conditional_firebell":all_three*12},
      "sihua_palace_counts_for_6_ren_years":{"formal_inputs":sum(count.values()),"same_palace":count["same"],"different_palace":count["different"]},
      "canary":{"ren_shen_first_month_first_day_zi":pos,"ren_shen_first_month_fifth_day_zi":neg,
       "ding_si_zi_quyue_set":{"E2":["亥","戌"],"KR_SECONDARY":["亥","酉"]},
       "ding_si_zi_huoling_labeled":{"E2_INFERRED":["卯","戌"],"KR_SECONDARY":["戌","卯"]}},
      "source_gate":{"KR_original_variant_glyphs":"NOT_VERIFIED","Ming_same_locus_original":"NOT_VERIFIED","double_blind_original_reading":"NOT_DONE","E3_real_historical_birth":0},
      "limitations":["E1 conditional math only","The secondary Korean text is not handwritten S1","Fire-bell role order and time direction are not independently fixed","30-day formal enumeration is not an actual lunar month frequency"]}
if __name__=="__main__":
    print(json.dumps(evaluate(),ensure_ascii=False,indent=2))
