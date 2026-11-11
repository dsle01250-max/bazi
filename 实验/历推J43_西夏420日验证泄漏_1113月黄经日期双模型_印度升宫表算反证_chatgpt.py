#!/usr/bin/env python3
"""J43 reproducible historical-calendrical and astronomical dependency tests.

Three separate evidence levels:
1) Xia 1210 "3/3" from 930 28-day mansion phase is CONDITIONAL because
   scholar's 1210 dating may have used the mansion positions. lcm(60,28)=420.
2) Japan 1113 date Jan14/Jan15: historical lunar position projections come
   from a *2025 scholar's conversion* of ancient lodge text, not ancient
   tropical longitudes. Modern sky is calculated by MOSEPH if installed.
3) India: G.R. Kaye 1919 p165-166 gives an old-style oblique-rising-table
   worked example; exact horizon geometry is an E1 modern comparator, not
   a separate ancient manuscript hit or historical transmission proof.

Sources:
https://www.fx361.com/page/2022/0910/11577821.shtml
https://reki.gozaaru.com/wareki/%E5%A4%A9%E6%B0%B8/3/12/25
https://finance.sina.com.cn/jjxw/2025-04-13/doc-inesyqec0730931.shtml
https://biostor.org/reference/314583
https://insa.nic.in/writereaddata/UpLoadedFiles/IJHS/Vol54_3_2019__Art04.pdf

Optional pip install pyswisseph (local Moshier, no ephemeris files required).
Times use JULIAN calendar, hypothetical Kyoto longitude 135.75 E,
local MEAN solar time, ε=23.5° for the Indian synthetic geometry example.
"""
from math import acos, asin, atan2, cos, degrees, floor, gcd, radians, sin, tan

PLANETS = (
  ("太阳", "SUN",302.64),
  ("月亮", "MOON",245.08),
  ("木星", "JUPITER",103.79),
  ("火星", "MARS",153.96),
  ("土星", "SATURN",342.28),
  ("金星", "VENUS",307.33),
  ("水星", "MERCURY",321.38),
)
ANGLE_1113_SCHOLAR = {"SUN":302.64,"MOON":245.08,
  "JUPITER":103.79,"MARS":153.96,"SATURN":342.28,
  "VENUS":307.33,"MERCURY":321.38,
  "MEAN_NODE":0.97,"MEAN_APOG":181.16}

def jdn_julian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def angle_delta(x,y):
    return ((x-y+180)%360)-180

def rising_ecliptic(phi_deg,theta_deg,e_deg=23.5):
    phi,theta,eps=map(radians,(phi_deg,theta_deg,e_deg))
    A=cos(phi)*cos(theta)
    B=cos(phi)*sin(theta)*cos(eps)+sin(phi)*sin(eps)
    first=degrees(atan2(-A,B))%360
    for lam_deg in (first,(first+180)%360):
        lam=radians(lam_deg)
        ra=atan2(cos(eps)*sin(lam),cos(lam))
        if sin(theta-ra)<0: # eastern, upward-moving intersection
            assert abs(A*cos(lam)+B*sin(lam))<1e-10
            return lam_deg
    raise AssertionError("rising ecliptic point not found")

def lagna_geometry(sun_lambda=42,latitude=36,
                    elapsed_hours=7+17/60,epsilon=23.5,
                    sidereal_turn_per_hour=360/23.9344696):
    s,p,e=map(radians,(sun_lambda,latitude,epsilon))
    dec=asin(sin(e)*sin(s))
    ra=atan2(cos(e)*sin(s),cos(s))
    h_sunrise=-acos(-tan(p)*tan(dec))
    theta=(degrees(ra+h_sunrise)+elapsed_hours*sidereal_turn_per_hour)%360
    return rising_ecliptic(latitude,theta,epsilon)

