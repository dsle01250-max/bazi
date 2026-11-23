#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P270 E1; modern Chinese labels + conditional UTC+9, not ancient charts."""
import csv
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
import swisseph as swe

assert swe.version=="2.10.03"
A={
("1925",8):((date(1925,4,23),4,0),(date(1925,5,22),4,1),(date(1925,6,21),5,0)),
("1925",9):((date(1925,4,23),4,0),(date(1925,5,23),4,1),(date(1925,6,21),5,0)),
("2033",8):((date(2033,11,22),11,0),(date(2033,12,22),11,1),(date(2034,1,20),12,0)),
("1926",8):((date(1926,2,13),1,0),)
}
S=(
("1925","may22_civil_lunar_disagreement","1925-05-22T12:00",(8,9)),
("1925","jun06_pre_mangzhong","1925-06-06T05:55",(8,9)),
("1925","jun06_post_mangzhong","1925-06-06T05:57",(8,9)),
("1925","jun21_new_regular_fifth","1925-06-21T12:00",(8,9)),
("2033","dec22_leap11_day1","2033-12-22T12:00",(8,)),
("2033","jan08_leap11_day18","2034-01-08T12:00",(8,)),
("1926","feb14_cn_month1_india_adhika","1926-02-14T12:00",(8,)))
def jd(t): return swe.julday(t.year,t.month,t.day,t.hour+t.minute/60,swe.GREG_CAL)
def chinese(era,t,tz):
 d=t.astimezone(timezone(timedelta(hours=tz))).date()
 a=[x for x in A[era,tz] if x[0]<=d][-1]
 return a[1],a[2],(d-a[0]).days+1
def zwmonth(l,policy):
 if not isinstance(l,tuple) or len(l)!=3: raise TypeError("Indian month is not a Chinese lunar month")
 m,leap,day=l
 return (m-1+({"current":0,"next":leap,"split16":int(leap and day>=16)}[policy]))%12+1
def zp(m,h):return (m+h+2)%12
def zwshen(m,h):return (m+1+h)%12
def zwming(m,h):return (m+1-h)%12
def astro(t):
 j=jd(t)
 sun=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
 moon=swe.calc_ut(j,swe.MOON,swe.FLG_MOSEPH)[0][0]
 ra=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
 hour=(12+((swe.sidtime(j)*15+110-ra+180)%360-180)/15)%24
 return sun,moon,int(((hour+1)%24)//2),1+int(((moon-sun)%360)//12)
def main(outfile=None):
 assert all((zp(m,h)-zwshen(m,h))%12==1 for m in range(1,13) for h in range(12))
 swe.set_sid_mode(swe.SIDM_LAHIRI)
 a,b=(datetime.fromisoformat(x+"+00:00") for x in ("1926-02-12T17:20","1926-03-14T03:19"))
 x,y=(swe.calc_ut(jd(t),swe.SUN,swe.FLG_SIDEREAL|swe.FLG_MOSEPH)[0][0] for t in (a,b))
 assert 300<x<301 and 329<y<330
 try:zwmonth(("INDIAN_ADHIKA",0),"current")
 except TypeError:pass
 else:raise AssertionError("wrong month-type accepted")
 rows=[];sample={}
 for era,case,s,zones in S:
  t=datetime.fromisoformat(s+"+00:00")
  sun,moon,h,tithi=astro(t)
  jie=1+int(((sun-315)%360)//30)
  zhong=1+int(((sun-330)%360)//30)
  for tz in zones:
   l=chinese(era,t,tz)
   for zp_mode in ("lunar_current","jie","zhong"):
    mz={"lunar_current":l[0],"jie":jie,"zhong":zhong}[zp_mode]
    for zw_policy in ("current","next","split16"):
     mw=zwmonth(l,zw_policy)
     residual=(zp(mz,h)-zwshen(mw,h))%12
     assert residual==(1+mz-mw)%12
     assert (zp(mz,h)-zwming(mw,h))%12==(mz-mw+2*h+1)%12
     assert all((zp(mz,k)-zwshen(mw,k))%12==residual for k in range(12))
     r=dict(era=era,case=case,utc=s+"Z",tz=tz,lunar_month=l[0],
      leap=l[1],lunar_day=l[2],sun=round(sun,6),moon=round(moon,6),
      tithi=tithi,h=h,jie_month=jie,zhong_month=zhong,zp_mode=zp_mode,
      zw_policy=zw_policy,zp_m=mz,zw_m=mw,residual=residual,
      original_plus1=int(residual==1))
     rows.append(r);sample[case,tz,zp_mode,zw_policy]=residual
 q=lambda c,z,s,w:sample[c,z,s,w]
 assert len(rows)==99 and sum(r["original_plus1"] for r in rows)==61
 assert (q("jun06_pre_mangzhong",8,"jie","split16"),q("jun06_post_mangzhong",8,"jie","split16"))==(0,1)
 assert (q("jun06_pre_mangzhong",9,"jie","split16"),q("jun06_post_mangzhong",9,"jie","split16"))==(1,2)
 assert q("dec22_leap11_day1",8,"jie","next")==0
 assert q("jan08_leap11_day18",8,"jie","split16")==1
 assert q("jan08_leap11_day18",8,"zhong","split16")==0
 assert q("feb14_cn_month1_india_adhika",8,"zhong","current")==0
 if outfile:
  with open(outfile,"w",encoding="utf-8",newline="") as f:
   w=csv.DictWriter(f,rows[0].keys(),lineterminator="\n");w.writeheader();w.writerows(rows)
 print("P270 E1 PASS: 7 instants, 11 clock contexts, 99 policies, 1188 branch checks")
 print("General residual formula 99/99; original +1 61/99; different-month controls 38/99")
 print("1925 June6 UTC+8 residual 0->1, conditional UTC+9 residual 1->2")
 print("2033 leap11 cross-year and 1926 India typed-adapter negative control PASS")
 return rows
if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--csv",type=Path)
 main(p.parse_args().csv)
