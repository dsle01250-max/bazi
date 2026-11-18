#!/usr/bin/env python3
"""P45/P46 audited geometric ascendant control.

Modern spherical-geometry control, not a reconstruction of Yusi Jing.
Assumptions: fixed solar ecliptic longitude at geometric sunrise; obliquity
23.4393 degrees; mean-solar-hour sidereal advance 15.041067 degrees/hour;
ideal geometric horizon. No refraction, solar semidiameter, parallax, terrain,
nutation, precession, or historical calendar conversion.
"""
from math import sin, cos, tan, asin, atan2, acos, radians, pi
import csv
import sys

EPS = radians(23.4393)
SIDEREAL_DEG_PER_HOUR = 15.041067
LATITUDES = (0, 20, 40, 55)
SEASONS = (("vernal_equinox", 0), ("summer_solstice", 90),
           ("autumnal_equinox", 180), ("winter_solstice", 270))
HOURS = tuple(range(0, 13, 2))
EXPECTED_ARCS = {
 (0,"vernal_equinox"):(32.3,30.0,28.0,28.0,30.0,32.3),
 (0,"summer_solstice"):(28.0,30.0,32.3,32.3,30.0,28.0),
 (0,"autumnal_equinox"):(32.3,30.0,28.0,28.0,30.0,32.3),
 (0,"winter_solstice"):(28.0,30.0,32.3,32.3,30.0,28.0),
 (20,"vernal_equinox"):(37.7,32.6,28.2,26.7,27.2,28.1),
 (20,"summer_solstice"):(26.9,26.9,27.9,28.2,27.5,26.7),
 (20,"autumnal_equinox"):(28.1,27.2,26.7,28.3,32.7,37.7),
 (20,"winter_solstice"):(29.3,34.3,38.5,36.3,30.9,27.5),
 (40,"vernal_equinox"):(47.4,34.5,26.7,24.1,23.7,24.0),
 (40,"summer_solstice"):(25.6,23.8,23.8,24.0,23.9,23.7),
 (40,"autumnal_equinox"):(24.0,23.7,24.1,26.8,34.7,47.6),
 (40,"winter_solstice"):(31.6,44.0,49.8,38.0,28.2,24.5),
 (55,"vernal_equinox"):(65.7,31.6,22.4,20.3,20.1,20.2),
 (55,"summer_solstice"):(23.9,20.6,20.0,20.2,20.2,20.1),
 (55,"autumnal_equinox"):(20.2,20.0,20.3,22.5,31.9,66.5),
 (55,"winter_solstice"):(37.6,75.7,53.1,27.6,21.5,20.1),
}

def equatorial(lam_deg):
    lam = radians(lam_deg % 360)
    return (atan2(sin(lam)*cos(EPS), cos(lam)) % (2*pi),
            asin(sin(EPS)*sin(lam)))

def rising_hour_angle(lam_deg, latitude):
    _, dec = equatorial(lam_deg)
    x = -tan(radians(latitude))*tan(dec)
    if abs(x) > 1:
        raise ValueError("No geometric sunrise at this latitude/season")
    return -acos(max(-1.0, min(1.0, x)))

def signed_hour_angle(lst, ra):
    return (lst-ra+pi) % (2*pi)-pi

def altitude_sine(lam_deg, latitude, lst):
    ra, dec = equatorial(lam_deg)
    h = signed_hour_angle(lst, ra)
    p = radians(latitude)
    return sin(p)*sin(dec)+cos(p)*cos(dec)*cos(h)

def bisect(fn, lo, hi):
    flo, fhi = fn(lo), fn(hi)
    if abs(flo) < 1e-14: return lo
    if abs(fhi) < 1e-14: return hi
    if flo*fhi > 0: raise ValueError("Root not bracketed")
    for _ in range(70):
        mid=(lo+hi)/2
        fm=fn(mid)
        if abs(fm)<1e-14: return mid
        if flo*fm<=0: hi,fhi=mid,fm
        else: lo,flo=mid,fm
    return (lo+hi)/2

def ascendant(sun_lon, latitude, elapsed_hours):
    sun_ra,_=equatorial(sun_lon)
    lst0=sun_ra+rising_hour_angle(sun_lon,latitude)
    lst=lst0+radians(SIDEREAL_DEG_PER_HOUR*elapsed_hours)
    step,roots=0.025,[]
    x0,f0,x=0.0,altitude_sine(0.0,latitude,lst),0.025
    while x<=360.0+1e-9:
        xx=min(x,360.0)
        f1=altitude_sine(xx,latitude,lst)
        if f0==0 or f0*f1<0:
            root=x0 if f0==0 else bisect(
                lambda z:altitude_sine(z,latitude,lst),x0,xx)
            ra,_=equatorial(root)
            if signed_hour_angle(lst,ra)<-1e-7:
                roots.append(root%360)
        x0,f0,x=xx,f1,x+step
    if len(roots)!=1:
        raise ValueError(f"Expected one eastern intersection, got {roots}")
    return roots[0]

def forward_arc(a,b):
    return (b-a)%360

def circular_error(a,b):
    # Shortest circular distance; avoids 359.999... for a zero error.
    return abs((a-b+180.0)%360.0-180.0)

def calculate():
    rows=[]
    for lat in LATITUDES:
        for season,sun_lon in SEASONS:
            vals=[ascendant(sun_lon,lat,h) for h in HOURS]
            arcs=[forward_arc(vals[i],vals[i+1]) for i in range(6)]
            rows.append((lat,season,vals,arcs,max(abs(a-30.0) for a in arcs)))
    return rows

def self_test():
    for lat in LATITUDES:
        for _,sun_lon in SEASONS:
            assert circular_error(ascendant(sun_lon,lat,0),sun_lon)<1e-5
    rows=calculate()
    assert len(rows)==16
    for lat,season,_vals,arcs,_err in rows:
        assert len(arcs)==6
        for got,want in zip(arcs,EXPECTED_ARCS[(lat,season)]):
            assert abs(got-want)<0.06,(lat,season,got,want)
    r=next(x for x in rows if x[0]==55 and x[1]=="winter_solstice")
    assert abs(r[3][1]-75.698419)<0.001
    assert abs(max(x[4] for x in rows)-45.698419)<0.001
    return rows

def write_csv(rows,out):
    w=csv.writer(out)
    w.writerow(["latitude_deg","season","sun_ecliptic_longitude_deg",
      "ascendant_at_0_2_4_6_8_10_12h_deg","forward_arc_each_2h_interval_deg",
      "max_abs_interval_error_vs_30_deg","total_forward_arc_0_to_12h_deg"])
    sun_lons=dict(SEASONS)
    for lat,season,vals,arcs,err in rows:
        w.writerow([lat,season,sun_lons[season],
          ";".join(f"{v:.6f}" for v in vals),
          ";".join(f"{v:.6f}" for v in arcs),
          f"{err:.6f}",f"{sum(arcs):.6f}"])

if __name__=="__main__":
    rows=self_test()
    if len(sys.argv)>1 and sys.argv[1]=="--csv":
        write_csv(rows,sys.stdout)
    else:
        for lat,season,vals,arcs,err in rows:
            print(lat,season,[round(x,1) for x in vals],
                  [round(x,1) for x in arcs],round(err,1))
