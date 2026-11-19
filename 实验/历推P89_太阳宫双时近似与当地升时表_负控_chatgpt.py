#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P89: solar-sign / double-hour ascendant proxy negative controls.
Synthetic 24 solar anchors x 5 latitudes x 24 hours; 1440 sign-table cases.
The boundary-time lookup derives from the SAME modern exact geometry:
1440/1440 is an E1 identity, emphatically NOT an E3 historical blind test.
Historical 1113/1268 comparisons require pyswisseph 2.10.03.
"""
import math
from statistics import mean

EPS=math.radians(23.4393)
OMEGA=360.0/23.9344696559658
LATITUDES=(0,20,35,45,55)
SIGNS=("Aries","Taurus","Gemini","Cancer","Leo","Virgo",
       "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces")

def diff(a,b):
    return (a-b+180)%360-180

def sidereal_at_rise(lam,lat):
    l=math.radians(lam); p=math.radians(lat)
    alpha=math.atan2(math.sin(l)*math.cos(EPS), math.cos(l))
    dec=math.asin(math.sin(EPS)*math.sin(l))
    return math.degrees(alpha-math.acos(-math.tan(p)*math.tan(dec)))%360

def ecliptic_eastern_horizon(theta,lat):
    th=math.radians(theta); p=math.radians(lat)
    a=math.cos(p)*math.cos(th)
    bb=(math.cos(p)*math.sin(th)*math.cos(EPS)
        +math.sin(p)*math.sin(EPS))
    l=math.atan2(-a,bb)
    east=(-math.sin(th)*math.cos(l)
          +math.cos(th)*math.cos(EPS)*math.sin(l))
    return math.degrees(l if east>=0 else l+math.pi)%360

def true_asc(sun,lat,t):
    return ecliptic_eastern_horizon(sidereal_at_rise(sun,lat)+OMEGA*t,lat)

def index(deg):
    return int(deg%360//30)

def proxies(sun,t):
    base=math.floor(sun/30)*30
    whole2=math.floor(t/2)
    return {
        "E_exactSun_contTime":(sun+15*t)%360,
        "S_signSun_contTime":(base+15*t)%360,
        "T_exactSun_2hBlock":(sun+30*whole2)%360,
        "ST_signSun_2hBlock":(base+30*whole2)%360,
    }

def rise_time_sign(sun,lat,t):
    theta=(sidereal_at_rise(sun,lat)+OMEGA*t)%360
    for k in range(12):
        l=sidereal_at_rise(30*k,lat)
        r=sidereal_at_rise(30*((k+1)%12),lat)
        if (theta-l)%360 < (r-l)%360-1e-9:
            return k
    raise ValueError("boundary tie; use midpoint anchors")

def synthetic():
    rows=[]
    for lat in LATITUDES:
        for sun in range(0,360,15):
            assert abs(diff(true_asc(sun,lat,0),sun))<1e-9
            for hour in range(24):
                tru=true_asc(sun,lat,hour)
                rows.append((lat,sun,hour,tru,proxies(sun,hour)))
    assert len(rows)==2880
    print("full day grid",len(rows),"; sunrise=ASC at t0 by construction")
    for lat in LATITUDES:
        layer=[r for r in rows if r[0]==lat]
        for label in proxies(0,0):
            errors=[abs(diff(r[4][label],r[3])) for r in layer]
            good=sum(index(r[4][label])==index(r[3]) for r in layer)
            print("lat",lat,label,"MAE",round(mean(errors),3),
                  "max",round(max(errors),3),"same-sign",f"{good}/{len(layer)}")
    n=0
    for lat in LATITUDES:
        for sun in range(15,360,30):
            for hour in range(24):
                assert rise_time_sign(sun,lat,hour)==index(true_asc(sun,lat,hour))
                n+=1
    assert n==1440
    times35=[(sidereal_at_rise(30*((k+1)%12),35)
              -sidereal_at_rise(k*30,35))%360/OMEGA for k in range(12)]
    assert abs(sum(times35)-23.9344696559658)<1e-8
    print("35N local sign rise-time min/max hours",
          round(min(times35),6),round(max(times35),6))
    print("1440/1440 local boundary lookup PASS BY CONSTRUCTION, not E3")

def historical():
    try:
        import swisseph as swe
    except ImportError:
        print("Swiss historical block NOT_RUN (pyswisseph missing)")
        return
    lon,lat=135.75,35.0 # hypothetical NOT established birthplaces
    for y,m,d,h,expected in [
        (1113,1,15,2,"Scorpio"),
        (1268,8,6,22,"Taurus"),
    ]:
        j=swe.julday(y,m,d,h-lon/15,swe.JUL_CAL)
        start=j-2
        rises=[]
        for _ in range(3):
            _,val=swe.rise_trans(
                start,swe.SUN,
                swe.CALC_RISE|swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION,
                (lon,lat,0),atpress=0,attemp=0,flags=swe.FLG_MOSEPH)
            rises.append(val[0]);start=val[0]+.02
        last_rise=max(x for x in rises if x<j)
        elapsed=24*(j-last_rise)
        sr=swe.calc_ut(last_rise,swe.SUN,swe.FLG_MOSEPH)[0][0]
        sb=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
        actual=swe.houses_ex(j,lat,lon)[1][0]
        pred=proxies(sr,elapsed)
        fixed6=(sb+15*((h-6)%24))%360
        assert SIGNS[index(actual)]==expected
        print("historical condition",y,"since last sunrise",round(elapsed,6),
              "sunAtRise",round(sr,6),"ASC",round(actual,6),
              SIGNS[index(actual)],"fixed06",round(fixed6,6),
              SIGNS[index(fixed6)])
        for name,p in pred.items():
            print(" ",name,round(p,6),SIGNS[index(p)],
                  "error",round(diff(p,actual),6))
        if y==1113:
            assert index(pred["ST_signSun_2hBlock"])==index(actual)
            assert index(fixed6)!=index(actual)
        else:
            assert index(pred["E_exactSun_contTime"])==index(actual)
            assert index(pred["ST_signSun_2hBlock"])!=index(actual)
            # 1268 document's natal selector is MOON, not ASC
    print("historical conditions PASS; post-hoc, not original-source validation")

if __name__=="__main__":
    synthetic()
    historical()
