#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P201: textual-pairing variant regression, not an observation of any ancient ink.

V_ZHANG: 月+文昌於妻; 日+文曲於官
V_FU:    月+文曲於妻; 日+文昌於官
Source hypotheses are both same-work E2 textual reports and are NOT interchangeable.
Under STRICT same-palace interpretation and fixed y=癸/bureau=4,
m11-子 vs m5-午 can yield the same core chart but opposite 昌/曲 positions.
"""
import json
ST="甲乙丙丁戊己庚辛壬癸"
BR="子丑寅卯辰巳午未申酉戌亥"
PAIRS=("金","火","木","土","金","火","水","土","金","木","水","土",
       "火","木","水","金","火","木","土","金","火","水","土","金",
       "木","水","土","火","木","水")
FIRST={"甲":"丙","己":"丙","乙":"戊","庚":"戊","丙":"庚","辛":"庚",
       "丁":"壬","壬":"壬","戊":"甲","癸":"甲"}
NA={ST[i%10]+BR[i%12]:PAIRS[i//2] for i in range(60)}
KINDS={"Zhang":("moon","chang","sun","qu"),
       "Fu":("moon","qu","sun","chang")}
SEMANTICS={"strict":{0}, "trine":{0,4,8}, "four":{0,4,6,8}}

def mod(x): return x%12
def label(x): return BR[mod(x)]
def shift(m,h): return (((m-1+6)%12)+1,(h+6)%12)

def model(y,m,h,d):
    if y not in ST or not (1<=m<=12 and 0<=h<12 and 1<=d<=30):
        raise ValueError("Out of candidate domain")
    ming=mod(m+1-h)
    shen=mod(m+1+h)
    stem=ST[(ST.index(FIRST[y])+mod(ming-2))%10]
    gz=stem+label(ming)
    element=NA[gz]
    k={"水":2,"木":3,"金":4,"土":5,"火":6}[element]
    q=(d+k-1)//k
    e=q*k-d
    z=mod(1+q+(e if e%2==0 else -e))
    return {"m":m,"h":h,"d":d,"y":y,"ming":ming,"shen":shen,
            "ganzhi":gz,"element":element,"bureau":k,
            "ziwei":z,"tianfu":mod(4-z),
            "moon":mod(5-z),"sun":mod(z-3),
            "chang":mod(10-h),"qu":mod(4+h),
            "wife":mod(ming-2),"career":mod(ming-8),
            "left":mod(m+3),"right":mod(11-m),
            "santai":mod(m+d+2),"bazuo":mod(12-m-d)}

def meets(row,variant,mode):
    moon_key,left_key,sun_key,right_key=KINDS[variant]
    dist=SEMANTICS[mode]
    belongs=lambda a,b:mod(a-b) in dist
    return (belongs(row[moon_key],row["wife"]) and
            belongs(row[left_key],row["wife"]) and
            belongs(row[sun_key],row["career"]) and
            belongs(row[right_key],row["career"]))

def render(x):
    return {"month":x["m"],"hour":label(x["h"]),"day":x["d"],
            "ming":label(x["ming"]),"shen":label(x["shen"]),
            "ming_ganzhi":x["ganzhi"],"bureau":x["bureau"],
            "ziwei":label(x["ziwei"]),"tianfu":label(x["tianfu"]),
            "wenchang":label(x["chang"]),"wenqu":label(x["qu"]),
            "zuofu":label(x["left"]),"youbi":label(x["right"]),
            "santai":label(x["santai"]),"bazuo":label(x["bazuo"])}

def run():
    for gz,v in {"庚戌":"金","壬子":"木","丙辰":"土","戊午":"火","庚申":"木"}.items():
        assert NA[gz]==v
    results={}
    mapped_strict=0
    core_invariance=0
    for y in ST:
        for m in range(1,13):
            for h in range(12):
                mm,hh=shift(m,h)
                assert shift(mm,hh)==(m,h)
                for d in range(1,31):
                    x=model(y,m,h,d)
                    xx=model(y,mm,hh,d)
                    # Shift is exact for every input, independent of bureau/year/day.
                    assert all(x[v]==xx[v] for v in
                               ("ming","shen","ganzhi","bureau","ziwei","tianfu","moon","sun"))
                    assert all(mod(xx[v]-x[v])==6 for v in
                               ("left","right","santai","bazuo","chang","qu"))
                    core_invariance+=1
                    if x["bureau"]==4 and meets(x,"Zhang","strict"):
                        assert meets(xx,"Fu","strict")
                        assert x["chang"]==xx["qu"] and x["qu"]==xx["chang"]
                        mapped_strict+=1
    assert core_invariance==43200 and mapped_strict==10

    for v in KINDS:
        for rel in SEMANTICS:
            rows=[]
            byyear={y:0 for y in ST}
            for y in ST:
                for m in range(1,13):
                    for h in range(12):
                        for d in range(1,31):
                            x=model(y,m,h,d)
                            if x["bureau"]==4 and meets(x,v,rel):
                                byyear[y]+=1
                                if y=="癸":
                                    rows.append(render(x))
            results[v+"_"+rel]={
                "total_years":sum(byyear.values()),"year_counts":byyear,
                "gui_count":len(rows),"gui_months":sorted(set(r["month"] for r in rows)),
                "gui_hour_branches":sorted(set(r["hour"] for r in rows)),
                "gui_first_cases":rows[:10]}
    assert [results["Zhang_"+s]["gui_count"] for s in SEMANTICS]==[3,24,48]
    assert [results["Fu_"+s]["gui_count"] for s in SEMANTICS]==[3,24,48]
    assert all(results["Zhang_"+s]["year_counts"]==results["Fu_"+s]["year_counts"] for s in SEMANTICS)
    a=results["Zhang_strict"]["gui_first_cases"]
    b=results["Fu_strict"]["gui_first_cases"]
    assert [r["day"] for r in a]==[14,24,27]
    assert [r["day"] for r in b]==[14,24,27]
    assert all(r["month"]==11 and r["hour"]=="子" and r["ming"]=="子" and r["shen"]=="子" for r in a)
    assert all(r["month"]==5 and r["hour"]=="午" and r["ming"]=="子" and r["shen"]=="子" for r in b)
    assert all(r["ziwei"]=="未" and r["tianfu"]=="酉" for r in a+b)
    assert [(r["santai"],r["bazuo"]) for r in a]==[("卯","亥"),("丑","丑"),("辰","戌")]
    assert [(r["santai"],r["bazuo"]) for r in b]==[("酉","巳"),("未","未"),("戌","辰")]
    return {
        "stage":"P201",
        "test":"PASS_SYNTHETIC_E1",
        "domain":core_invariance,
        "two_model_strict_core_bijection_count":mapped_strict,
        "reflection":"T(m,h)=((m+5) mod12)+1,(h+6) mod12; M,S,bureau,14 stars fixed; hour and month stars +6",
        "textual_variants_E2":{
            "Zhang":"太陰文昌於妻宮；太陽文曲於官祿",
            "Fu":"太陰會文曲於妻宮；太陽會文昌於官祿"
        },
        "results":results,
        "S1_original_ink_star_position":0,"E3_independent_birth_data":0,
        "original_image_retrieved_in_this_study":False,
        "note":"Original edition identity and the meaning of 於/會未校；exact paired models are conditional, not observed historical charts."
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
