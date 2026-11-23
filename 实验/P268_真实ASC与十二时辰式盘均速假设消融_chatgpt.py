#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P268: polar/latitude falsification of 12-clock-step as real ascendant.

P267 geom kernel is byte-frozen. This is a deliberate CONTROL, not a claim
that any historical Ziping, Ziwei, Qizheng, Vedic, Greek, Arabic or Liu-Ren
school used the simplistic formula being rejected.
"""
import csv
import hashlib
import importlib.util
from datetime import datetime,timedelta,timezone
from pathlib import Path
import swisseph as swe

GEOM=Path(__file__).parents[1]/'p267'/'P267_ASC_球面几何_全球排盘共同底座_chatgpt.py'
PINNED='52a5c4d0898b267bae825156a9943a8b075efb89c9a1acba92c8067ae2a5c3b4'
assert hashlib.sha256(GEOM.read_bytes()).hexdigest()==PINNED, 'P267 geom code has changed'
spec=importlib.util.spec_from_file_location('p267_verified',GEOM)
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
assert swe.version=='2.10.03'


def apparent_hour_branch(t):
    """0=Zi,1=Chou..., computed with sun hour angle, not a clock timezone."""
    j=p.jd(t)
    sun_ra=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
    angle=(swe.sidtime(j)*15+p.LON-sun_ra+180)%360-180
    local_hour=(12+angle/15)%24
    return int(((local_hour+1)%24)//2)


def liuren_rotation_proxy(j,branch=0):
    """Only tests abstract 12-slot G-H rotation; sign G is NOT calibrated yuejiang."""
    sun=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
    proxy_G=int(sun//30)
    sun_ra=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
    hangle=(swe.sidtime(j)*15+p.LON-sun_ra+180)%360-180
    h=int((((12+hangle/15)%24+1)%24)//2)
    return (branch+proxy_G-h)%12


def main(csv_path=None):
    data=[]
    for lat in p.LATS:
        errors=[]
        separations=[]
        for date in p.DATES:
            t0=p.find_geometric_sunrise(date,lat)
            asc0=p.xyz_asc_mc(p.jd(t0),lat,p.LON)[0]
            for hour in range(24):
                t=t0+timedelta(hours=hour)
                true=p.xyz_asc_mc(p.jd(t),lat,p.LON)[0]
                eq=(asc0+15*hour)%360
                true_sign=int(true//30)
                eq_sign=int(eq//30)
                mismatch=int(true_sign!=eq_sign)
                errors.append(mismatch)
                separations.append(min((true_sign-eq_sign)%12,(eq_sign-true_sign)%12))
        data.append(dict(latitude_deg=int(lat),n=96,misclassified_signs=sum(errors),
                         mismatch_rate=round(sum(errors)/len(errors),6),
                         maximum_cyclic_sign_separation=max(separations)))
    assert [(r['misclassified_signs'],r['maximum_cyclic_sign_separation']) for r in data] == [
        (19,1),(26,1),(52,2),(69,3)]
    # Same absolute time, different latitude: ascendant bin can differ while
    # the 12-branch solar-time clock and any pure 12-slot G-H rotation cannot.
    seasonal=[]
    for y,mo,d in p.DATES:
        for hour in (0,4,8,12,16,20):
            instant=datetime(y,mo,d,hour,tzinfo=timezone.utc)
            asc_indices=tuple(int(p.xyz_asc_mc(p.jd(instant),lat,p.LON)[0]//30) for lat in p.LATS)
            h=apparent_hour_branch(instant)
            g=liuren_rotation_proxy(p.jd(instant))
            seasonal.append((instant.isoformat(),asc_indices,h,g))
    witnesses=[x for x in seasonal if len(set(x[1]))>1]
    assert witnesses
    assert seasonal[0][1]==(0,0,0,1)
    assert seasonal[6][1]==(3,3,4,4)
    # The hour code and the G-H rotation are common across the latitudes.
    # Physical ascendant sign differs because horizon geometry includes latitude.
    print('P268 same-absolute-time witness 2026-03-20T00Z asc_signs lat0/20/40/55',seasonal[0][1],
          'solar_hour_branch',seasonal[0][2],'G_minus_H_proxy',seasonal[0][3])
    for row in data: print('LAT_SIGN_MISMATCH',row)
    print('P268 same-time latitude-sensitive ASC witnesses',len(witnesses),'out_of',len(seasonal))
    print('P268 E1_PASS 384 sign-classification tests; uniform 15deg/h is not true ASC; 12-slot rotation has no latitude input')
    print('HISTORY historical Chinese/Greek/Arabic/Indian chart equivalence NOT_ESTABLISHED')
    if csv_path:
        with open(csv_path,'w',encoding='utf-8',newline='') as f:
            wr=csv.DictWriter(f,fieldnames=data[0].keys())
            wr.writeheader();wr.writerows(data)
        print('CSV_SAVED',csv_path)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--csv',type=Path)
    args=parser.parse_args()
    main(args.csv)
