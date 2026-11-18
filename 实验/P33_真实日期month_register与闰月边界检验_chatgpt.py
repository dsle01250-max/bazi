#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P33: bind the P32 month-hour selector kernels back to real dates.

Modern control only:
- Gregorian 2024-2042, UTC+8 (Hong Kong/China civil zone)
- Swiss Ephemeris Moshier Sun/Moon
- modern astronomical Chinese lunar month construction
- daily comparison at 12:00 local, plus exact boundary probes

This does NOT project modern dingqi/new-moon conventions into premodern charts.
It tests how different month-register front ends feed the already-proven P32
C12 selector kernels.

P32:
  Bazi minggong B = 4 - m_B - h
  Ziwei shengong ZS = 1 + m_Z + h

Therefore:
  residual R = B + ZS - 5 = m_Z - m_B  (mod 12)

If the real-date reflection fails, the failure must be in month-register binding,
not in the shared m+h selector kernel.
"""
from __future__ import annotations

import bisect
import collections
import datetime as dt
import json
import unittest

import swisseph as swe

F=swe.FLG_MOSEPH
TZ_HOURS=8.0

def jd_greg(y:int,m:int,d:int,h:float=0.0)->float:
    return swe.julday(y,m,d,h,swe.GREG_CAL)

def rev_greg(jd:float):
    return swe.revjul(jd,swe.GREG_CAL)

def sun_lon(jd:float)->float:
    return swe.calc_ut(jd,swe.SUN,F)[0][0]%360

def moon_lon(jd:float)->float:
    return swe.calc_ut(jd,swe.MOON,F)[0][0]%360

def phase_signed(jd:float)->float:
    return ((moon_lon(jd)-sun_lon(jd)+180)%360)-180

def new_moons(jd0:float,jd1:float,step:float=0.5):
    out=[]
    x=jd0
    prev=phase_signed(x)
    while x<jd1:
        y=min(x+step,jd1)
        cur=phase_signed(y)
        if prev<0<=cur and abs(prev-cur)<100:
            lo,hi=x,y
            for _ in range(55):
                mid=(lo+hi)/2
                if phase_signed(mid)<0:
                    lo=mid
                else:
                    hi=mid
            out.append((lo+hi)/2)
        x=y
        prev=cur
    return out

def solcross(target:float,start_jd:float)->float:
    return swe.solcross_ut(target,start_jd,F)

def zhongqi_events(jd0:float,jd1:float):
    out=[]
    y0=rev_greg(jd0)[0]-1
    y1=rev_greg(jd1)[0]+1
    for y in range(y0,y1+1):
        for target in range(0,360,30):
            j=solcross(target,jd_greg(y,1,1))
            if jd0<=j<jd1 and rev_greg(j)[0]==y:
                out.append((j,target))
    return sorted(out)

def local_date_from_jd(jd:float)->dt.date:
    y,m,d,_=rev_greg(jd+TZ_HOURS/24)
    return dt.date(y,m,d)

def local_datetime_to_jd(x:dt.datetime)->float:
    tz=dt.timezone(dt.timedelta(hours=TZ_HOURS))
    if x.tzinfo is None:
        x=x.replace(tzinfo=tz)
    u=x.astimezone(dt.timezone.utc)
    hour=u.hour+u.minute/60+u.second/3600+u.microsecond/3.6e9
    return jd_greg(u.year,u.month,u.day,hour)

def format_local(jd:float)->str:
    y,m,d,h=rev_greg(jd+TZ_HOURS/24)
    sec=round(h*3600)
    hh=sec//3600
    mm=(sec//60)%60
    ss=sec%60
    return f"{y:04d}-{m:02d}-{d:02d} {hh:02d}:{mm:02d}:{ss:02d}+08"

JD0=jd_greg(2022,1,1)
JD1=jd_greg(2045,1,1)
NEW_MOONS=new_moons(JD0,JD1)
ZHONGQI=zhongqi_events(JD0,JD1)

def nm_index(jd:float)->int:
    return bisect.bisect_right(NEW_MOONS,jd)-1

def cycle_labels(solstice_year:int):
    ws1=solcross(270,jd_greg(solstice_year,12,15))
    ws2=solcross(270,jd_greg(solstice_year+1,12,15))
    i0=nm_index(ws1)
    i1=nm_index(ws2)
    month_count=i1-i0
    month_num=11
    leap_used=False
    out=[]
    for i in range(i0,i1):
        start,end=NEW_MOONS[i],NEW_MOONS[i+1]
        has_zhongqi=any(start<=j<end for j,_ in ZHONGQI)
        if i==i0:
            month=11
            leap=False
        elif month_count==13 and not has_zhongqi and not leap_used:
            month=month_num
            leap=True
            leap_used=True
        else:
            month_num=1 if month_num==12 else month_num+1
            month=month_num
            leap=False
        out.append({
            "start":start,
            "end":end,
            "start_date":local_date_from_jd(start),
            "end_date":local_date_from_jd(end),
            "month":month,
            "leap":leap,
            "has_zhongqi":has_zhongqi,
        })
    return out

def build_lunar_labels():
    merged={}
    for y in range(2022,2044):
        for row in cycle_labels(y):
            merged[round(row["start"],9)]=row
    return sorted(merged.values(),key=lambda x:x["start"])

LUNAR_LABELS=build_lunar_labels()
LUNAR_STARTS=[x["start_date"] for x in LUNAR_LABELS]

def lunar_label(d:dt.date):
    i=bisect.bisect_right(LUNAR_STARTS,d)-1
    if i<0:
        raise ValueError(d)
    x=LUNAR_LABELS[i]
    if not (x["start_date"]<=d<x["end_date"]):
        raise ValueError(d)
    return x

def zhongqi_target_for_lunar_month(month:int)->int:
    # 正月雨水330, 二月春分0, ... 十二月大寒300
    return int((330+30*(month-1))%360)

def own_zhongqi(label):
    target=zhongqi_target_for_lunar_month(label["month"])
    hits=[j for j,t in ZHONGQI if t==target and label["start"]<=j<label["end"]]
    return hits[0] if len(hits)==1 else None

def ziwei_month_register(d:dt.date)->int:
    """Received Ziwei leap rule: a leap month is treated as the next month."""
    x=lunar_label(d)
    return x["month"]%12+1 if x["leap"] else x["month"]

def literal_lunar_month_candidate(d:dt.date)->int:
    """Control only: literal civil lunar month number; leap month repeats number."""
    return lunar_label(d)["month"]

def bazi_jie_month(jd:float)->int:
    """Modern dingqi normalization: 315° Lichun begins month index 1."""
    return int(((sun_lon(jd)-315)%360)//30)+1

def mingli_tanyuan_zhongqi_month(d:dt.date,jd:float):
    """Source-specific candidate from 命理探原:
    start with the civil lunar birth month; after its zhongqi use next month.
    Leap-month handling is not stated in the inspected passage, so return None.
    """
    x=lunar_label(d)
    if x["leap"]:
        return None
    zq=own_zhongqi(x)
    if zq is None:
        return None
    return x["month"]%12+1 if jd>=zq else x["month"]

def local_noon_jd(d:dt.date)->float:
    return local_datetime_to_jd(dt.datetime(d.year,d.month,d.day,12,0,0))

def bazi_minggong(month:int,hour_index:int)->int:
    return (4-month-hour_index)%12

def ziwei_shengong(month:int,hour_index:int)->int:
    return (month+1+hour_index)%12

def residual(month_b:int,month_z:int,hour_index:int)->int:
    b=bazi_minggong(month_b,hour_index)
    zs=ziwei_shengong(month_z,hour_index)
    return (b+zs-5)%12

def state_at(local_dt:dt.datetime):
    d=local_dt.date()
    jd=local_datetime_to_jd(local_dt)
    z=ziwei_month_register(d)
    literal=literal_lunar_month_candidate(d)
    jie=bazi_jie_month(jd)
    qi=mingli_tanyuan_zhongqi_month(d,jd)
    return {
        "local":local_dt.isoformat(),
        "lunar_month":lunar_label(d)["month"],
        "leap":lunar_label(d)["leap"],
        "ziwei_month":z,
        "literal_lunar_candidate":literal,
        "jie_month":jie,
        "zhongqi_candidate":qi,
        "delta_literal":(z-literal)%12,
        "delta_jie":(z-jie)%12,
        "delta_zhongqi":None if qi is None else (z-qi)%12,
    }

def modern_control_rows(start_year=2024,end_year=2042):
    out=[]
    d=dt.date(start_year,1,1)
    end=dt.date(end_year,12,31)
    while d<=end:
        jd=local_noon_jd(d)
        z=ziwei_month_register(d)
        literal=literal_lunar_month_candidate(d)
        jie=bazi_jie_month(jd)
        qi=mingli_tanyuan_zhongqi_month(d,jd)
        out.append({
            "date":d.isoformat(),
            "leap":lunar_label(d)["leap"],
            "ziwei":z,
            "literal":literal,
            "jie":jie,
            "zhongqi":qi,
        })
        d+=dt.timedelta(days=1)
    return out

def stat(rows,key):
    defined=[r for r in rows if r[key] is not None]
    delta=collections.Counter((r["ziwei"]-r[key])%12 for r in defined)
    exact=delta[0]
    return {
        "exact_days":exact,
        "defined_days":len(defined),
        "all_days":len(rows),
        "undefined_days":len(rows)-len(defined),
        "exact_pct_defined":round(100*exact/len(defined),6),
        "delta_distribution":{str(k):v for k,v in sorted(delta.items())},
        "exact_hour_grid_rows":exact*12,
        "defined_hour_grid_rows":len(defined)*12,
    }

def leap_ledger():
    out=[]
    for x in LUNAR_LABELS:
        if x["leap"] and dt.date(2024,1,1)<=x["start_date"]<=dt.date(2042,12,31):
            out.append({
                "month":x["month"],
                "start":x["start_date"].isoformat(),
                "end_inclusive":(x["end_date"]-dt.timedelta(days=1)).isoformat(),
                "days":(x["end_date"]-x["start_date"]).days,
            })
    return out

def boundary_probes_2028():
    summer=solcross(90,jd_greg(2028,6,1))
    minor_heat=solcross(105,jd_greg(2028,7,1))
    major_heat=solcross(120,jd_greg(2028,7,1))
    minute=dt.timedelta(minutes=1)
    def ldt(jd):
        y,m,d,h=rev_greg(jd+TZ_HOURS/24)
        sec=round(h*3600)
        return dt.datetime(y,m,d,sec//3600,(sec//60)%60,sec%60)
    leap_midnight=dt.datetime(2028,6,23,0,0)
    month6_midnight=dt.datetime(2028,7,22,0,0)
    return {
        "summer_solstice":{
            "event":format_local(summer),
            "before":state_at(ldt(summer)-minute),
            "after":state_at(ldt(summer)+minute),
        },
        "leap5_civil_start":{
            "event":"2028-06-23 00:00:00+08",
            "before":state_at(leap_midnight-minute),
            "after":state_at(leap_midnight+minute),
        },
        "minor_heat":{
            "event":format_local(minor_heat),
            "before":state_at(ldt(minor_heat)-minute),
            "after":state_at(ldt(minor_heat)+minute),
        },
        "regular6_civil_start":{
            "event":"2028-07-22 00:00:00+08",
            "before":state_at(month6_midnight-minute),
            "after":state_at(month6_midnight+minute),
        },
        "major_heat":{
            "event":format_local(major_heat),
            "before":state_at(ldt(major_heat)-minute),
            "after":state_at(ldt(major_heat)+minute),
        },
    }

def summary():
    rows=modern_control_rows()
    leap5=[x for x in LUNAR_LABELS
           if x["leap"] and x["month"]==5 and x["start_date"]==dt.date(2028,6,23)][0]
    reg6=[x for x in LUNAR_LABELS
          if not x["leap"] and x["month"]==6 and x["start_date"]==dt.date(2028,7,22)][0]
    result={
        "experiment":"P33",
        "date":"2026-11-18",
        "scope":"modern 2024-2042 control; UTC+8; daily local noon plus exact boundary probes",
        "master_identity":"R=(B+ZS-5) mod12 = (m_Z-m_B) mod12",
        "stats":{
            "literal_lunar_candidate":stat(rows,"literal"),
            "bazi_jie":stat(rows,"jie"),
            "mingli_tanyuan_zhongqi":stat(rows,"zhongqi"),
        },
        "leap_months":leap_ledger(),
        "2028_independent_control":{
            "leap5_start":leap5["start_date"].isoformat(),
            "leap5_new_moon_local":format_local(leap5["start"]),
            "regular6_start":reg6["start_date"].isoformat(),
            "regular6_new_moon_local":format_local(reg6["start"]),
            "summer_solstice":format_local(solcross(90,jd_greg(2028,6,1))),
            "minor_heat":format_local(solcross(105,jd_greg(2028,7,1))),
            "major_heat":format_local(solcross(120,jd_greg(2028,7,1))),
        },
        "boundary_probes_2028":boundary_probes_2028(),
        "interpretation":{
            "kernel":"P32 m+h selector remains exact; all real-date residual is front-end month-register delta.",
            "literal_candidate":"Outside leap months, same lunar month number reproduces the P32 reflection mechanically. Ziwei's received leap-month-next rule creates a +1 residual for every leap-month day.",
            "jie":"Solar jie and lunar month boundaries differ; mismatches are only delta +1 or -1 in this 19-year control.",
            "zhongqi":"The inspected 命理探原 rule advances one month after zhongqi, producing delta -1 after the term; leap handling is left undefined rather than invented.",
            "history":"Modern control identifies operator signatures only; it does not prove a premodern common-origin chain.",
        },
        "evidence":"E1 computational month-register discrimination on E2 received rules; HKO 2028 is an independent modern calendar control; no new historical E3/E5",
    }
    return result

class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=summary()

    def test_01_hko_2028_leap5_dates(self):
        c=self.s["2028_independent_control"]
        self.assertEqual(c["leap5_start"],"2028-06-23")
        self.assertEqual(c["regular6_start"],"2028-07-22")
        self.assertTrue(c["leap5_new_moon_local"].startswith("2028-06-23 02:27"))
        self.assertTrue(c["regular6_new_moon_local"].startswith("2028-07-22 11:01"))

    def test_02_term_times(self):
        c=self.s["2028_independent_control"]
        self.assertTrue(c["summer_solstice"].startswith("2028-06-21 04:02"))
        self.assertTrue(c["minor_heat"].startswith("2028-07-06 21:30"))
        self.assertTrue(c["major_heat"].startswith("2028-07-22 14:54"))

    def test_03_master_identity_all_hours(self):
        rows=modern_control_rows()
        for r in rows:
            for h in range(12):
                for key in ("literal","jie","zhongqi"):
                    mb=r[key]
                    if mb is None:
                        continue
                    self.assertEqual(residual(mb,r["ziwei"],h),(r["ziwei"]-mb)%12)

    def test_04_literal_only_breaks_on_leap(self):
        s=self.s["stats"]["literal_lunar_candidate"]
        self.assertEqual(s["delta_distribution"],{"0":6734,"1":206})
        self.assertEqual(s["exact_days"],6734)
        self.assertEqual(s["all_days"],6940)
        self.assertEqual(sum(x["days"] for x in self.s["leap_months"]),206)

    def test_05_jie_distribution(self):
        s=self.s["stats"]["bazi_jie"]
        self.assertEqual(s["delta_distribution"],{"0":5246,"1":1001,"11":693})
        self.assertEqual(s["exact_days"],5246)

    def test_06_zhongqi_distribution(self):
        s=self.s["stats"]["mingli_tanyuan_zhongqi"]
        self.assertEqual(s["delta_distribution"],{"0":3570,"11":3164})
        self.assertEqual(s["undefined_days"],206)

    def test_07_leap_boundary_signature(self):
        p=self.s["boundary_probes_2028"]["leap5_civil_start"]
        self.assertEqual(p["before"]["delta_literal"],0)
        self.assertEqual(p["after"]["delta_literal"],1)
        self.assertEqual(p["after"]["ziwei_month"],6)
        self.assertEqual(p["after"]["literal_lunar_candidate"],5)

    def test_08_jie_realigns_inside_leap_month(self):
        p=self.s["boundary_probes_2028"]["minor_heat"]
        self.assertEqual(p["before"]["delta_jie"],1)
        self.assertEqual(p["after"]["delta_jie"],0)

    def test_09_zhongqi_advances_inside_regular_month(self):
        p=self.s["boundary_probes_2028"]["major_heat"]
        self.assertEqual(p["before"]["delta_zhongqi"],0)
        self.assertEqual(p["after"]["delta_zhongqi"],11)

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2,sort_keys=True))
    unittest.main(argv=["p33"],exit=False,verbosity=2)
