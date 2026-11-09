#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推136L探索性附测：1103年“18:00后次日初一”可全拟合，
但冻结18:00后，1102年闰六月序列立即出现反例。
注意：1103规则在本年观察后提出，1102年是负控；两年的史历始终是后出朔闰整理表，
不是宋官员逐次颁历的原刻或历局观测。现代真朔来自NASA 1101-1200 phases。
"""
from fractions import Fraction as F
D=F(11435,100)*4 # 汴京东经114.35°, 地方平太阳时分钟偏移
def jdn(y,m,d):
    a=(14-m)//12; Y=y+4800-a;M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
# lunar month, UT Julian date+clock, recorded historical month-first Julian date.
DATA_1103=[
 ("正",(1103,2,8,19,21),(1103,2,9)),
 ("二",(1103,3,10,5,10),(1103,3,10)),
 ("三",(1103,4,8,15,8),(1103,4,9)),
 ("四",(1103,5,8,1,39),(1103,5,8)),
 ("五",(1103,6,6,13,14),(1103,6,7)),
 ("六",(1103,7,6,2,24),(1103,7,6)),
 ("七",(1103,8,4,17,26),(1103,8,5)),
 ("八",(1103,9,3,10,4),(1103,9,3)),
 ("九",(1103,10,3,3,17),(1103,10,3)),
 ("十",(1103,11,1,19,49),(1103,11,2)),
 ("十一",(1103,12,1,10,45),(1103,12,2)),
 ("十二",(1103,12,30,23,52),(1103,12,31)),
]
DATA_1102=[
 ("正",(1102,1,20,17,45),(1102,1,21)),
 ("二",(1102,2,19,4,49),(1102,2,19)),
 ("三",(1102,3,20,16,43),(1102,3,21)),
 ("四",(1102,4,19,5,44),(1102,4,19)),
 ("五",(1102,5,18,19,46),(1102,5,19)),
 ("六",(1102,6,17,10,30),(1102,6,18)),
 ("闰六",(1102,7,17,1,37),(1102,7,17)),
 ("七",(1102,8,15,16,47),(1102,8,16)),
 ("八",(1102,9,14,7,40),(1102,9,14)),
 ("九",(1102,10,13,21,49),(1102,10,14)),
 ("十",(1102,11,12,10,51),(1102,11,12)),
 ("十一",(1102,12,11,22,36),(1102,12,12)),
 ("十二",(1103,1,10,9,18),(1103,1,10)),
]

def state(row):
    name,(y,m,d,h,mi),hist=row
    local=F(h*60+mi)+D
    conjunction=jdn(y,m,d)+int(local//1440)
    historical=jdn(*hist)
    # only 0/1 mismatches allowed: directly same civil date vs next civil date.
    decision=historical-conjunction
    assert decision in (0,1),(name,decision)
    return decision,local%1440,conjunction,historical

def report(rows):
    for name,*_ in rows:
        decision,minute,conj,hist=state((name,*_[0:]))
        print(name,"local",float(minute/60),
              "historical_is_one_day_later",decision,
              "midnight_error",conj-hist,
              "18:00_policy_error",conj+int(minute>=1080)-hist)

def run():
    # The historic dates in DATA_1102/1103 are a secondary historical reconstruction,
    # independently compared against NASA phases, not an astrological prediction.
    assert len(DATA_1103)==12 and len(DATA_1102)==13
    a=[state(r) for r in DATA_1103]
    b=[state(r) for r in DATA_1102]
    # 1103 seen first: choose a cutoff only AFTER observing that year's values.
    max_stay=max(local for decision,local,_,_ in a if decision==0)
    min_shift=min(local for decision,local,_,_ in a if decision==1)
    assert (max_stay,min_shift)==(F(5307,5),F(5512,5))
    assert max_stay<F(1080)<=min_shift
    assert all(conj+int(local>=1080)==hist for dec,local,conj,hist in a)
    print("1103 fitted threshold interval (min):",str(max_stay),str(min_shift))
    print("1103 fit: midnight",sum(conj==hist for _,_,conj,hist in a),"/12;",
          "fixed 18:00",sum(conj+int(local>=1080)==hist for _,local,conj,hist in a),"/12")
    # 1102 held out after 18:00 already chosen: explicitly contradicts a universal cutoff.
    max_stay_1102=max(local for dec,local,_,_ in b if dec==0)
    min_shift_1102=min(local for dec,local,_,_ in b if dec==1)
    assert (max_stay_1102,min_shift_1102)==(F(5542,5),F(5437,5))
    assert max_stay_1102>min_shift_1102
    wrong=[(row[0],float(state(row)[1]/60)) for row in DATA_1102
           if state(row)[2]+int(state(row)[1]>=1080)!=state(row)[3]]
    assert wrong==[("十",float(F(5542,5)/60))],wrong
    print("1102 18:00 cutoff fails:",wrong,
          "since historical June next-day at 18:07:24 but November same-day at 18:28:24")
    print("1102 fit: midnight",sum(c==h for _,_,c,h in b),"/13;",
          "frozen 18:00",sum(c+int(t>=1080)==h for _,t,c,h in b),"/13")
    print("PASS: post-hoc single-year dusk fit REFUTED by frozen 1102-year control.")
    print("CAVEAT: modern phase model and reconstructed history calendar; cannot prove "
          "historical day-boundary convention or accuracy of unpreserved Guantian alg.")
if __name__=="__main__":run()
