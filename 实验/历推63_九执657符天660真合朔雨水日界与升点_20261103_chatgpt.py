#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理63 — 657/660 真实天文事件、日界、tithi、ASC 对照。

Requires pyswisseph (import swisseph); the Moshier ephemeris is explicitly
selected: NO local .se1 files needed. Date strings are PROLEPTIC JULIAN.
All instants: model UT (TT-UT depends on historic Delta T).
Longitudes are geocentric tropical OF DATE; do not add stellar precession.
LMT = UT + longitude/15h, LAST = LMT + equation of time.
This computes modern-retrojected events, NOT a native Tang Jiuzhi/Futian
calendar prediction and NOT the complete Vedic or Ziwei charts.
"""
from math import floor
import swisseph as swe

FLAGS = swe.FLG_MOSEPH
SITES = [
    ("Chang'an", 108.94, 34.27),
    ("Alexandria", 29.9187, 31.20),
]
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SIGNS = ("Aries","Taurus","Gemini","Cancer","Leo","Virgo",
         "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces")

def sun(jd_ut):
    return swe.calc_ut(jd_ut, swe.SUN, FLAGS)[0][0]

def moon(jd_ut):
    return swe.calc_ut(jd_ut, swe.MOON, FLAGS)[0][0]

def signed_elongation(jd_ut):
    return (moon(jd_ut) - sun(jd_ut) + 180) % 360 - 180

def tithi(jd_ut):
    return floor(((moon(jd_ut) - sun(jd_ut)) % 360)/12) + 1

def bisect(f,a,b):
    fa,fb=f(a),f(b)
    assert fa*fb < 0, (fa,fb,a,b)
    for _ in range(75):
        m=(a+b)/2
        if f(m)*fa <= 0:
            b=m
        else:
            a=m
            fa=f(m)
    return (a+b)/2

def julian_ut(y,m,d,h=0.):
    return swe.julday(y,m,d,h,swe.JUL_CAL)

def julian_label(jd):
    y,m,d,h=swe.revjul(jd,swe.JUL_CAL)
    total=round(h*3600)
    # The bracketed event timestamps are never within 0.5 s of a date boundary.
    hh=total//3600
    mm=(total%3600)//60
    ss=total%60
    return f"{y:04d}-{m:02d}-{d:02d} {hh:02d}:{mm:02d}:{ss:02d}"

def hour_branch(jd_local):
    h=swe.revjul(jd_local,swe.JUL_CAL)[3]
    return BRANCHES[floor(((h+1)%24)/2)]

def report_year(y,m,d):
    day0=julian_ut(y,m,d)
    newmoon=bisect(signed_elongation,day0,day0+1.5)
    print("\n",y,"new moon UT",julian_label(newmoon),
          "solar longitude",round(sun(newmoon),6),
          "deltaT in hours",round(swe.deltat(newmoon)*24,6))
    for site,longitude,latitude in SITES:
        lmt=newmoon+longitude/360
        last=lmt+swe.time_equ(newmoon)
        asc=swe.houses_ex(newmoon,latitude,longitude,b'E')[1][0]
        print(site, "LMT", julian_label(lmt),hour_branch(lmt),
              "apparent solar",julian_label(last),hour_branch(last),
              "ASC",round(asc,5),SIGNS[int(asc//30)])
        # tithi-at-local-sunrise is distinct from instantaneous tithi.
        day_start=julian_ut(y,m,d)-longitude/360
        local_sunrise=swe.rise_trans(
            day_start,swe.SUN,
            swe.CALC_RISE|swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION,
            (longitude,latitude,0),flags=FLAGS)[1][0]
        print("  local geometric sunrise",julian_label(local_sunrise+longitude/360),
              "instant tithi",tithi(local_sunrise),
              "civil-midnight tithi",tithi(day_start))
    if y==660:
        # 330° is the tropical 'Yushui' event, not a new moon.
        def rainwater(jd): return (sun(jd)-330+180)%360-180
        rain=bisect(rainwater,day0,day0+1)
        print("Rainwater Sun330 UT",julian_label(rain),
              "to true new moon gap hours",round((newmoon-rain)*24,6))
        assert 7.1 < (newmoon-rain)*24 < 7.3
    return newmoon

def main():
    print("Swiss Ephemeris",swe.version, "flags: MOSEPH")
    a=report_year(657,3,20)
    b=report_year(660,2,16)
    assert julian_label(a).startswith("0657-03-20 20:51")
    assert julian_label(b).startswith("0660-02-16 13:19")
    assert tithi(a+1/24)==1 and tithi(a-1/24)==30
    assert tithi(b+1/24)==1 and tithi(b-1/24)==30
    print("PASS modern event and location-interface canaries")
    print("LIMITS: ancient calendar formulae, historical local day boundary,")
    print("TT-UT uncertainty, and DE431 validation remain separate.")

if __name__=="__main__":
    main()
