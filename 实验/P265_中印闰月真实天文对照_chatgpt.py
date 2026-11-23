#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P265: East-Asian Chinese lunisolar / Indian amanta intercalation on SAME new moons.

Physical model: Swiss Ephemeris 2.10.03, MOSEPH; true geocentric Sun/Moon,
1923-11 through 1927-03. Astronomical conjunction = geocentric ecliptic-longitude
coincidence; Chinese principal terms = tropical apparent Sun 30-degree crossings.
Chinese civil dates: UTC+8, modern dingqi reference; historical 1925 Chinese
almanac is NOT assumed. Indian: *instant-to-instant* new-moon intervals and
sidereal-solar sign ingresses under Swiss Lahiri / Fagan-Bradley ayanamsas.
The Indian model is an ADHIKA/KSHAYA CANDIDATE DETECTOR, not a complete
historical panchanga (amanta vs purnimanta, sunrise, local date, lunar names).
No parameter fitted to HKO fixture or a historical chart.
"""
import argparse
import csv
from datetime import date, datetime, timedelta, timezone
from math import floor
from pathlib import Path
import swisseph as swe

UTC = timezone.utc
CST = timezone(timedelta(hours=8))
START = datetime(1923, 11, 1, tzinfo=UTC)
END = datetime(1927, 3, 1, tzinfo=UTC)
EXPECTED_SWISSEPH = "2.10.03"

# Calendar dates and month labels independently read from HKO official 1-page
# Gregorian–Lunar Calendar tables for each respective year (NOT fit data).
HKO_HOLDOUT = (
    (date(1924, 5, 4), 4, False),
    (date(1924, 6, 2), 5, False),
    (date(1924, 12, 26), 12, False),
    (date(1925, 1, 24), 1, False),
    (date(1925, 4, 23), 4, False),
    (date(1925, 5, 22), 4, True),
    (date(1925, 6, 21), 5, False),
    (date(1925, 12, 16), 11, False),
    (date(1926, 2, 13), 1, False),
    (date(1926, 3, 14), 2, False),
    (date(1926, 12, 5), 11, False),
)

def julday(d):
    u = d.astimezone(UTC)
    return swe.julday(u.year, u.month, u.day,
                      u.hour + u.minute/60 + (u.second + u.microsecond/1e6)/3600,
                      swe.GREG_CAL)

def date_of_jd(jd):
    y, m, d, h = swe.revjul(jd, swe.GREG_CAL)
    return datetime(y, m, d, tzinfo=UTC) + timedelta(hours=h)

def longitude(jd, body):
    return swe.calc_ut(jd, body, swe.FLG_MOSEPH)[0][0]

def diff180(a, b):
    return (a - b + 180) % 360 - 180

def moon_sun_sep(jd):
    return diff180(longitude(jd, swe.MOON), longitude(jd, swe.SUN))

def bisect_zero(a, b, f):
    assert f(a) < 0 <= f(b), (date_of_jd(a), date_of_jd(b), f(a), f(b))
    for _ in range(38):
        mid=(a+b)/2
        if f(mid)<0: a=mid
        else: b=mid
    return (a+b)/2

def find_new_moons(start, end):
    cur, last = julday(start), julday(end)
    moons=[]
    while cur < last:
        nxt = cur + 0.25
        x,y = moon_sun_sep(cur), moon_sun_sep(nxt)
        # Avoid the ±180-degree wrap at full Moon.
        if -20 < x < 0 <= y < 20:
            moons.append(bisect_zero(cur, nxt, moon_sun_sep))
        cur=nxt
    assert all(28 < (v-u) < 31 for u,v in zip(moons,moons[1:])), 'nonconsecutive true new moons'
    return moons

def find_principal_terms(start, end):
    cur, last = julday(start), julday(end)
    terms=[]
    while cur < last:
        nxt=cur+0.25
        a=longitude(cur,swe.SUN)
        b=longitude(nxt,swe.SUN)
        before,after = floor(a/30),floor(b/30)
        if before != after:
            target = (before+1)%12*30
            fun=lambda jd, t=target: diff180(longitude(jd,swe.SUN),t)
            t=bisect_zero(cur,nxt,fun)
            terms.append((t,target))
        cur=nxt
    assert all(28 < v[0]-u[0] < 33 for u,v in zip(terms,terms[1:])), 'term gap'
    return terms

def chinese_solar_month_assignment(moons, terms, tz=CST):
    boundaries=[date_of_jd(j).astimezone(tz).date() for j in moons]
    assert all(a < b for a,b in zip(boundaries,boundaries[1:])), 'civil-day uniqueness'
    principal={i:[] for i in range(len(moons)-1)}
    for moment,angle in terms:
        d=date_of_jd(moment).astimezone(tz).date()
        for i,(a,b) in enumerate(zip(boundaries,boundaries[1:])):
            if a <= d < b:
                principal[i].append((moment,angle))
                break
    # Every winter solstice is tropical solar longitude 270 degrees.
    solstices=[(moment,angle) for moment,angle in terms if angle==270]
    solstice_month_idx=[]
    for moment,_ in solstices:
        d=date_of_jd(moment).astimezone(tz).date()
        idx=next((i for i,(a,b) in enumerate(zip(boundaries,boundaries[1:])) if a <= d < b),None)
        if idx is not None: solstice_month_idx.append(idx)
    assert len(solstice_month_idx)>=3
    assert len(set(solstice_month_idx))==len(solstice_month_idx)
    labeling={}
    leap_records=[]
    interval_records=[]
    for j,k in zip(solstice_month_idx,solstice_month_idx[1:]):
        count=k-j
        assert count in (12,13),(j,k,count)
        candidates=[i for i in range(j+1,k) if not principal[i]]
        leap = candidates[0] if count==13 else None
        if count==13:
            assert leap is not None,(j,k,candidates)
            leap_records.append((leap,boundaries[leap],len(candidates)))
        interval_records.append((boundaries[j],boundaries[k],count,leap))
        numbering=11
        labeling[j]=(11,False)
        for i in range(j+1,k+1):
            is_leap=(i==leap)
            if not is_leap: numbering=numbering%12+1
            labeling[i]=(numbering,is_leap)
        assert labeling[k]==(11,False)
    return boundaries,principal,labeling,leap_records,interval_records

def sidereal_sun(jd, mode, angle_adjust=0.0):
    swe.set_sid_mode(mode)
    ayanamsa=swe.get_ayanamsa_ut(jd)
    return (longitude(jd,swe.SUN)-ayanamsa-angle_adjust)%360

def indian_ingress(moon0,moon1,mode,angle_adjust=0.0):
    start=sidereal_sun(moon0,mode,angle_adjust)
    end=sidereal_sun(moon1,mode,angle_adjust)
    span=(end-start)%360
    assert 25<span<33, span
    jumps=floor((start+span)/30)-floor(start/30)
    assert jumps in (0,1,2),(start,span,jumps)
    return jumps,start,end,span

def next_sidereal_ingress_after_new_moon(moon1, mode, target_degree):
    # For a near-cusp test, solve the sidereal solar longitude root just after
    # the following new moon. This is independent of the lunar calendar labels.
    fun=lambda jd: diff180(sidereal_sun(jd, mode), target_degree)
    t=bisect_zero(moon1,moon1+1,fun)
    return t, (t-moon1)*1440  # minutes

def main(output_csv):
    assert swe.version==EXPECTED_SWISSEPH,(swe.version,EXPECTED_SWISSEPH)
    moons=find_new_moons(START,END)
    terms=find_principal_terms(START,END)
    civil,principal,labels,leaps,intervals=chinese_solar_month_assignment(moons,terms)
    print('VERSION',swe.version,'MOSEPH new_moons',len(moons),'principal_terms',len(terms))
    print('CHINESE_SOLSTICE_INTERVALS')
    for start,end,count,leap in intervals:
        print(start.isoformat(),end.isoformat(),'lunations',count,
              'leap_start',civil[leap].isoformat() if leap is not None else 'NONE')
    print('CHINESE_LEAPS',[(d.isoformat(),n) for _,d,n in leaps])
    # Genuine holdout: manual read from official HKO PDF images, NEVER fitted.
    found={civil[i]:label for i,label in labels.items()}
    misses=[]
    for day,month,leap in HKO_HOLDOUT:
        if found.get(day)!=(month,leap): misses.append((day,month,leap,found.get(day)))
    assert not misses, ('HKO FAILED',misses)
    print('HKO_HOLDOUT_PASS',len(HKO_HOLDOUT),'of',len(HKO_HOLDOUT))
    table=[]
    key_windows={}
    for i,(a,b) in enumerate(zip(moons,moons[1:])):
        start_d=date_of_jd(a).date()
        if date(1924,1,1)<=start_d<=date(1926,12,31):
            lah=indian_ingress(a,b,swe.SIDM_LAHIRI)
            fag=indian_ingress(a,b,swe.SIDM_FAGAN_BRADLEY)
            record={
                'moon_start_utc':date_of_jd(a).isoformat(timespec='seconds'),
                'next_moon_utc':date_of_jd(b).isoformat(timespec='seconds'),
                'chinese_start_utc8':civil[i].isoformat(),
                'chinese_month': labels[i][0] if i in labels else '',
                'chinese_leap':int(labels[i][1]) if i in labels else '',
                'zhongqi_count':len(principal[i]),
                'zhongqi_angles_deg':';'.join(str(int(k[1])) for k in principal[i]),
                'lahiri_ingress':lah[0],
                'lahiri_start_deg':f'{lah[1]:.6f}',
                'lahiri_end_deg':f'{lah[2]:.6f}',
                'fagan_ingress':fag[0],
                'fagan_start_deg':f'{fag[1]:.6f}',
                'fagan_end_deg':f'{fag[2]:.6f}',
            }
            table.append(record)
            if civil[i] in (date(1925,5,22),date(1925,10,18),date(1926,2,13)):
                key_windows[civil[i]]=record
    all_chinese_leap=[r for r in table if r['chinese_leap']==1]
    assert len(all_chinese_leap)==1,all_chinese_leap
    assert all_chinese_leap[0]['chinese_start_utc8']=='1925-05-22'
    x=next(x for x in table if x['chinese_start_utc8']=='1925-05-22')
    assert x['chinese_month']==4 and x['chinese_leap']==1 and x['zhongqi_count']==0
    assert x['lahiri_ingress']==1 and x['fagan_ingress']==1
    y=next(x for x in table if x['chinese_start_utc8']=='1926-02-13')
    assert y['chinese_month']==1 and y['chinese_leap']==0 and y['zhongqi_count']==1
    assert y['lahiri_ingress']==0 and y['fagan_ingress']==1
    fag_leaps=[r['chinese_start_utc8'] for r in table if r['fagan_ingress']==0]
    lah_leaps=[r['chinese_start_utc8'] for r in table if r['lahiri_ingress']==0]
    print('MODEL_ADHIKA_LAHIRI',lah_leaps)
    print('MODEL_ADHIKA_FAGAN',fag_leaps)
    assert lah_leaps==['1926-02-13'],lah_leaps
    assert fag_leaps==['1925-10-18'],fag_leaps
    margin=330-float(y['lahiri_end_deg'])
    assert 0<margin<0.06,margin
    a,b=moons[next(i for i,d in enumerate(civil) if d==date(1926,2,13)):][:2]
    for delta,expected in ((-.05,1),(0,0),(.05,0)):
        actual=indian_ingress(a,b,swe.SIDM_LAHIRI,angle_adjust=delta)[0]
        assert actual==expected,(delta,actual,expected)
    print('1926_MARGIN_SIDEREAL_330_DEG',f'{margin:.6f}',
          'threshold_degrees; Lahiri +/-0.05deg changes 1926 classification')
    term1926, lag1926=next_sidereal_ingress_after_new_moon(b,swe.SIDM_LAHIRI,330)
    assert 25<lag1926<55,lag1926
    print('1926_LAHIRI_330_INGRESS_UTC',date_of_jd(term1926).isoformat(timespec='seconds'),
          'minutes_after_1926_03_14_new_moon',f'{lag1926:.2f}')
    fag_index=next(i for i,d in enumerate(civil) if d==date(1925,10,18))
    fag_end=moons[fag_index+1]
    fagterm, faglag=next_sidereal_ingress_after_new_moon(fag_end,swe.SIDM_FAGAN_BRADLEY,210)
    assert 100<faglag<1000,faglag
    print('1925_FAGAN_210_INGRESS_UTC',date_of_jd(fagterm).isoformat(timespec='seconds'),
          'minutes_after_1925_11_16_new_moon',f'{faglag:.2f}')
    print('COUNTEREXAMPLE_1925',x)
    print('COUNTEREXAMPLE_1926',y)
    if output_csv:
        with open(output_csv,'w',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=table[0].keys())
            writer.writeheader();writer.writerows(table)
        print('CSV_SAVED',output_csv,'rows',len(table))
    else:
        print('CSV_NOT_REQUESTED rows',len(table))
    print('P265_E1_PASS Chinese solstice 1924-1926/HKO11, Lahiri/Fagan ingress, 2 real counterexamples; no source-T claim')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--csv',type=Path,default=None)
    args=parser.parse_args()
    main(args.csv)
