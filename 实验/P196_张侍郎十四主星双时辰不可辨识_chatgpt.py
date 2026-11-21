#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P196 synthetic conditional experiment. NO ancient ink is read by this program."""
import json
BR="子丑寅卯辰巳午未申酉戌亥"
ST="甲乙丙丁戊己庚辛壬癸"
PAIR=("金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","金","木","水","土","火","木","水")
FIVE={"甲":"丙","己":"丙","乙":"戊","庚":"戊","丙":"庚","辛":"庚","丁":"壬","壬":"壬","戊":"甲","癸":"甲"}
ELEM={"水":2,"木":3,"金":4,"土":5,"火":6}
NAYIN={ST[i%10]+BR[i%12]:PAIR[i//2] for i in range(60)}

def palaces(month,hour):
    if not (type(month) is int and 1<=month<=12 and hour in BR):
        raise ValueError("non-leap named month 1..12 and legal hour required")
    h=BR.index(hour)
    return BR[(month+1-h)%12],BR[(month+1+h)%12]

def bureau(year_stem,ming):
    stem=ST[(ST.index(FIVE[year_stem])+((BR.index(ming)-2)%12))%10]
    ganzhi=stem+ming
    return ELEM[NAYIN[ganzhi]],ganzhi

def purple(day,k):
    if type(day) is not int or not 1<=day<=30 or k not in (2,3,4,5,6):
        raise ValueError("invalid lunar day/bureau")
    n=(day+k-1)//k
    fill=n*k-day
    return BR[(2+n-1+(fill if fill%2==0 else -fill))%12]

def fourteen(z):
    i=BR.index(z)
    f=(4-i)%12
    north=[("紫微",0),("天机",-1),("太阳",-3),("武曲",-4),("天同",-5),("廉贞",-8)]
    south=[("天府",0),("太阴",1),("贪狼",2),("巨门",3),("天相",4),("天梁",5),("七杀",6),("破军",10)]
    return {**{s:BR[(i+d)%12] for s,d in north},**{s:BR[(f+d)%12] for s,d in south}}

def conditional(year,month,hour,day):
    ming,shen=palaces(month,hour)
    k,gz=bureau(year,ming)
    return {"year_stem":year,"month_name_index":month,"hour":hour,
            "ming":ming,"shen":shen,"ming_ganzhi":gz,"bureau_number":k,
            "hypothetical_day":day,"stars":fourteen(purple(day,k))}

def run():
    assert len(NAYIN)==60
    for gz,e in [("庚戌","金"),("壬子","木"),("丙辰","土"),("戊午","火"),("庚申","木")]:
        assert NAYIN[gz]==e
    assert [purple(1,k) for k in (2,3,4,5,6)]==list("丑辰亥午酉")
    assert [purple(d,4) for d in (3,14,24,27)]==list("丑未未未")
    a=conditional("癸",11,"子",14)
    b=conditional("癸",11,"亥",14)
    assert [(a["ming"],a["shen"],a["ming_ganzhi"],a["bureau_number"]),
            (b["ming"],b["shen"],b["ming_ganzhi"],b["bureau_number"])]==[
             ("子","子","甲子",4),("丑","亥","乙丑",4)]
    expected={"紫微":"未","天机":"午","太阳":"辰","武曲":"卯","天同":"寅","廉贞":"亥",
              "天府":"酉","太阴":"戌","贪狼":"亥","巨门":"子","天相":"丑","天梁":"寅",
              "七杀":"卯","破军":"未"}
    assert a["stars"]==b["stars"]==expected
    assert conditional("癸",10,"子",14)["stars"]["紫微"]=="申"
    allowed=[(m,h) for m in range(1,13) for h in BR if conditional("癸",m,h,14)["bureau_number"]==4]
    assert len(allowed)==24
    same_days=[d for d in range(1,31) if purple(d,4)=="未"]
    assert same_days==[14,24,27]
    assert len(allowed)*len(same_days)==72
    assert all(sum(conditional("癸",m,h,14)["bureau_number"]==4 for h in BR)==2 for m in range(1,13))
    return {"local_tests":"PASS",
            "status":"E1_SYNTHETIC_CONDITIONAL_NOT_ORIGINAL_TEXT_VALIDATION",
            "year_stem":"癸 (only same-source E2 annotation)",
            "old_print_bureau_label":"金四局",
            "n_legal_month_hour_pairs":144,"gold_four_pairs":len(allowed),
            "identical_purple_days_at_gold_four_mansion_wei":same_days,
            "indistinguishable_month_hour_day_triples_given_gui_gold_four_and_all_14_stars":72,
            "candidate_birth_text":"癸巳年十一月十四日子時生 (C2 image reading, NOT certified)",
            "cases":[a,b],
            "main_star_hour_identifiability":"NOT_IDENTIFIABLE",
            "absolute_star_positions_seen_in_original_print":0,
            "historic_birth_e3_confirmed":False}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
