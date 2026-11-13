#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J87 P.4071 Mars/Fang: lunar vs solar jie vs zhongqi 'seventh month'.
pip install pyswisseph==2.10.3.2
All dates JULIAN, UT; geocentric tropical-of-date Moshier.
Ancient official calendar and actual transmission of month rule NOT recovered.
"""
import json
import swisseph as swe
F=swe.FLG_MOSEPH
def jd(y,m,d,h=0): return swe.julday(y,m,d,h,swe.JUL_CAL)
def lon(t,p):
    values,flags=swe.calc_ut(t,p,F)
    assert flags&F
    return values[0]
def stamp(t):
    y,m,d,h=swe.revjul(t,swe.JUL_CAL)
    return "%04d-%02d-%02d %02d:%02d UT"%(y,m,d,int(h),int((h%1)*60))
def root(fn,a,b):
    fa=fn(a)
    assert fa*fn(b)<0,(fa,fn(b))
    for _ in range(53):
        mid=(a+b)/2
        if fa*fn(mid)<=0: b=mid
        else: a=mid;fa=fn(a)
    return (a+b)/2
def solar(y,target):
    fn=lambda t:(lon(t,swe.SUN)-target+180)%360-180
    a=jd(y,1,1);stop=jd(y+1,1,1)
    while a<stop:
        b=min(stop,a+1)
        if fn(a)*fn(b)<0 and abs(fn(b)-fn(a))<15:
            return root(fn,a,b)
        a=b
    raise AssertionError((y,target))
def inside(a,b,lo,hi):
    t=a+0.5; n=hits=0; values=[]
    while t<b:
        x=lon(t,swe.MARS)
        hits+=lo<=x<hi
        values.append(x)
        t+=1;n+=1
    return {"hits":hits,"samples":n,
            "min_deg":round(min(values),3),"max_deg":round(max(values),3)}
def overlap(a,b,c,d): return max(0,min(b,d)-max(a,c))
def report():
    winter=solar(986,270)
    mars_enter=root(lambda t:lon(t,swe.MARS)-226.23,jd(987,8,25),jd(987,9,24))
    mars_leave=root(lambda t:lon(t,swe.MARS)-231.09,jd(987,9,12),jd(987,10,12))
    intervals={
      "987_lunar7_J86_frozen":(jd(987,7,28),jd(987,8,27)),
      "987_true_jie7":(solar(987,135),solar(987,165)),
      "987_true_zhongqi7":(solar(987,150),solar(987,180)),
      "987_mean_jie7":(winter+15*365.25/24,winter+17*365.25/24),
      "987_mean_zhongqi7":(winter+16*365.25/24,winter+18*365.25/24),
      "988_lunar7_J86_frozen":(jd(988,8,15),jd(988,9,14)),
      "988_true_jie7":(solar(988,135),solar(988,165)),
      "988_true_zhongqi7":(solar(988,150),solar(988,180)),
    }
    rows={}
    for key,(a,b) in intervals.items():
        row={"start":stamp(a),"end":stamp(b),
             "Fang":inside(a,b,226.23,231.09),
             "Scorpio":inside(a,b,210,240)}
        if key.startswith("987"):
            row["Fang_exact_overlap_days"]=round(overlap(a,b,mars_enter,mars_leave),6)
        rows[key]=row
    for k in ("987_lunar7_J86_frozen","987_true_jie7","987_mean_jie7",
              "988_lunar7_J86_frozen","988_true_jie7","988_true_zhongqi7"):
        assert rows[k]["Fang"]["hits"]==0,k
    assert rows["987_true_zhongqi7"]["Fang"]["hits"]==7
    assert rows["987_mean_zhongqi7"]["Fang"]["hits"]==5
    assert abs(rows["987_true_zhongqi7"]["Fang_exact_overlap_days"]-6.842667)<0.00001
    assert abs(rows["987_mean_zhongqi7"]["Fang_exact_overlap_days"]-5.793658)<0.00001
    shift_control={}
    for delta in (-1,0,1):
        entry=root(lambda t:lon(t,swe.MARS)-(226.23+delta),jd(987,8,25),jd(987,9,27))
        leaving=root(lambda t:lon(t,swe.MARS)-(231.09+delta),jd(987,9,12),jd(987,10,14))
        shift_control[str(delta)]={
          k:round(overlap(*intervals[k],entry,leaving),3)
          for k in ("987_true_jie7","987_mean_jie7",
                    "987_true_zhongqi7","987_mean_zhongqi7")}
        assert shift_control[str(delta)]["987_true_jie7"]==0
        assert shift_control[str(delta)]["987_mean_jie7"]==0
        assert shift_control[str(delta)]["987_true_zhongqi7"]>0
        assert shift_control[str(delta)]["987_mean_zhongqi7"]>0
    return {"status":"LOCAL PASS", "swe":swe.version,
      "system":"Moshier geocentric tropical, true jie vs model mean qi",
      "Mars_987_enters_Fang":stamp(mars_enter),
      "Mars_987_exits_Fang":stamp(mars_leave),
      "Fang_2017_interpreted_deg":[226.23,231.09],
      "windows":rows, "Fang_boundaries_shift_control":shift_control,
      "E2_classical_source":"CBETA T21n1308_002 p448b07-c02 month jie QINGMING+10",
      "cautions":["CBETA 7th-month rule not shown to govern P4071",
        "mean 365.25/24 is a sensitivity model, NOT official 987 calendar",
        "no independent DE404 or true historic star distance",
        "E4/E5 historical source attribution OPEN; remoteCI not run"]}
if __name__=="__main__": print(json.dumps(report(),ensure_ascii=False,indent=2))
