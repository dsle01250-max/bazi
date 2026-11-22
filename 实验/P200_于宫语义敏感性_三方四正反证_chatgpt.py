#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P200 semantic sensitivity: STRICT vs TRINE vs THREE-FANG-FOUR-ZHENG.
Pure E1 computation on same-source E2 wording; NOT ancient image reading.
Neither expanded relation is asserted to be the historical meaning of 於.
"""
import json
from collections import Counter, defaultdict

ST = "甲乙丙丁戊己庚辛壬癸"
BR = "子丑寅卯辰巳午未申酉戌亥"
NA = ("金","火","木","土","金","火","水","土","金","木",
      "水","土","火","木","水","金","火","木","土","金",
      "火","水","土","金","木","水","土","火","木","水")
FIRST = {"甲":"丙","己":"丙","乙":"戊","庚":"戊","丙":"庚","辛":"庚",
         "丁":"壬","壬":"壬","戊":"甲","癸":"甲"}
NAYIN = {ST[i%10]+BR[i%12]: NA[i//2] for i in range(60)}
MODES = {"strict": {0}, "trine": {0,4,8}, "four": {0,4,6,8}}

def mod(x):
    return x % 12

def branch(x):
    return BR[mod(x)]

def star_index_gold_four(day):
    q = (day + 3) // 4
    complement = q*4 - day
    return mod(2 + q-1 + (complement if complement%2==0 else -complement))

def gold_four(year_stem, m, h):
    M=mod(m+1-h)
    stem=ST[(ST.index(FIRST[year_stem]) + mod(M-2)) % 10]
    return NAYIN[stem+BR[M]]=="金"

def one_case(y,m,h,d,offsets):
    M=mod(m+1-h)
    wife, career=mod(M-2),mod(M-8)
    chang,qu=mod(10-h),mod(4+h)
    z=star_index_gold_four(d)
    moon,sun=mod(5-z),mod(z-3)
    connected=lambda star, palace: mod(star-palace) in offsets
    clause1=connected(moon,wife) and connected(chang,wife)
    clause2=connected(sun,career) and connected(qu,career)
    tai=mod(4+(m-1)+(d-1))
    eight=mod(10-(m-1)-(d-1))
    return clause1,clause2,tai,eight

def run():
    results={}
    for key, offsets in MODES.items():
        cnt={"gui_gold":0,"gui_clause1":0,"gui_clause2":0,"gui_both":0,
             "all_year_both":0,"yin_stem_both":0}
        by_year={y:0 for y in ST}
        gui=[]
        for y in ST:
            for m in range(1,13):
                for h in range(12):
                    if not gold_four(y,m,h):
                        continue
                    for d in range(1,31):
                        a,b,tai,eight=one_case(y,m,h,d,offsets)
                        if y=="癸":
                            cnt["gui_gold"]+=1
                            cnt["gui_clause1"]+=int(a)
                            cnt["gui_clause2"]+=int(b)
                        if a and b:
                            cnt["all_year_both"]+=1
                            by_year[y]+=1
                            cnt["yin_stem_both"]+=int(y in "乙丁己辛癸")
                            if y=="癸":
                                cnt["gui_both"]+=1
                                gui.append({"m":m,"h":BR[h],"d":d,"三台":BR[tai],"八座":BR[eight]})
        aliases=defaultdict(list)
        for row in gui: aliases[row["三台"]].append({"month":row["m"],"hour":row["h"],"day":row["d"]})
        results[key]={
            "counts":cnt,"year_counts":by_year,
            "gui_months":sorted({r["m"] for r in gui}),
            "gui_hours":sorted({r["h"] for r in gui}),
            "distinct_santai_classes":len(aliases),
            "max_candidates_per_santai":max(map(len,aliases.values())),
            "santai_mao_aliases":aliases["卯"],
            "santai_chou_aliases":aliases["丑"],
            "santai_chen_aliases":aliases["辰"],
            "gui_days":dict(sorted(Counter(r["d"] for r in gui).items())),
        }
    assert {k: results[k]["counts"]["gui_both"] for k in MODES} == {
        "strict":3,"trine":24,"four":48}
    assert {k: results[k]["counts"]["all_year_both"] for k in MODES} == {
        "strict":10,"trine":270,"four":460}
    assert results["strict"]["counts"]["gui_gold"]==720
    assert results["strict"]["santai_mao_aliases"]==[
        {"month":11,"hour":"子","day":14}]
    assert results["trine"]["santai_mao_aliases"]==[
        {"month":7,"hour":"申","day":30},
        {"month":11,"hour":"子","day":14}]
    assert results["four"]["santai_mao_aliases"]==[
        {"month":5,"hour":"午","day":8},
        {"month":7,"hour":"申","day":30},
        {"month":11,"hour":"子","day":14}]
    for m in range(1,13):
        for d in range(1,31):
            tai=mod(4+m-1+d-1)
            eight=mod(10-(m-1)-(d-1))
            assert mod(tai+eight)==2
    return {
        "stage":"P200","evidence":"E1 synthetic; hypothesis-class negative control",
        "interpretations":{
            "strict":"same palace only; {0}",
            "trine":"same palace plus ±4; {0,4,8}",
            "four":"same palace plus ±4 and opposition; {0,4,6,8}"
        },
        "not_historical_word_meaning_claim":True,
        "results":results,
        "limitations":"nonleap operational months; lunar day 1..30 synthetic; no S1 star positions or E3 biography",
        "image_newly_read":False,
        "historical_external_birth_record":False,
        "remote_ci_run":False
    }

if __name__ == "__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
