#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P269: 7-tradition, typed operator deconstruction and latitude holdout.

E1 mathematics. Traditional Ziping/ZW E2 *transcriptions* supply formulas,
not authenticated original ink; Qizheng and Liuren use an explicitly
UNVERIFIED solar-longitude-to-branch proxy, no historical sign origin.
Physical ASC and MC are inherited from frozen P267 vector geometry.
Input month = 4 is a synthetic fixed-month control; Indian sidereal ASC
uses Swiss Lahiri sidereal-houses coordinates. Greek/Arabic Lots are generic
sect-switched formula candidates, not an assertion of uniform historical usage.
"""
import csv
import hashlib
import importlib.util
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import swisseph as swe

HERE=Path(__file__).resolve().parent
BASENAME='P267_ASC_球面几何_全球排盘共同底座_chatgpt.py'
CANDIDATES=[HERE/BASENAME,HERE.parent/'p267'/BASENAME]
GEOM=next((p for p in CANDIDATES if p.exists()),None)
assert GEOM is not None, 'Install frozen P267 script in same 实验 dir, or ../p267/'
SHA267='52a5c4d0898b267bae825156a9943a8b075efb89c9a1acba92c8067ae2a5c3b4'
assert hashlib.sha256(GEOM.read_bytes()).hexdigest()==SHA267
spec=importlib.util.spec_from_file_location('geom_p267',GEOM)
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
assert swe.version=='2.10.03'
swe.set_sid_mode(swe.SIDM_LAHIRI)

BRANCHES='子丑寅卯辰巳午未申酉戌亥'

def bazi_ming(m,h):
    # 三命通会: 正月在子, 逆至本月, 生时加在该位顺行到卯，读时支
    position_of_month=(1-m)%12
    return (h+3-position_of_month)%12

def ziwei_ming(m,h): return (m+1-h)%12

def ziwei_shen(m,h): return (m+1+h)%12

def hour_branch(t):
    jd=p.jd(t)
    ra=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
    solar_hour=(12+((swe.sidtime(jd)*15+p.LON-ra+180)%360-180)/15)%24
    return int(((solar_hour+1)%24)//2)

def qizheng_proxy(sun_bin,h):
    # S+3-h: hypothetical tropical 30-degree bins; Chinese palace origin UNCALIBRATED
    return (sun_bin+3-h)%12

def liuren_proxy(sun_bin,h,earth=0):
    # T(earth)=earth+G-H. G is a proxy, not checked Chinese 月将
    return (earth+sun_bin-h)%12

def physical(t,lat):
    jd=p.jd(t)
    asc,mc=p.xyz_asc_mc(jd,lat,p.LON)
    sw=swe.houses_ex(jd,lat,p.LON,b'P')[1]
    assert abs(p.distance(asc,sw[0]))<1e-10
    sid_asc=swe.houses_ex(jd,lat,p.LON,b'P',swe.FLG_SIDEREAL)[1][0]
    sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
    moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
    is_day=p.solar_altitude_sin(t,lat)>0
    fortune=(asc+(moon-sun if is_day else sun-moon))%360
    spirit=(asc+(sun-moon if is_day else moon-sun))%360
    assert abs(p.distance((fortune+spirit)%360,(2*asc)%360))<1e-9
    return dict(asc=asc,mc=mc,sid_asc=sid_asc,sun=sun,moon=moon,
                day=is_day,fortune=fortune,spirit=spirit)

def fit_dihedral(train, field):
    # All 12 translations and both sign conventions. Freeze before validation.
    score=[]
    for orientation in (+1,-1):
        for shift in range(12):
            bad=sum((orientation*r[field]+shift)%12!=r['asc_bin'] for r in train)
            score.append((bad,orientation,shift))
    return min(score)

def run(matrix_path=None,stats_path=None):
    assert all((bazi_ming(m,h)-ziwei_shen(m,h))%12==1 for m in range(1,13) for h in range(12))
    assert all((bazi_ming(m,h)-ziwei_ming(m,h))%12==(2*h+1)%12 for m in range(1,13) for h in range(12))
    # Source example: third lunar month 戌时: 坐命卯（branch=3）
    assert bazi_ming(3,10)==3
    assert ziwei_shen(3,10)==2
    for s in range(12):
        for h in range(12):
            assert (qizheng_proxy(s,h)-liuren_proxy(s,h))%12==3

    rows=[]
    signs_by_time={}
    sect_by_time={}
    for year,month,day in p.DATES:
        for hour in range(24):
            t=datetime(year,month,day,hour,tzinfo=timezone.utc)
            h=hour_branch(t)
            source_key=t.isoformat()
            sign_map=[]; sects=[]
            for lat in p.LATS:
                a=physical(t,lat)
                S=int(a['sun']//30)
                nominal_m=4  # frozen month label, not an actual Chinese lunar date
                row=dict(utc=source_key,latitude_deg=int(lat),nominal_month=nominal_m,
                         hour_branch=h,solar_bin_tropical=S,
                         sun_deg=f"{a['sun']:.6f}",moon_deg=f"{a['moon']:.6f}",
                         asc_deg=f"{a['asc']:.6f}",asc_bin=int(a['asc']//30),
                         sidereal_lagna_deg=f"{a['sid_asc']:.6f}",
                         sidereal_lagna_bin=int(a['sid_asc']//30),
                         sect='day' if a['day'] else 'night',
                         fortune_deg=f"{a['fortune']:.6f}",spirit_deg=f"{a['spirit']:.6f}",
                         ziwei_ming=ziwei_ming(nominal_m,h),
                         ziwei_shen=ziwei_shen(nominal_m,h),
                         bazi_ming=bazi_ming(nominal_m,h),
                         qizheng_solar_proxy=qizheng_proxy(S,h),
                         liuren_G_minus_H_proxy=liuren_proxy(S,h))
                assert (row['bazi_ming']-row['ziwei_shen'])%12==1
                assert (row['qizheng_solar_proxy']-row['liuren_G_minus_H_proxy'])%12==3
                rows.append(row)
                sign_map.append(row['asc_bin']);sects.append(a['day'])
            signs_by_time[source_key]=tuple(sign_map)
            sect_by_time[source_key]=tuple(sects)

    assert len(rows)==384
    n_cross_lat=sum(len(set(bins))>1 for bins in signs_by_time.values())
    min_errors_lat_agnostic=sum(4-Counter(bins).most_common(1)[0][1] for bins in signs_by_time.values())
    sect_flip=sum(len(set(sects))>1 for sects in sect_by_time.values())
    assert n_cross_lat>0 and min_errors_lat_agnostic>0 and sect_flip>0

    train=[r for r in rows if r['latitude_deg'] in (0,20)]
    holdout=[r for r in rows if r['latitude_deg'] in (40,55)]
    models=('ziwei_ming','ziwei_shen','bazi_ming','qizheng_solar_proxy','liuren_G_minus_H_proxy')
    stats=[]
    for field in models:
        loss,sgn,shift=fit_dihedral(train,field)
        high_bad=sum((sgn*r[field]+shift)%12!=r['asc_bin'] for r in holdout)
        stats.append(dict(model=field,train_n=len(train),train_mismatch=loss,
                          held_n=len(holdout),held_mismatch=high_bad,
                          orientation=sgn,offset=shift))
    result={r['model']:r for r in stats}
    # Bazi and Ziwei-Shen differ by a constant; they have exactly the same
    # family of 24 oriented/rotated predictions, but independent fitting ties
    # can pick different high-latitude outcomes. Explicitly transfer shift.
    z=result['ziwei_shen']
    aligned_sign, aligned_shift=z['orientation'], (z['offset']-z['orientation'])%12
    assert all((aligned_sign*r['bazi_ming']+aligned_shift)%12 ==
               (z['orientation']*r['ziwei_shen']+z['offset'])%12 for r in rows)
    assert result['ziwei_shen']['train_mismatch']==result['bazi_ming']['train_mismatch']
    assert (result['qizheng_solar_proxy']['train_mismatch'],result['qizheng_solar_proxy']['held_mismatch']) == (
            result['liuren_G_minus_H_proxy']['train_mismatch'],result['liuren_G_minus_H_proxy']['held_mismatch'])
    print('SWISSEPH',swe.version,'grid',len(rows),'locations',p.LATS,'2026_season_UTC_24h')
    print('ALGEBRA_BAZI_MING_EQUALS_ZIWEI_SHEN_PLUS_ONE',144,'of',144,'PASS; classic third month Xu hour=MAO')
    print('ALGEBRA_QIZHENG_PROXY_EQUALS_LIUREN_PROXY_PLUS_THREE',144,'of',144,'PASS; shared synthetic Sun origin')
    print('LATITUDE_ASC_SIGN_SPLIT',n_cross_lat,'of',len(signs_by_time),
          'unavoidable_wrong_cases_by_any_latitude_agnostic_rule',min_errors_lat_agnostic)
    print('LATITUDE_SECT_FLIP',sect_flip,'of',len(sect_by_time))
    ex=next((k,v) for k,v in signs_by_time.items() if len(set(v))>1)
    ex2=next((k,v) for k,v in sect_by_time.items() if len(set(v))>1)
    print('FIXED_UTC_ASC_COUNTEREXAMPLE',ex)
    print('FIXED_UTC_SECT_COUNTEREXAMPLE',ex2)
    for row in stats: print('TRAIN_HOLDOUT',row)
    print('P269_E1_PASS branch identity, direct real ASC vs sidereal Lagna and Lots, 12-shift x 2-direction train/holdout; HISTORICAL_SOURCE_UNPROVEN')
    if matrix_path:
        with open(matrix_path,'w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
            w.writeheader();w.writerows(rows)
        print('MATRIX_SAVED',matrix_path)
    if stats_path:
        with open(stats_path,'w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=stats[0].keys(),lineterminator='\n')
            w.writeheader();w.writerows(stats)
        print('STATS_SAVED',stats_path)
    return stats

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--matrix',type=Path)
    parser.add_argument('--stats',type=Path)
    args=parser.parse_args()
    run(args.matrix,args.stats)
