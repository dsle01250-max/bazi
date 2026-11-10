#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推J4｜《罗马历数书》505日积原方程→657平均朔/双地点地方日界
+《九执历》7/228闰月11/703欠夜的平均年长独立常数闭合。

史学出处：
Mercier, The Meridians of Reference of Indian Astronomical Canons, p.105
https://doi.org/10.1017/S0252921100105913 (printed p.105, PDF p.8)
Romaka epoch printed JD1905588.75, Sun=(150t-65)/54787 rev,
Moon=(38100t-1984)/1040953 rev. This is a *published reconstruction*,
not a newly examined ancient Sanskrit leaf. The epoch '505 March21 sunrise'
historical place/time basis is not independently established as UTC.
Independent variant: Sastry/Thibaut give Alexandria 505-03-20 sunset,
while Neugebauer/Pingree adopt 505-03-21. DO NOT conflate these epochs.

Li Shuhao, Niu Weixing (2026), The construction...,
Chinese J. History Sci. & Tech.,47(2):257-271. Only abstract accessible:
Alexandria & Chang'an candidate 657 epoch radices, NOT yet numerical tables.
https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/f37028440ae01a5375a8b2c50a5ad64a

All UT/lunar syzygy and rise examples below are *explicit conditional
modern-coordinate experiment* adopting Mercier numeric JDN as UT and a
geographic coordinate reference; NOT an authenticated 657 historical
sunrise convention or Jiuzhi kṣaya-day epoch.
"""
from fractions import Fraction as F
from math import floor

ROMAKA_JD=F(7622355,4)    # 1905588.75
SUN_SPEED=F(150,54787)   # rev/day
MOON_SPEED=F(38100,1040953)
SUN_RADIX=F(-65,54787)
MOON_RADIX=F(-1984,1040953)
ELONG_SPEED=MOON_SPEED-SUN_SPEED

# approximate modern/reference coordinates, not the ancient attested deśāntara
CITY={"Alexandria":(29.9187,31.2),"Chang'an":(108.9401,34.265)}

def jiuzhi_year():
    """12 lunations + 7/228 intercalation per month; 11/703 missing night."""
    return (F(12)+F(84,228))*F(30)*(F(1)-F(11,703))

def romaka_mean_conjunction_jd(integer_elongation):
    # Moon-Sun at J0=(M0-S0)+(rm-rs)*(JD-J0); require integer revolutions
    elapsed=(F(integer_elongation)-(MOON_RADIX-SUN_RADIX))/ELONG_SPEED
    return ROMAKA_JD+elapsed

def nearest_index(JD):
    s=(MOON_RADIX-SUN_RADIX)+ELONG_SPEED*(F(JD)-ROMAKA_JD)
    return floor(s+F(1,2))

def date_hm(swe,JD):
    y,m,d,h=swe.revjul(float(JD),swe.JUL_CAL)
    total_min=round(h*60)
    if total_min>=1440:
        y,m,d,_=swe.revjul(float(JD)+1/1440,swe.JUL_CAL)
        total_min-=1440
    return f"{y:04d}-{m:02d}-{d:02d} {total_min//60:02d}:{total_min%60:02d}"

def physical_phase(swe,jd):
    flag=swe.FLG_MOSEPH
    mlon=swe.calc_ut(float(jd),swe.MOON,flag)[0][0]
    slon=swe.calc_ut(float(jd),swe.SUN,flag)[0][0]
    return ((mlon-slon+180)%360)-180

def true_conjunction(swe,guess):
    # horizon ±2 days contains just one syzygy in the 657 period;
    # plain bisection to avoid a scipy dependency.
    lo=float(guess)-2;hi=float(guess)+2
    flo=physical_phase(swe,lo);fhi=physical_phase(swe,hi)
    assert flo<0 and fhi>0
    for _ in range(75):
        mid=(lo+hi)/2
        if physical_phase(swe,mid)>0:hi=mid
        else:lo=mid
    return (lo+hi)/2

def next_sunrise(swe,JD,lon,lat):
    res, out=swe.rise_trans(float(JD),swe.SUN,swe.CALC_RISE,
                            (lon,lat,0),atpress=0,flags=swe.FLG_MOSEPH)
    assert res==0 and out[0]>float(JD)
    return out[0]

def run():
    # E1 source-independent 365-day parameters.
    yr_j=jiuzhi_year()
    yr_r=1/SUN_SPEED
    yr_s=360/F(887,900)       # (1 - 13/900) degree per day
    assert yr_r==F(54787,150)
    assert yr_j==F(4878600,13357)
    assert F(0)<yr_j-yr_r<F(1,40000)
    assert 86400*(yr_j-yr_r)==F(23616,13357)
    assert yr_s>yr_j>yr_r

    # E1 geometrical conversion: no historical chosen longitudes.
    lonA,_=CITY["Alexandria"];lonC,_=CITY["Chang'an"]
    day_shift=F(str(lonC-lonA))/360
    delta_h=24*float(day_shift)
    sun_arc=360*float(SUN_SPEED)*float(day_shift)
    moon_arc=360*float(MOON_SPEED)*float(day_shift)
    assert 5.2<delta_h<5.4
    assert .21<sun_arc<.23 and 2.8<moon_arc<3.0
    print("year(Romaka Sun)=",float(yr_r))
    print("year(Jiuzhi 7/228, 11/703)=",float(yr_j))
    print("difference seconds/year=",float(86400*(yr_j-yr_r)))
    print("year(Jiuzhi k13 solar 360°)=",float(yr_s))
    print("Alexandria->Chang'an modern-geographic mean-solar offset hours",delta_h)
    print("mean longitude shift Sun/Moon/elong degrees",sun_arc,moon_arc,moon_arc-sun_arc)
    print("WARN: ancient longitude difference may NOT equal modern geographic.")

    try:import swisseph as swe
    except ImportError:
        print("NO_SWISSEPH: physical syzygy/sunrise checks SKIPPED")
        return

    epoch=swe.julday(657,3,20,0,swe.JUL_CAL)
    assert epoch==1961105.5
    assert ROMAKA_JD==F("1905588.75")
    assert swe.revjul(float(ROMAKA_JD),swe.JUL_CAL)[:3]==(505,3,21)
    ncenter=nearest_index(F(str(epoch)))
    assert ncenter==1880
    results=[]
    for n in range(1879,1882):
        jdmean=float(romaka_mean_conjunction_jd(n))
        jdtrue=true_conjunction(swe,jdmean)
        hours=(jdtrue-jdmean)*24
        results.append((n,jdmean,jdtrue,hours))
        print("conjunction index",n,
              "Romaka mean",date_hm(swe,jdmean),
              "modern geocentric",date_hm(swe,jdtrue),
              "true-minus-mean hours",round(hours,4))
    n,jdmean,jdtrue,hours=results[1]
    assert n==1880
    assert abs(hours-2.5122873)<.1
    assert swe.revjul(jdtrue,swe.JUL_CAL)[:3]==(657,3,20)

    for name,(lon,lat) in CITY.items():
        for tag,jd in (("romaka_mean",jdmean),("modern_true",jdtrue)):
            local=jd+lon/360
            rise=next_sunrise(swe,jd,lon,lat)
            to_next_hours=(rise-jd)*24
            print(name,tag,
                  "local mean clock",date_hm(swe,local),
                  "next sunrise(local date)",date_hm(swe,rise+lon/360),
                  "hours before next sunrise",round(to_next_hours,4))
            assert swe.revjul(rise+lon/360,swe.JUL_CAL)[:3]==(657,3,21)
            if tag=="modern_true" and name=="Alexandria":
                assert 7<to_next_hours<7.3
            if tag=="modern_true" and name=="Chang'an":
                assert 1.7<to_next_hours<2.0
    print("PASS E1 geom/year identities; conditional E1 modern conjunction")
    print("NOT-PROVEN original Romaka 505 epoch time zone / sunrise type")
    print("NOT-PROVEN 2026 Jiuzhi Alexandre/Chang'an radix tables or C429/169")
    print("NOT-PROVEN actual historical day-boundary or month-first-day")

if __name__=="__main__":
    run()
