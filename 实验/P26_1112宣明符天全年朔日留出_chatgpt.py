#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P26: preregistered 1112 Xuanming vs reconstructed Futian month-start test."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

BASE=Path(__file__).resolve().parent

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,BASE/path)
    if not spec or not spec.loader:
        raise RuntimeError(path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

X=load("p26_j126","历推J126_1942小余双样与四大反事实固定模型_chatgpt.py")
FUT=load("p26_j127","历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py")

STEMS=list("甲乙丙丁戊己庚辛壬癸")
BRANCHES=list("子丑寅卯辰巳午未申酉戌亥")
SEX=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
LIMIT=F(3,4)

def xuan_start(year,k):
    r=X.raw_moon(year,k)
    j=r["jd"] + int(r["fraction"]>=LIMIT)
    return {
        "k":k,
        "fraction":r["fraction"],
        "start_jd":j,
        "julian":X.jul_date(j),
        "index":(j-X.JIAZI_MOD)%60,
    }

def fut_start(year,k):
    r=FUT.futian(year,k)
    return {
        "k":k,
        "fraction":r["fraction"],
        "raw_index":r["sexagenary_index"],
        "index":r["normal_advance_index"],
        "solar_term":r["solar_term"],
    }

def run():
    months=[]
    for m in range(1,13):
        x=xuan_start(1112,m+1)
        f=fut_start(1112,m-1)
        months.append({
            "month":m,
            "xuan_julian_start":x["julian"],
            "xuan_index":x["index"],
            "xuan_ganzhi":SEX[x["index"]],
            "xuan_fraction":float(x["fraction"]),
            "futian_index":f["index"],
            "futian_ganzhi":SEX[f["index"]],
            "futian_fraction":float(f["fraction"]),
            "same_start_day_index":x["index"]==f["index"],
        })

    x_next=xuan_start(1112,14)
    f_next=fut_start(1112,12)

    x_lengths=[]
    f_lengths=[]
    for i in range(11):
        x_lengths.append((months[i+1]["xuan_index"]-months[i]["xuan_index"])%60)
        f_lengths.append((months[i+1]["futian_index"]-months[i]["futian_index"])%60)
    x_lengths.append((x_next["index"]-months[-1]["xuan_index"])%60)
    f_lengths.append((f_next["index"]-months[-1]["futian_index"])%60)

    target_x=xuan_start(1112,13)
    target_f=fut_start(1112,11)

    assert all(m["same_start_day_index"] for m in months)
    assert x_lengths==f_lengths==[29,30,29,30,29,30,29,30,30,29,30,30]
    assert target_x["julian"]==(1112,12,21)
    assert target_x["index"]==target_f["index"]==20
    assert SEX[20]=="甲申"
    assert x_next["index"]==f_next["index"]==50
    assert SEX[50]=="甲寅"

    x_margin=(target_x["fraction"]-LIMIT)*1440
    f_margin=(target_f["fraction"]-LIMIT)*1440
    diff=(target_f["fraction"]-target_x["fraction"])*1440

    assert abs(float(target_x["fraction"])-0.21250513779623526)<1e-12
    assert abs(float(target_f["fraction"])-0.29546882)<1e-12
    assert abs(float(x_margin)-(-773.9926015734212))<1e-9
    assert abs(float(f_margin)-(-654.5248992))<1e-9
    assert abs(float(diff)-119.46770237342122)<1e-9

    day25=(20+24)%60
    day26=(20+25)%60
    assert SEX[day25]=="戊申"
    assert SEX[day26]=="己酉"

    return {
        "experiment":"P26",
        "year":1112,
        "all_12_month_starts_same":True,
        "month_start_indices":[m["xuan_index"] for m in months],
        "month_lengths":x_lengths,
        "target_month":{
            "label":"天永三年十二月",
            "xuanming":{
                "julian_start":target_x["julian"],
                "ganzhi":SEX[target_x["index"]],
                "fraction":float(target_x["fraction"]),
                "minutes_to_18h_limit":float(x_margin),
            },
            "reconstructed_futian":{
                "ganzhi":SEX[target_f["index"]],
                "fraction":float(target_f["fraction"]),
                "minutes_to_18h_limit":float(f_margin),
            },
            "true_fraction_difference_minutes":float(diff),
            "month_length_days":30,
            "day25":SEX[day25],
            "day26":SEX[day26],
        },
        "decision":{
            "H2A_published_reconstructed_Futian_vs_Xuanming":"REFUTED_FOR_1112",
            "H1_dual_day_boundary":"STRENGTHENED_BY_COMPETITOR_FAILURE",
            "H2B_unknown_alternate_Futian_branch":"OPEN_WITHOUT_1113_SPECIFIC_EVIDENCE",
            "H3_copy_error":"OPEN",
            "P22_plus7":"RETRACTED",
        },
        "limits":[
            "J126 is not the fully recovered ancient 53-day lunar algorithm",
            "J127 lunar table is a scholarly reconstruction, not a uniquely preserved Sukuyodo table",
            "No claim that the horoscope author explicitly described the dual-boundary rule",
            "This is E1 on frozen E2 reconstruction, not E5 transmission proof"
        ]
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
