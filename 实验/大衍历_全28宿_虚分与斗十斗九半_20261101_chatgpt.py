#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理24：冻结上一轮五度限/120模型，补虚宿分再对照开元全28宿。
Python 3 stdlib only; no star catalogs. Outputs ancient-du, not 360-degree units.
Run from repo: python 实验/大衍历_全28宿_虚分与斗十斗九半_20261101_chatgpt.py
"""
import importlib.util
from pathlib import Path

PREVIOUS=Path(__file__).resolve().parent/"大衍历_五度限黄赤差_东七宿7中7_20261101_chatgpt.py"
spec=importlib.util.spec_from_file_location("dayan23",PREVIOUS)
assert spec and spec.loader
old=importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

# Old Tang Book 34 / New Tang Book 28上: 黄道宿度 in starting-order 斗..箕
YELLOW=[23.5,7.5,11.25,10,17.75,17.25,9.75,
        17.5,12.75,14.75,11,16.25,1,9.25,
        30,2.75,14.25,6.75,18.75,19.25,18.75,
        13,9.5,15.75,5,4.75,17,10.25]
assert len(YELLOW)==28 and sum(YELLOW)==365.25
assert old.ORDER[3]=="虚"


def run(winter_dou:float, keep_virtual:bool):
    red=[float(x) for x in old.RED]
    if keep_virtual:
        # 大衍通法3040，周天度365，虚分779太(太=3/4).
        red[3] += (779 + 3/4)/3040
    t=-winter_dou  # Dou0 is before winter Dou9.5/10
    predicted=[]
    for width in red:
        start=old.signed_correction(t)
        end=old.signed_correction(t+width)
        predicted.append(width-(end-start))
        t+=width
    q=[round(x*4)/4 for x in predicted]
    wrong=[(name,y,round(p,6),qv)
           for name,y,p,qv in zip(old.ORDER,YELLOW,predicted,q) if y!=qv]
    mae=sum(abs(p-y) for p,y in zip(predicted,YELLOW))/28
    return predicted,q,wrong,mae


def main():
    assert abs(sum(old.RED) - 365) < 1e-10
    assert abs(old.PERIOD - (365+(779+3/4)/3040)) < 1e-10
    for zero in (10,9.5):
        for virtual in (False,True):
            p,q,wrong,mae=run(zero,virtual)
            print("WINTER_DOU",zero,"KEEP_VIRTUAL",virtual,
                  "MATCH",28-len(wrong),"/28",
                  "MAE",round(mae,7),"SUM_RAW",round(sum(p),9),
                  "SUM_QUARTER",round(sum(q),9),"WRONG",wrong)
            if zero==10 and not virtual:
                assert len(wrong)==2 and {w[0] for w in wrong}=={"虚","娄"}
            if zero==10 and virtual:
                assert len(wrong)==1 and wrong[0][0]=="娄"
                assert abs(wrong[0][2] - 12.87596) < 1e-5
            if zero==9.5 and not virtual:
                assert len(wrong)==1 and wrong[0][0]=="虚"
            if zero==9.5 and virtual:
                assert not wrong and abs(mae - .0574906)<1e-5
                assert abs(sum(p)-old.PERIOD)<1e-9
                assert sum(q)==365.25
                assert max(abs(a-b) for a,b in zip(p,YELLOW))<.125
    print("PASS: ancient red Xu virtual fraction + post-Tang Dou9.5 -> 28/28")
    print("Tang contemporary Dou10 -> 27/28, Lou rounding boundary unresolved")


if __name__=="__main__":
    main()
