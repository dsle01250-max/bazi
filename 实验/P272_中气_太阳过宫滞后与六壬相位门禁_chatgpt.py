#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P272 E1: true tropical Zhongqi vs conditional textual day-lag and Liu-ren phases.
P272 historical source transcriptions (E2, NOT original S1):
https://zh.wikisource.org/wiki/夢溪筆談/卷07  (He Shen vs Sun palace)
https://zh.wikisource.org/wiki/六壬指南/1    (12 Yuejiang names)
https://zh.wikisource.org/wiki/三命通會_(四庫全書本)/卷02  (post-Zhongqi delays)
Days are *conditionally* 24h lengths after true astronomical Zhongqi; historical
'after N days' inclusive/civil-clock ambiguity remains OPEN. This file does NOT
pretend 2026 is an ancient chart or locate old unequal stars' actual 2026 longitude.
"""
import csv, math, statistics
from datetime import datetime,timedelta,timezone
from pathlib import Path
import swisseph as swe
assert swe.version=="2.10.03"
UTC=timezone.utc
TERMS=["雨水","春分","谷雨","小满","夏至","大暑","处暑","秋分","霜降","小雪","冬至","大寒"]
DELAYS=[2,2,5,6,5,4,5,8,9,7,4,6]
def jd(t):
    return swe.julday(t.year,t.month,t.day,t.hour+t.minute/60+t.second/3600+
                      t.microsecond/3.6e9,swe.GREG_CAL)
def sun(t):return swe.calc_ut(jd(t),swe.SUN,swe.FLG_MOSEPH)[0][0]
def signed(v):return (v+180)%360-180
def cross(target,guess):
    lo=guess-timedelta(days=6);hi=guess+timedelta(days=6)
    assert signed(sun(lo)-target)<0<signed(sun(hi)-target)
    for _ in range(46):
        mid=lo+(hi-lo)/2
        if signed(sun(mid)-target)>=0:hi=mid
        else:lo=mid
    return lo+(hi-lo)/2
def yuan_next(s):return 1+int(((s-300)%360)//30)
def month_jie(s):return 1+int(((s-315)%360)//30)
def G_middle(s):return (1-yuan_next(s))%12
def Z(m,h):return (4-m-h)%12
def T(g,h):return (g-h)%12
def main(outfile=None):
    rows=[];phase_count=0
    start=datetime(2026,2,19,12,tzinfo=UTC)
    for i,(name,lag) in enumerate(zip(TERMS,DELAYS)):
        threshold=(330+30*i)%360
        z=cross(threshold,start+timedelta(days=30.44*i))
        jie=cross((threshold-15)%360,z-timedelta(days=15))
        dang=(sun(z+timedelta(days=lag))-threshold)%360
        after_gap_days=(z-jie).total_seconds()/86400
        new_m=((i+1)%12)+1
        new_g=(1-new_m)%12
        old_g=(new_g+1)%12
        for stage,t in (("before_z",z-timedelta(hours=1)),
                        ("within_text_delay",z+timedelta(hours=1)),
                        ("after_text_delay",z+timedelta(days=lag,hours=1))):
            this_m=yuan_next(sun(t))
            g_mid=G_middle(sun(t))
            g_delayed=old_g if stage!="after_text_delay" else new_g
            assert g_mid==(old_g if stage=="before_z" else new_g)
            for h in range(12):
                assert (Z(this_m,h)-T(g_mid,h))%12==3
                assert (Z(this_m,h)-T(g_delayed,h))%12==(2 if stage=="within_text_delay" else 3)
                phase_count+=1
        rows.append(dict(month=i+1,term=name,lambda_term=threshold,
            text_delay_d=lag,term_utc=z.isoformat(timespec="seconds"),
            conditional_later_deg=round(dang,6),
            jie_to_zhong_days=round(after_gap_days,6),
            G_after_z=new_g,G_before_z=old_g,
            Yuan_month_after_z=new_m))
    assert len(rows)==12 and phase_count==432
    angles=[r["conditional_later_deg"] for r in rows]
    rmse=statistics.pstdev(angles)
    assert 1.98<min(angles)<2.02 and 8.9<max(angles)<9.1 and rmse>2.
    assert all((r['G_after_z']+r['Yuan_month_after_z'])%12==1 for r in rows)
    if outfile:
        with open(outfile,"w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n")
            w.writeheader();w.writerows(rows)
    print("P272_ZHONGQI",len(rows),"MOSEPH",swe.version,
          "12_text_delay_24h_conditional")
    print("LAG_DAYS",DELAYS)
    print("SUN_ANGLE_AFTER_LAG_MIN_MAX_MEAN_STD",
          min(angles),max(angles),statistics.mean(angles),rmse)
    print("JIE_TO_ZHONG_DAYS_RANGE",
          min(r['jie_to_zhong_days'] for r in rows),
          max(r['jie_to_zhong_days'] for r in rows))
    print("YUAN_MONTH_PLUS_LIUREN_G=1 mod12, 12/12")
    print("PHASE_CONTROL",phase_count,"of",phase_count,
          "if Zhong switch offset3; if post-Zhong old Sun label offset2 until delayed")
    print("SHEN_KUO 3 cited lags 1/4/5 days vs SanMing 2/2/5: distinct epochs and labels")
    print("NOT historical ingress times; no S1, E3, E4, E5 proof")
    return rows
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--csv",type=Path)
    main(p.parse_args().csv)
