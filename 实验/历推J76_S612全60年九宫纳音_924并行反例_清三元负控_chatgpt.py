#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J76: 978 S.612 sixty-year almanac: raw male/female & nayin elements,
negative controls from contemporaneous 924 and two later dates.
E1 math reproducible; E2 edited transcription; E3 manuscript image NOT autopsied.
Sources: https://www.shidianguji.com/book/S00612/chapter/1m5vbwpcl144b
https://www.shidianguji.com/zh/book/S02404/chapter/1m48mhmurnf9l
https://www.sohu.com/a/882330883_523187
"""
from math import lcm
import json
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
# Age 1..60; from S.612 annotated transcription. Do NOT silently repair 4 outliers.
M=[2,3,4,5,6,7,8,9,1,2,2,4,5,6,7,8,9,1,2,3,4,5,6,7,8,9,1,2,3,5,5,6,7,8,9,1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7]
F=[1,9,8,7,6,5,4,3,2,1,9,8,7,6,5,4,3,2,1,1,8,7,6,5,4,3,2,1,9,7,7,6,5,4,3,2,1,9,8,7,6,5,4,3,2,1,9,8,7,6,5,4,3,2,1,9,8,7,6,5]
# S.612 printed elements, backward from 978 戊寅 to 919 己卯.
E="土 水 水 火 火 金 金 土 土 木 木 火 火 金 金 水 水 木 木 火 火 土 土 水 水 木 木 金 金 土 土 水 水 火 火 金 金 土 土 木 木 火 火 金 金 水 水 木 木 火 火 土 土 木 木 木 木 金 金 土".split()
# Later stable standard of sixty-nayin: 30 consecutive 2-year pairs, first at 甲子.
REF30="金 火 木 土 金 火 水 土 金 木 水 土 火 木 水 金 火 木 土 金 火 水 土 金 木 水 土 火 木 水".split()
def wrap(x): return (x-1)%9+1
def ganzhi(y):
    idx=(y-1984)%60
    return STEMS[idx%10]+BRANCHES[idx%12]
def nayin_ref(y):
    idx=(y-1984)%60
    return REF30[idx//2]
def modeled(y): # 978 age 1 male 2 female 1, continuous integer-cycle candidate
    age=979-y
    return wrap(age+1),wrap(2-age)
def main():
    assert len(M)==len(F)==len(E)==60 and len(REF30)==30
    assert ganzhi(978)=="戊寅" and ganzhi(924)=="甲申" and ganzhi(919)=="己卯"
    outlier_palaces=[]; outlier_nayin=[]
    for age in range(1,61):
        year=979-age; expect_m,expect_f=modeled(year)
        assert (M[age-1],F[age-1]) in [(i,k) for i in range(1,10) for k in range(1,10)]
        bad={}
        if M[age-1]!=expect_m: bad["male"]={"transcript":M[age-1],"model":expect_m}
        if F[age-1]!=expect_f: bad["female"]={"transcript":F[age-1],"model":expect_f}
        if bad: outlier_palaces.append({"age":age,"year":year,"ganzhi":ganzhi(year),**bad})
        if E[age-1]!=nayin_ref(year):
            outlier_nayin.append({"age":age,"year":year,"ganzhi":ganzhi(year),
                                "transcript":E[age-1],"late_standard":nayin_ref(year)})
    assert [(x["age"],x["year"]) for x in outlier_palaces]==[(11,968),(20,959),(30,949)]
    assert sum(len(x)-3 for x in outlier_palaces)==4
    assert 60*2-4==116
    assert [(x["year"],x["ganzhi"]) for x in outlier_nayin]==[(925,"乙酉"),(924,"甲申")]
    assert (M[54],F[54])==(2,1) and ganzhi(924)=="甲申"
    assert modeled(924)==(2,1)
    # Independent 924 contemporaneous S.2404, and later 982 & 986 current-year prefaces.
    other=[(924,"S.2404 contemporary",5,7),
           (982,"S.1473 + S.11427B contemporary",7,5),
           (986,"P.3403 contemporary",3,9)]
    comparisons=[{"year":y,"source":s,"observed":[m,f],
                  "S612_continuous_extrapolation":list(modeled(y)),
                  "matches":(m,f)==modeled(y)} for y,s,m,f in other]
    assert [x["matches"] for x in comparisons]==[False,True,True]
    assert lcm(60,9)==180 # joint calendar YEAR code and yearly palace, if no resets.
    # Late Qing source distinguishes incompatible three-yuan start-year schemes;
    # 964 is 上元甲子 under the 1684-180k reference, 904 prior 下元甲子.
    pre1717={0:(7,5),1:(1,2),2:(4,8)}
    corrected1717={0:(1,5),1:(4,2),2:(7,8)}
    def late_qing_model(y,anchors):
        start=964+60*((y-964)//60)
        yuan=((start-964)//60)%3
        m,f=anchors[yuan]
        k=y-start
        return wrap(m-k),wrap(f+k)
    variants={}
    for name,formula in [("legacy_1717",pre1717),("corrected_1717",corrected1717)]:
        variants[name]=[{"year":y,"pred":list(late_qing_model(y,formula)),
                         "observed":[m,f]} for y,_,m,f in other]
    assert [x["pred"] for x in variants["legacy_1717"]]==[[2,1],[7,5],[3,9]]
    assert [x["pred"] for x in variants["corrected_1717"]]==[[5,1],[1,5],[6,9]]
    # Extracted 978 almanac age-based 九曜 examples: 1/10/19 罗; 2/11/20 土.
    assert all((a-1)%9==0 for a in (1,10,19,28,37,46,55))
    assert all((a-2)%9==0 for a in (2,11,20,29,38,47,56))
    print(json.dumps({"status":"PASS: text preserved, contradictions not repaired",
        "S612_60_ages":60,"S612_palace_fields":120,"matches":116,
        "palace_mismatches":outlier_palaces,
        "S612_nayin_fields":60,"nayin_mismatches":outlier_nayin,
        "different_manuscripts_same_year":comparisons,
        "late_Qing_diagnostic_models":variants,"year_ganzhi_plus_9palace_lcm":180,
        "limits":["E2 scholarly edited text only; original image E3 not inspected",
                  "Late Qing rules cannot be projected as actual Tang-Song usage",
                  "S.612 retrospective 924 contradicts contemporaneous S.2404",
                  "Two 甲申乙酉 木 readings conflict with late 井泉水, not proof of alternate full system",
                  "九曜 age cycle 9 not actual daily nine planets' celestial coordinates",
                  "No direct ancient E4 transmission or global single E5 source inferred"]},
        ensure_ascii=False,indent=2))
if __name__=="__main__": main()
