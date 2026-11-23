#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P266: 2033 Chinese calendar anomaly and 1963/64 Indian kshaya.

Reuses the pinned P265 astronomy kernel, Swiss Ephemeris 2.10.03/MOSEPH.
Chinese principal terms use tropical solar longitude and UTC+8 civil dates.
Indian candidates use the SAME true new moons, instantaneous sidereal longitude
and independently labeled Lahiri/Fagan-Bradley zero points. No historical
Indian panchanga/sunrise calendar is claimed to have been reconstructed.
"""
import csv
import hashlib
import importlib.util
from collections import Counter
from datetime import date, datetime, timezone
from math import floor
from pathlib import Path
import swisseph as swe

DEPENDENCY = Path(__file__).with_name('P265_中印闰月真实天文对照_chatgpt.py')
P265_SHA256 = 'e7825e9d7a53e2e84f7d02ccd47c70f004d942601ba8eb5103a593edbb44f0ee'
assert hashlib.sha256(DEPENDENCY.read_bytes()).hexdigest() == P265_SHA256, 'P265 kernel changed'
spec = importlib.util.spec_from_file_location('p265_frozen', DEPENDENCY)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
assert swe.version == '2.10.03'

# External HKO 2033/2034 official table, inspected separately from model code.
HKO_FIXTURES = {
    date(2033, 1, 31): (1, False),
    date(2033, 8, 25): (8, False),
    date(2033, 9, 23): (9, False),
    date(2033, 11, 22): (11, False),
    date(2033, 12, 22): (11, True),
    date(2034, 1, 20): (12, False),
    date(2034, 2, 19): (1, False),
    date(2034, 12, 11): (11, False),
}
INDIA_TARGETS = (date(1963, 10, 17), date(1963, 11, 16), date(1964, 3, 14))

def solar_ingresses(a, b, mode, ayanamsa_adjust=0.0):
    """Independent numerical roots, not just month-end floor differences."""
    start = p.sidereal_sun(a, mode, ayanamsa_adjust)
    end = p.sidereal_sun(b, mode, ayanamsa_adjust)
    span = (end - start) % 360
    assert 25 < span < 33
    events = []
    for k in range(floor(start / 30) + 1, floor((start + span) / 30) + 1):
        target_unwrapped = 30 * k
        progress = target_unwrapped - start
        fn = lambda jd: ((p.sidereal_sun(jd, mode, ayanamsa_adjust) - start) % 360) - progress
        jd = p.bisect_zero(a, b, fn)
        events.append((k % 12, jd))
    assert len(events) == p.indian_ingress(a, b, mode, ayanamsa_adjust)[0]
    return events

def build_china():
    start = datetime(2031, 11, 1, tzinfo=timezone.utc)
    end = datetime(2036, 3, 1, tzinfo=timezone.utc)
    moons = p.find_new_moons(start, end)
    terms = p.find_principal_terms(start, end)
    civil, principal, labels, leaps, sui = p.chinese_solar_month_assignment(moons, terms)
    lookup = {civil[i]: labels[i] for i in labels}
    assert all(lookup.get(k) == v for k, v in HKO_FIXTURES.items()), lookup
    assert [(x[1], x[2]) for x in leaps] == [(date(2033, 12, 22), 2)]
    a = next(x for x in sui if x[0] == date(2032, 12, 3))
    b = next(x for x in sui if x[0] == date(2033, 11, 22))
    assert a[2] == 12 and a[3] is None
    assert b[2] == 13 and civil[b[3]] == date(2033, 12, 22)
    rows=[]
    for i in range(len(moons)-1):
        if date(2033, 7, 1) <= civil[i] < date(2034, 4, 1):
            number, leap = labels[i]
            rows.append(dict(month_start=str(civil[i]),next_start=str(civil[i+1]),
                             month=number,leap=int(leap),zhongqi_count=len(principal[i]),
                             zhongqi_angles=';'.join(str(v[1]) for v in principal[i]),
                             naive_no_zhongqi=int(not principal[i])))
    bad_naive=[x['month_start'] for x in rows if x['naive_no_zhongqi'] and not x['leap']]
    assert bad_naive == ['2033-08-25', '2034-02-19'], bad_naive
    assert next(x for x in rows if x['month_start']=='2033-11-22')['zhongqi_count']==2
    assert next(x for x in rows if x['month_start']=='2034-01-20')['zhongqi_count']==2
    print('CHINA new_moons',len(moons),'terms',len(terms),'HKO_FIXTURES',len(HKO_FIXTURES),'PASS')
    print('CHINA SUI',[(str(x[0]),str(x[1]),x[2],str(civil[x[3]]) if x[3] is not None else None) for x in sui])
    print('CHINA naive_false_leap_months',bad_naive,'true_leap','2033-12-22')
    return rows

def build_india():
    moons=p.find_new_moons(datetime(1962,11,1,tzinfo=timezone.utc),
                            datetime(1965,3,1,tzinfo=timezone.utc))
    rows=[]
    for i,(a,b) in enumerate(zip(moons,moons[1:])):
        civil=p.date_of_jd(a).astimezone(p.CST).date()
        if date(1963,1,1) <= civil < date(1965,1,1):
            la=p.indian_ingress(a,b,swe.SIDM_LAHIRI)
            fa=p.indian_ingress(a,b,swe.SIDM_FAGAN_BRADLEY)
            la_roots=solar_ingresses(a,b,swe.SIDM_LAHIRI)
            fa_roots=solar_ingresses(a,b,swe.SIDM_FAGAN_BRADLEY)
            rows.append(dict(month_start_utc8=str(civil),new_moon_utc=p.date_of_jd(a).isoformat(timespec='seconds'),
                next_moon_utc=p.date_of_jd(b).isoformat(timespec='seconds'),
                lahiri_ingress=la[0],lahiri_start=f'{la[1]:.6f}',lahiri_end=f'{la[2]:.6f}',
                lahiri_ingress_utc=';'.join(p.date_of_jd(t).isoformat(timespec='seconds') for _,t in la_roots),
                fagan_ingress=fa[0],fagan_start=f'{fa[1]:.6f}',fagan_end=f'{fa[2]:.6f}',
                fagan_ingress_utc=';'.join(p.date_of_jd(t).isoformat(timespec='seconds') for _,t in fa_roots)))
    targets={date.fromisoformat(r['month_start_utc8']):r for r in rows}
    assert [(d,targets[d]['lahiri_ingress']) for d in INDIA_TARGETS] == list(zip(INDIA_TARGETS,(0,2,0)))
    assert [(d,targets[d]['fagan_ingress']) for d in INDIA_TARGETS] == list(zip(INDIA_TARGETS,(1,1,1)))
    assert Counter(r['lahiri_ingress'] for r in rows)=={0:2,1:21,2:1},Counter(r['lahiri_ingress'] for r in rows)
    x=targets[date(1963,11,16)]
    jd0=next(j for j in moons if p.date_of_jd(j).astimezone(p.CST).date()==date(1963,11,16))
    idx=moons.index(jd0)
    jd1=moons[idx+1]
    roots=solar_ingresses(jd0,jd1,swe.SIDM_LAHIRI)
    assert [x[0] for x in roots] == [7,8]
    minutes_after_new_moon=(roots[0][1]-jd0)*1440
    minutes_before_next_moon=(jd1-roots[1][1])*1440
    assert 230 < minutes_after_new_moon < 245
    assert 35 < minutes_before_next_moon < 50
    # This is a real 0.03-degree boundary sensitivity: a single 0.05-degree
    # ayanamsa increase causes the second ingress to miss the lunation.
    assert p.indian_ingress(jd0,jd1,swe.SIDM_LAHIRI,0)[0]==2
    assert p.indian_ingress(jd0,jd1,swe.SIDM_LAHIRI,.05)[0]==1
    assert len(solar_ingresses(jd0,jd1,swe.SIDM_LAHIRI,.05))==1
    print('INDIA months',len(rows),'Lahiri_counts',dict(Counter(r['lahiri_ingress'] for r in rows)),
          'Fagan_counts',dict(Counter(r['fagan_ingress'] for r in rows)))
    for d in INDIA_TARGETS: print('INDIA TARGET',d,targets[d])
    print('INDIA double_ingress first_after_new_moon_minutes',f'{minutes_after_new_moon:.2f}',
          'second_before_next_moon_minutes',f'{minutes_before_next_moon:.2f}')
    print('INDIA sensitivity Lahiri_ayanamsa_delta_plus_0.05: 2->1, Fagan:1')
    return rows

def write_csv(path,rows):
    with open(path,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--out-dir',type=Path)
    args=parser.parse_args()
    chinese=build_china()
    indian=build_india()
    if args.out_dir:
        args.out_dir.mkdir(parents=True,exist_ok=True)
        write_csv(args.out_dir/'P266_2033中国月序.csv',chinese)
        write_csv(args.out_dir/'P266_1963印度宫界.csv',indian)
    print('P266_E1_PASS 2033 global rule/HKO; 1963-64 Lahiri 0-2-0 and two direct solar ingress roots; zero-point sensitivity verified')
    print('HISTORY_S1_PANCHANGA_NOT_RUN; no specific historical transmission inferred')
