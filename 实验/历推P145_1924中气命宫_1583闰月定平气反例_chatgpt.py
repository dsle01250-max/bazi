#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P145: Yuan Shushan's zhongqi month boundary vs Ming leap-second-month counterexample.
Reproduce: python3 实验/历推P145_1924中气命宫_1583闰月定平气反例_chatgpt.py
Requires pyswisseph (Swiss Ephemeris 2.10.03 tested), FLG_MOSEPH. Astronomy is
modern RETROSPECTIVE Gregorian/longitude-120° local mean time; neither historical
Daitong ephemeris nor a historically attested bazi leap-month interpretation.
"""
from collections import Counter
from datetime import date, timedelta
import swisseph as swe

FLAG = swe.FLG_MOSEPH
ZHI = "子丑寅卯辰巳午未申酉戌亥"
def lon(jd):
    return swe.calc_ut(jd, swe.SUN, FLAG)[0][0] % 360
def jd(y, m, d, utc_hour=0):
    return swe.julday(y, m, d, utc_hour, swe.GREG_CAL)
def longitude_crossing(y,m,d,target):
    j0=jd(y,m,d); lo,hi=j0-10,j0+10
    def diff(j): return (lon(j)-target+180)%360-180
    assert diff(lo)<0<diff(hi), (y,m,d,target,diff(lo),diff(hi))
    for _ in range(65):
        mid=(lo+hi)/2
        if diff(mid)<0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def format_utc(j):
    y,m,d,hh=swe.revjul(j,swe.GREG_CAL)
    sec=round(hh*3600)
    h,rem=divmod(sec,3600);mm,ss=divmod(rem,60)
    return f"{y:04d}-{m:02d}-{d:02d} {h:02d}:{mm:02d}:{ss:02d} UTC"
def midmonth(l):
    # Hypothetical continuous solar partition: after 330° rain water=month 2;
    # after 0° equinox=month 3; after 30° grain rain=month 4.
    # NOT a documented intercalary-month rule for Wan Minying.
    return ((int(((l-330)%360)//30)+1)%12)+1
def jiemonth(l):
    # 315° Lichun opens m1, 345° Jingzhe m2, 15° Qingming m3.
    return int(((l-315)%360)//30)+1
def ming(m,h):return (4-m-ZHI.index(h))%12
def local_noon(y,m,d):
    return jd(y,m,d,4)  # 120E local mean noon = UTC 04:00

# 1924: two pedagogical cases quoted in late Yuan Shushan edition.
# Gregorian 4/19 = Chinese lunar third month day 16; 4/20 = day 17.
old_jie=longitude_crossing(1924,4,5,15)
guyu_1924=longitude_crossing(1924,4,20,30)
assert jd(1924,4,20,8)<guyu_1924<jd(1924,4,20,9)
examples=[(1924,4,19,18,"酉","辰",3),(1924,4,20,20,"戌","寅",4)]
for y,m,d,local_hour,branch,expected,pred_month in examples:
    j=jd(y,m,d,local_hour-8)
    L=lon(j)
    assert midmonth(L)==pred_month
    assert jiemonth(L)==3 # after Qingming and before Lixia
    assert ZHI[ming(pred_month,branch)]==expected
    if d==20:
        assert ZHI[ming(3,branch)]=="卯" # lunar-only and jie model fail case 2

# 1583 retrospective true solar longitude vs a specified mean-term TOY.
# Historical leap second month: Gregorian Mar24–Apr21 inclusive, 29 local civil days.
march_equinox=longitude_crossing(1583,3,21,0)
qingming=longitude_crossing(1583,4,5,15)
guyu=longitude_crossing(1583,4,20,30)
winter=longitude_crossing(1582,12,22,270)
toy_qingming=winter+7*365.2425/24
toy_guyu=winter+8*365.2425/24
assert jd(1583,4,20,19)<guyu<jd(1583,4,20,21)
# At east-120° local mean time, true grain rain falls on the LAST day of leap 2.
assert jd(1583,4,20,16)<=guyu<jd(1583,4,21,16)
# Mean-term toy grain rain falls AFTER the historical leap month.
assert toy_guyu>jd(1583,4,21,16)
start=date(1583,3,24)
rows=[]
for n in range(29):
    local_day=start+timedelta(days=n)
    L=lon(local_noon(local_day.year,local_day.month,local_day.day))
    jmonth=jiemonth(L); zmonth=midmonth(L)
    rows.append((str(local_day),n+1,jmonth,zmonth,
                 (3-jmonth)%12,(3-zmonth)%12))
assert rows[-1][:4]==("1583-04-21",29,3,4)
assert Counter(r[2] for r in rows)=={2:13,3:16}
assert Counter(r[3] for r in rows)=={3:28,4:1}
assert sum(r[4]==0 for r in rows)==16
assert sum(r[5]==0 for r in rows)==28

print("PASS 1924 examples: month=3,4; B=辰,寅; non-zhongqi month=3,3")
print("1924 Guyu:", format_utc(guyu_1924))
print("1583 equinox:",format_utc(march_equinox))
print("1583 Qingming:",format_utc(qingming))
print("1583 Guyu:",format_utc(guyu))
print("1583 toy Qingming:",format_utc(toy_qingming))
print("1583 toy Guyu:",format_utc(toy_guyu))
print("1583 leap 2 29 local-noon samples: jie 2/3 = 13/16;"
      " zhongqi 3/4 = 28/1; mirror vs mZiwei=3 = 16/29 and 28/29")
print("CAVEAT: no original official Daitong term; original Ming/Wan leap rule unresolved.")
