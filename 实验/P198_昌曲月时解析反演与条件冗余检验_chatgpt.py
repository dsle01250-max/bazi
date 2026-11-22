#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P198 algebraic elimination and dependency audit of the P197 Zhang example.
E1 conditional calculation only; NOT a new facsimile reading or birth certificate.
Uses non-leap operational m=1..12; no assumption that this is a historically
identified month name if intercalary-month handling is unresolved.
"""
import json

ST = "甲乙丙丁戊己庚辛壬癸"
BR = "子丑寅卯辰巳午未申酉戌亥"
PAIRS = ("金","火","木","土","金","火","水","土","金","木",
         "水","土","火","木","水","金","火","木","土","金",
         "火","水","土","金","木","水","土","火","木","水")
FIRST = {"甲":"丙","己":"丙","乙":"戊","庚":"戊","丙":"庚","辛":"庚",
         "丁":"壬","壬":"壬","戊":"甲","癸":"甲"}
NY = {ST[i % 10] + BR[i % 12]: PAIRS[i // 2] for i in range(60)}

def case(y,m,h,d):
    assert y in ST and 1 <= m <= 12 and 0 <= h < 12 and 1 <= d <= 30
    ming = (m+1-h) % 12
    gz = ST[(ST.index(FIRST[y]) + (ming-2)%12) % 10] + BR[ming]
    is_gold = NY[gz] == "金"
    W = (ming-2) % 12
    O = (ming-8) % 12
    C = (10-h) % 12
    Q = (4+h) % 12
    # For gold-four cases, use the same frozen purple operator as P197.
    n, e = divmod(d+3,4)[0], (-d)%4
    z = (2+n-1+(e if e%2==0 else -e)) % 12
    moon = (5-z)%12
    sun = (z-3)%12
    return {"y":y, "m":m, "h":h, "d":d, "ming":BR[ming], "gz":gz,
            "gold":is_gold, "wc":W==C, "oq":O==Q,
            "mw":moon==W, "so":sun==O,
            "z":BR[z], "W":BR[W], "O":BR[O]}

def run():
    assert len(NY)==60
    for k, v in {"庚戌":"金", "壬子":"木", "丙辰":"土", "戊午":"火", "庚申":"木"}.items():
        assert NY[k]==v
    total = 0
    fixed = {"gold":0, "wc":0, "wc_oq":0, "wc_oq_mw":0, "wc_oq_mw_so":0}
    after = []
    year_counts={s:0 for s in ST}
    # Exhaustive proof: relationships hold for ALL 43,200 legal input tuples.
    for y in ST:
        for m in range(1,13):
            for h in range(12):
                for d in range(1,31):
                    x=case(y,m,h,d)
                    total+=1
                    assert x["wc"] == (m==11), (y,m,h,d)
                    assert x["oq"] == ((m-11-2*h)%12==0), (y,m,h,d)
                    assert (x["wc"] and x["oq"]) == (m==11 and h in (0,6))
                    if x["wc"] and x["oq"]:
                        # Under both time/palace relations, 太阴在妻 => 太阳在官,
                        # and conversely, due to Sun+Moon=2 mod12 and W+O=2.
                        assert x["mw"]==x["so"], (y,m,h,d)
                    if y=="癸" and x["gold"]:
                        fixed["gold"]+=1
                        if x["wc"]:
                            fixed["wc"]+=1
                            if x["oq"]:
                                fixed["wc_oq"]+=1
                                if x["mw"]:
                                    fixed["wc_oq_mw"]+=1
                                    if x["so"]:
                                        fixed["wc_oq_mw_so"]+=1
                    if x["gold"] and x["wc"] and x["oq"] and x["mw"] and x["so"]:
                        year_counts[y]+=1
                        after.append({"y":y,"m":m,"hour":BR[h],"day":d,"ming":x["ming"],"ziwei":x["z"]})
    assert total==43200
    assert fixed=={"gold":720,"wc":60,"wc_oq":30,
                   "wc_oq_mw":3,"wc_oq_mw_so":3}, fixed
    assert year_counts=={"甲":0,"乙":0,"丙":2,"丁":0,"戊":3,
                         "己":0,"庚":0,"辛":2,"壬":0,"癸":3},year_counts
    assert [x for x in after if x["y"]=="癸"]==[
        {"y":"癸","m":11,"hour":"子","day":d,"ming":"子","ziwei":"未"}
        for d in (14,24,27)]
    assert case("癸",11,0,14)["gz"]=="甲子"
    assert case("癸",11,6,14)["gz"]=="戊午"
    assert NY["甲子"]=="金" and NY["戊午"]=="火"
    return {
        "stage":"P198",
        "status":"PASS_EXHAUSTIVE_E1_ONLY",
        "tested_tuples":total,
        "algebra":[
            "W=C iff operational month m=11",
            "O=Q iff (m-11-2h) mod 12 = 0",
            "W=C and O=Q iff m=11 and h in {0,6} (子 or 午)",
            "If W=C and O=Q, (Moon=W) iff (Sun=O), not independent star constraints",
        ],
        "fixed_gui_gold_hierarchical_ablation": fixed,
        "all_year_gold_both_clauses":year_counts,
        "gui_gold_candidates_11_zi_wei_wei":[x for x in after if x["y"]=="癸"],
        "source_verification":{
            "S0":"1000px Shuge facsimile known from P195/P196",
            "S1_absolute_main_star_branch_read":False,
            "E2_commentary_interpretation":"both stars located in named relationship palace, assumption",
            "E3_independent_birth_record":False,
            "finer_birth_day_original_ink":None,
            "blind_test":False,
            "high_resolution_image_newly_acquired":False
        },
        "limits":"Operational month m is not automatically a historically fixed calendar-month name; leap rule must be checked."
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
