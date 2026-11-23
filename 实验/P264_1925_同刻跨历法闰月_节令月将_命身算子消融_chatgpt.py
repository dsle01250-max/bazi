#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P264: immutable physical instant vs mutable calendar encoding.

2026-11-23 / ChatGPT-Web. E1 computational experiment, NOT historical chart.
Swiss Ephemeris 2.10.03 / Moshier (Sun, Moon, five planets).
Latitude 35N, longitude 110E; UT instants are fixed before converting clock labels.
The UTC+9 Chinese-calendar dates are a conditional *reconstruction* using the
same astronomical conjunctions, not evidence of a real Japanese Chinese calendar.
Chinese month labels are kept separate from Hindu adhika-masa (not calculated).
Liu-ren uses an uncalibrated 30-degree solar-sign proxy, NOT historical yuejiang.
"""
from datetime import datetime, date, timedelta, timezone
from math import floor, isclose
import swisseph as swe

UTC = timezone.utc
TZ8 = timezone(timedelta(hours=8))
TZ9 = timezone(timedelta(hours=9))
LAT, LON = 35.0, 110.0
AYANAMSA_CONTROL = 24.0  # illustrative fixed offset, not an historical ayanamsa
PLANETS = (('Sun', swe.SUN), ('Moon', swe.MOON), ('Mercury', swe.MERCURY),
           ('Venus', swe.VENUS), ('Mars', swe.MARS),
           ('Jupiter', swe.JUPITER), ('Saturn', swe.SATURN))
# Lunar month starts computed by applying civil midnight to the *same* new moons.
STARTS = {
    8: ((date(1925, 4, 23), 4, False),
        (date(1925, 5, 22), 4, True),
        (date(1925, 6, 21), 5, False)),
    9: ((date(1925, 4, 23), 4, False),
        (date(1925, 5, 23), 4, True),
        (date(1925, 6, 21), 5, False)),
}
SAMPLES = (
    ('conjunction-window', datetime(1925, 5, 22, 12, 0, tzinfo=UTC)),
    ('before-mangzhong', datetime(1925, 6, 6, 5, 55, tzinfo=UTC)),
    ('after-mangzhong', datetime(1925, 6, 6, 5, 57, tzinfo=UTC)),
)

def jd_utc(t):
    u = t.astimezone(UTC)
    return swe.julday(u.year, u.month, u.day,
                      u.hour + u.minute/60 + (u.second + u.microsecond/1e6)/3600,
                      swe.GREG_CAL)

def physical(t):
    jd = jd_utc(t)
    planets = {name: swe.calc_ut(jd, body, swe.FLG_MOSEPH)[0][0]
               for name, body in PLANETS}
    asc_mc = swe.houses_ex(jd, LAT, LON, b'P')[1]
    asc, mc = asc_mc[0], asc_mc[1]
    sun_ra = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0][0]
    local_sidereal = (swe.sidtime(jd)*15 + LON) % 360
    sun_hour_angle = (local_sidereal - sun_ra + 180) % 360 - 180
    apparent_hour = (12 + sun_hour_angle/15) % 24
    hour_branch = floor(((apparent_hour + 1) % 24) / 2)  # Zi=0, Chou=1,...
    sun, moon = planets['Sun'], planets['Moon']
    return {
        **planets, 'Asc': asc, 'MC': mc,
        'Fortune_day': (asc + moon - sun) % 360,
        'Tithi': 1 + floor(((moon-sun) % 360) / 12),
        'Nakshatra27': floor(((moon-AYANAMSA_CONTROL) % 360)/(360/27)),
        'ZiPingJieBranch': (2 + floor(((sun-315) % 360)/30)) % 12,
        'SolarThirtyProxy': floor(sun/30),
        'TrueSolarHour': apparent_hour, 'HourBranch': hour_branch,
    }

def lunar_label(t, offset):
    tz = timezone(timedelta(hours=offset))
    local_date = t.astimezone(tz).date()
    before = [x for x in STARTS[offset] if x[0] <= local_date]
    assert before, (offset, local_date)
    month_start, month, is_leap = before[-1]
    return {'month':month, 'is_leap':is_leap,
            'day':(local_date - month_start).days + 1, 'local_date':local_date}

def operator_month(label, policy):
    month, leap, day = label['month'], label['is_leap'], label['day']
    if policy == 'current': return month
    if policy == 'next': return month + int(leap)
    if policy == 'split16': return month + int(leap and day >= 16)
    raise ValueError(policy)

def ziwei_ming_shen(month, hour):
    return (month + 1 - hour) % 12, (month + 1 + hour) % 12

def liuren_rotation_proxy(ground_branch, physical_values):
    # Deterministic circular rotation only. The historically used yuejiang
    # requires separately fitted sign-name mapping and old solar ingress times.
    return (ground_branch + physical_values['SolarThirtyProxy']
            - physical_values['HourBranch']) % 12

def clock_encoding(t, offset):
    label = lunar_label(t, offset)
    # The exact same physical UTC instant is passed through to Swiss Ephemeris.
    p = physical(t.astimezone(timezone(timedelta(hours=offset))))
    choices = {policy: (operator_month(label,policy),
                        ziwei_ming_shen(operator_month(label,policy),p['HourBranch']))
               for policy in ('current','next','split16')}
    return label, p, choices

def equal_physical(a,b):
    assert a.keys() == b.keys()
    for key in a:
        if isinstance(a[key],float):
            assert isclose(a[key], b[key], abs_tol=1e-10, rel_tol=0), (key,a[key],b[key])
        else:
            assert a[key] == b[key], (key,a[key],b[key])

def main():
    print('Swiss Ephemeris version:',swe.version,'backend: MOSEPH')
    assert swe.version == '2.10.03', 'Version change: freeze and revalidate'
    fingerprints = {'current': [],'next': [],'split16': []}
    captured = {}
    for name,t in SAMPLES:
        a,p,pa = clock_encoding(t,8)
        b,q,pb = clock_encoding(t,9)
        equal_physical(p,q)
        assert liuren_rotation_proxy(0,p) == liuren_rotation_proxy(0,q)
        print(name, t.isoformat(), 'Sun=%.6f'%p['Sun'], 'Moon=%.6f'%p['Moon'],
              'Asc=%.6f'%p['Asc'], 'Tithi',p['Tithi'],
              'Nak27',p['Nakshatra27'], 'JieBranch',p['ZiPingJieBranch'],
              'Hr',p['HourBranch'], 'ProxyJiang',p['SolarThirtyProxy'])
        print('  UTC+8',a,'UTC+9',b)
        for policy in fingerprints:
            ma,za = pa[policy]
            mb,zb = pb[policy]
            delta = (ma-mb) % 12
            fingerprints[policy].append(int(delta!=0))
            assert ((za[0]-zb[0])%12, (za[1]-zb[1])%12) == (delta,delta)
            print(' ',policy,': month',ma,mb,'ming_shen',za,zb,'delta',delta)
        captured[name]=(a,b,p,pa,pb)
    m8,m9,phys,_,_ = captured['conjunction-window']
    assert (m8['is_leap'],m8['day'],m9['is_leap'],m9['day']) == (True,1,False,30)
    assert phys['Tithi'] == 30  # True physical tithi and Chinese lunar day differ.
    n8,n9,p0,_,_ = captured['before-mangzhong']
    assert (n8['day'],n9['day'],p0['Tithi']) == (16,15,15)
    assert captured['before-mangzhong'][2]['ZiPingJieBranch']==5
    assert captured['after-mangzhong'][2]['ZiPingJieBranch']==6
    assert captured['before-mangzhong'][2]['SolarThirtyProxy']==2
    assert captured['after-mangzhong'][2]['SolarThirtyProxy']==2
    assert captured['before-mangzhong'][2]['HourBranch']==7
    assert captured['after-mangzhong'][2]['HourBranch']==7
    # 2 windows: May22 whole-next vs June6 split16 give distinct fingerprints.
    # The second June6 time adds independent solar-term-boundary confirmation.
    assert fingerprints['current'] == [0,0,0]
    assert fingerprints['next'] == [1,0,0]
    assert fingerprints['split16'] == [0,1,1]
    assert len({tuple(v) for v in fingerprints.values()}) == 3
    # Negative control: replacing true tithi by lunar-day labels creates
    # a fictitious lunar-phase difference at the same absolute instant.
    assert m8['day'] != m9['day'] and phys['Tithi']==30
    print('FINGERPRINTS (clock label UTC+8 vs UTC+9)',fingerprints)
    print('P264_E1_PASS physical 3/3; policy fingerprints 3/3; solar boundary 2/2; negative control 1/1')
    print('HISTORY: no actual historical natal chart, no real Indian adhika-month reconstructed')

if __name__ == '__main__': main()
