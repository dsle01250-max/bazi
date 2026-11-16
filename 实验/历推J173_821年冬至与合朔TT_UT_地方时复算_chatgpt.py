#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J173 independent 821 CE astronomical control (Julian calendar).
Requires pyswisseph 2.10.x; Moshier mode, no external ephemeris data files.
This DOES NOT reconstruct historical Xuanming true-new-moon corrections.
"""
import math
import swisseph as swe

JUL = swe.JUL_CAL
FLAGS = swe.FLG_MOSEPH
CHANGAN_LONGITUDE_DEG = 108.95 # conditional historical-geography assumption
LMT_DAYS = CHANGAN_LONGITUDE_DEG / 360.0
U=8400

def nasa_delta_t_sec(year, month):
    """NASA Espenak/Meeus polynomial for years 500-1600, in seconds."""
    u = ((year + (month-0.5)/12)-1000)/100
    return (1574.2-556.01*u+71.23472*u*u+0.319781*u**3
            -0.8503463*u**4-0.005050998*u**5+0.0083572073*u**6)

def tt_to_ut_nasa(jd_tt):
    y,m,_,_=swe.revjul(jd_tt,JUL)
    return jd_tt-nasa_delta_t_sec(y,m)/86400.0

def elong_tt(jd_tt):
    sun=swe.calc(jd_tt,swe.SUN,FLAGS)[0][0]
    moon=swe.calc(jd_tt,swe.MOON,FLAGS)[0][0]
    return (moon-sun+180)%360-180

def root_bisect(a,b,fn,steps=55):
    fa,fb=fn(a),fn(b)
    if fa*fb>0: raise ValueError(f"root bracket failed: {fa} {fb}")
    for _ in range(steps):
        c=(a+b)/2
        fc=fn(c)
        if fa*fc<=0: b,fb=c,fc
        else: a,fa=c,fc
    return (a+b)/2

def julian(y,m,d,h=0):
    return swe.julday(y,m,d,h,JUL)

def format_julian(jd):
    y,m,d,h=swe.revjul(jd,JUL)
    total=round(h*60)
    return f"{y}-{m:02d}-{d:02d} {total//60:02d}:{total%60:02d}"

def day_fraction(jd):
    return (jd+0.5)%1

def astro_row(name,jd_tt):
    ut=tt_to_ut_nasa(jd_tt)
    lmt=ut+LMT_DAYS
    return (name,jd_tt,ut,lmt)

winter_tt=swe.solcross(270.0,julian(821,12,1,1),FLAGS)
new_nov_tt=root_bisect(julian(821,11,27),julian(821,12,2),elong_tt)
new_dec_tt=root_bisect(julian(821,12,27),julian(822,1,1),elong_tt)
rows=[astro_row("winter",winter_tt),astro_row("new-nov",new_nov_tt),
      astro_row("new-dec",new_dec_tt)]

# J172 exact rational historical mean positions: LMT *conditional* clock bridge.
winter_mean=julian(821,12,17)+6390/U
moon_mean=julian(821,11,28)+5726/U
resid_w=(winter_mean-rows[0][3])*24
resid_m=(moon_mean-rows[1][3])*24
f_mean=5726/U
f_true=day_fraction(rows[1][3])
threshold=6300/U

# Date-level checks are generous (few-minute) tolerances, not independent validation.
assert swe.revjul(rows[0][3],JUL)[:3]==(821,12,17)
assert swe.revjul(rows[1][3],JUL)[:3]==(821,11,28)
assert abs(resid_w-4.80875)<0.03
assert abs(resid_m+6.42248)<0.03
assert f_mean<threshold<f_true
assert threshold==0.75
assert abs((resid_w-resid_m)-11.23124)<0.03

print("Ephemeris:",swe.version,"Moshier, Julian, NASA delta T")
print("Conditional Chang'an longitude:",CHANGAN_LONGITUDE_DEG)
for name,tt,ut,lmt in rows:
    print(name,"TT",format_julian(tt),"UT",format_julian(ut),
          "LMT",format_julian(lmt))
print("mean winter LMT:",format_julian(winter_mean),
      "mean new moon LMT:",format_julian(moon_mean))
print("mean-minus-true (hours): winter=",round(resid_w,6),
      "new moon=",round(resid_m,6))
print("fraction mean / true / threshold:",round(f_mean,9),round(f_true,9),threshold)
print("delta T NASA seconds",round(nasa_delta_t_sec(821,12),1))
print("delta T Swiss seconds",round(swe.deltat(rows[0][2])*86400,1))