def test():
    # Calendar anchor and independent-evidence guard.
    assert (jdn_julian(930,10,3),jdn_julian(1210,9,25))==(2061016,2163278)
    assert (2163278-2061016)%28==6
    joint_cycle=60*28//gcd(60,28)
    assert joint_cycle==420
    assert 420%60==0 and 420%28==0
    print("DATING_LEAKAGE_GUARD: 60/28 joint cycle 420 days;"
          " three successive text days share one initial phase.")
    print("XIA_1210_STATE: 3/3 manuscript lodges conditional, not independent E3.")

    # Older Japanese lunar date has unresolvable opposing identifiers.
    j14,j15=jdn_julian(1113,1,14),jdn_julian(1113,1,15)
    ep=jdn_julian(660,2,16)
    assert (j14,j15)==(2127595,2127596)
    assert (j14-ep+1,j15-ep+1)==(165427,165428)
    assert ((j14+49)%60,(j15+49)%60)==(44,45)  # 戊申,己酉
    assert (j14%7,j15%7)==(1,2) # Monday=0 => Tue,Wed
    print("JAPAN: Jan14 JUL=戊申 Tuesday 165427; Jan15 JUL=己酉 Wednesday 165428.")
    print("CANDIDATE: sunrise-vs-midnight mixed days; NOT historically proven.")

    # Published oblique ascent-table example (Kaye 1919).
    # Remaining 55min Taurus, full Gemini 117min/Cancer 141min,
    # Leo partial 124 min out of 148, yields Leo25deg 8.1min.
    elapsed=7*60+17
    remain=elapsed-55-117-141
    assert remain==124
    table_lagna=120+30*remain/148
    assert abs(table_lagna-145.135135135)<1e-8
    exact=lagna_geometry()
    slow=lagna_geometry(sidereal_turn_per_hour=15)
    assert abs(exact-145.0216184)<0.00005
    assert abs(slow-144.7782003)<0.00005
    print("INDIAN_RISING_TABLE Leo λ",round(table_lagna,6),
          "exact_spherical",round(exact,6),
          "delta_arcmin",round((table_lagna-exact)*60,3))
    print("CLOCK_NEG_CONTROL 15deg_per_hour λ",round(slow,6),
          "delta_arcmin",round((table_lagna-slow)*60,3))
    print("Not a direct Greek-Indian transcription proof.")

    try:
        import swisseph as swe
    except ImportError:
        print("OPTIONAL_JAPAN_SKY_SKIPPED: install pyswisseph.")
        return
    sky={}
    for day in (14,15):
        jd=swe.julday(1113,1,day,2-135.75/15,swe.JUL_CAL)
        values={}
        for name,field,old_proj in PLANETS:
            code=getattr(swe,field)
            vals=swe.calc_ut(jd,code,swe.FLG_MOSEPH)[0]
            values[field]=vals[0]%360
        for name,code in (("MEAN_NODE",swe.MEAN_NODE),("MEAN_APOG",swe.MEAN_APOG)):
            values[name]=swe.calc_ut(jd,code,swe.FLG_MOSEPH)[0][0]%360
        sky[day]=values
    assert abs(sky[14]["MOON"]-228.09)<0.03
    assert abs(sky[15]["MOON"]-240.75)<0.03
    moon_diff14=angle_delta(sky[14]["MOON"],245.08)
    moon_diff15=angle_delta(sky[15]["MOON"],245.08)
    assert -17.05<moon_diff14<-16.94
    assert -4.39<moon_diff15<-4.25
    for day in (14,15):
        deviations={name:angle_delta(val,ANGLE_1113_SCHOLAR[name])
                    for name,val in sky[day].items()}
        seven_avg=sum(abs(deviations[name]) for name in
          ("SUN","MOON","JUPITER","MARS","SATURN","VENUS","MERCURY"))/7
        print("JAPAN_1113_JUL",day,"moon",round(sky[day]["MOON"],4),
              "old_scholar_projection",245.08,"moon_delta",
              round(deviations["MOON"],4),"seven_mean_abs_deg",round(seven_avg,3))
        if day==14: assert 8.6<seven_avg<8.9
        else: assert 6.3<seven_avg<6.6
    print("CONCLUSION: Jan15 astronomy more compatible with projected lunar longitude;"
          " raw Japanese birth gan-zhi still Jan14; no historical sunrise rule verified.")

if __name__=="__main__":
    test()
