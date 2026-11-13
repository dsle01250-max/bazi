#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J75 E1 exact integer test; J75 historical evidence is E2, manuscript E3 OPEN.
Do not conflate the YEAR keyed "六十甲子宫宿法" with a daily 28-xiu operator.
"""
import json
from math import lcm
EPOCH=1961106
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
WEEK="月火水木金土日"
DATA=[
 ("正月",877,1,18,"癸酉","金"),
 ("二月",877,2,17,"癸卯","日"),
 ("闰二月",877,3,19,"癸酉","火"),
 ("三月",877,4,17,"壬寅","水"),
]
def jdn(y,m,d,cal):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    q=d+(153*mm+2)//5+365*yy+yy//4
    if cal=="Julian": return q-32083
    if cal=="Gregorian": return q-yy//100+yy//400-32045
    raise ValueError(cal)
def gz(k):return STEMS[k%10]+BRANCHES[k%12]
def main():
    assert jdn(657,3,20,"Julian")==jdn(657,3,23,"Gregorian")==EPOCH
    arr=[]
    for label,y,m,d,expected_gz,expected_week in DATA:
        jd=jdn(y,m,d,"Julian"); n=jd-EPOCH
        got_gz=gz(55+n); got_week=WEEK[n%7]
        assert (got_gz,got_week)==(expected_gz,expected_week), (label,got_gz,got_week)
        assert jdn(y,m,d,"Gregorian")==jd-4
        arr.append({"lunar_start":label,"julian_date":f"{y}-{m:02}-{d:02}",
                    "jdn":jd,"ganzhi":got_gz,"day_lord":got_week,
                    "n_mod28":n%28})
    assert [arr[i+1]["jdn"]-arr[i]["jdn"] for i in range(3)]==[30,30,29]
    assert arr[2]["jdn"]-arr[0]["jdn"]==60
    assert arr[0]["ganzhi"]==arr[2]["ganzhi"]=="癸酉"
    assert arr[0]["day_lord"]=="金" and arr[2]["day_lord"]=="火"
    assert (arr[2]["n_mod28"]-arr[0]["n_mod28"])%28==60%28==4
    assert lcm(60,7,28)==420
    assert jdn(878,2,6,"Julian")-arr[0]["jdn"]==384
    print(json.dumps({"status":"PASS","source_scope":"YT Liu 877 official calendar month starts; NOT firsthand 877 woodblock inspection",
        "fixed_Jiuzhi_657_epoch":EPOCH,"month_starts":arr,
        "month_lengths":[30,30,29],"same_ganzhi_after_60days":True,
        "weekday_change_mod7":60%7,"continuous_28_xiu_change_mod28":60%28,
        "joint_daily_period":420,
        "historical_constraints":["877 六十甲子宫宿法 is a YEAR table, not established daily 28-xiu",
        "28-xiu absolute phase not supplied; only relative displacement tested",
        "877 printed mispositioned 蜜日 concrete dates remain unverified",
        "Proleptic Gregorian and Julian labels are kept separate",
        "Calendar month starts taken from modern reconstructed table, not independent manuscript dates",
        "No historical transmission claim can follow solely from modular agreement"]},
        ensure_ascii=False,indent=2))
if __name__=="__main__":main()
