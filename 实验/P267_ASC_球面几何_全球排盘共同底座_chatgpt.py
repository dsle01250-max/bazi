#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P267: independent spherical-vector ASC and MC; solar-rise-rate falsification.

Swiss Ephemeris v2.10.03 used ONLY for UT sidereal time, true obliquity,
Sun's apparent coordinates and external ASC/MC comparison. The independent
ASC/MC geometry is implemented here, not copied from houses_ex().

This is E1 geometry, not historical proof that Chinese, Indian, Greek or
Arabic authors used the same historical house scheme or ayanamsa.
Solar sunrise means the Sun's geometric CENTER at altitude 0°; no refraction,
solar semidiameter, observer height or horizon correction.
"""
import csv
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path
import swisseph as swe

assert swe.version == '2.10.03', 'pin version; revalidate before reuse'
UTC = timezone.utc
LON = 110.0
LATS = (0.0, 20.0, 40.0, 55.0)
DATES = ((2026, 3, 20), (2026, 6, 21), (2026, 9, 22), (2026, 12, 21))


def jd(t):
    assert t.tzinfo is not None
    u = t.astimezone(UTC)
    h = u.hour + u.minute/60 + (u.second+u.microsecond/1e6)/3600
    return swe.julday(u.year, u.month, u.day, h, swe.GREG_CAL)


def angle(a):
    return a % 360


def distance(a, b):
    return (a-b+180)%360 - 180


def xyz_asc_mc(j, phi_deg, lon_deg):
    """Independent intersection of the ecliptic plane and the local horizon.

    ecliptic unit vector in equatorial basis r(λ) =
      [cosλ,sinλ*cosε,sinλ*sinε]. Zenith z=[cosφ*cosθ,cosφ*sinθ,sinφ].
    Horizon r·z=0 gives A*cosλ+B*sinλ=0; choose EAST rising solution
    using east unit vector (-sinθ,cosθ,0).
    MC lies at the ecliptic / upper-meridian intersection.
    """
    theta = math.radians(angle(swe.sidtime(j)*15 + lon_deg))
    eps = math.radians(swe.calc_ut(j, swe.ECL_NUT)[0][0])
    phi = math.radians(phi_deg)
    A = math.cos(phi)*math.cos(theta)
    B = math.cos(phi)*math.sin(theta)*math.cos(eps) + math.sin(phi)*math.sin(eps)
    a = math.atan2(-A, B)
    east = -math.sin(theta)*math.cos(a) + math.cos(theta)*math.cos(eps)*math.sin(a)
    if east < 0: a += math.pi
    asc = angle(math.degrees(a))
    mc = angle(math.degrees(math.atan2(math.sin(theta), math.cos(theta)*math.cos(eps))))
    return asc, mc


def solar_altitude_sin(t, lat):
    j = jd(t)
    ra, dec = swe.calc_ut(j, swe.SUN, swe.FLG_EQUATORIAL | swe.FLG_MOSEPH)[0][:2]
    H = math.radians(angle(swe.sidtime(j)*15 + LON - ra))
    phi, dec = map(math.radians, (lat, dec))
    return math.sin(phi)*math.sin(dec) + math.cos(phi)*math.cos(dec)*math.cos(H)


def find_geometric_sunrise(local_ymd, lat):
    # UTC+8 date is only a convenient labeling convention for the same location.
    base = datetime(*local_ymd, tzinfo=UTC) - timedelta(hours=8)
    prev = solar_altitude_sin(base, lat)
    lo = hi = None
    for i in range(1, 49):
        hi_candidate = base + timedelta(minutes=i*15)
        val = solar_altitude_sin(hi_candidate, lat)
        if prev < 0 <= val:
            lo = hi_candidate - timedelta(minutes=15)
            hi = hi_candidate
            break
        prev = val
    assert lo is not None, 'no rising solar crossing: polar region or search failure'
    for _ in range(39):
        middle = lo + (hi-lo)/2
        if solar_altitude_sin(middle, lat) < 0: lo = middle
        else: hi = middle
    return lo + (hi-lo)/2


def run(csv_path=None):
    grid_n = 0
    max_geo_diff = max_mc_diff = max_sidereal_shortcut_arcsec = 0.0
    sidereal_counterexample = None
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    for y, m, d in DATES:
        for lat in LATS:
            for hour in range(24):
                instant = datetime(y,m,d,hour,tzinfo=UTC)
                j = jd(instant)
                independent_asc,independent_mc = xyz_asc_mc(j,lat,LON)
                reference=swe.houses_ex(j,lat,LON,b'P')[1]
                asc,mc=reference[0],reference[1]
                err=abs(distance(independent_asc,asc))
                mc_err=abs(distance(independent_mc,mc))
                assert err < 1e-10 and mc_err < 1e-10, (instant,lat,err,mc_err)
                grid_n+=1
                max_geo_diff=max(max_geo_diff,err)
                max_mc_diff=max(max_mc_diff,mc_err)
                true_sid=swe.houses_ex(j,lat,LON,b'P',swe.FLG_SIDEREAL)[1][0]
                naive_sid=angle(asc-swe.get_ayanamsa_ut(j))
                res=abs(distance(true_sid,naive_sid)*3600)
                if res>max_sidereal_shortcut_arcsec:
                    max_sidereal_shortcut_arcsec=res
                    sidereal_counterexample=(instant.isoformat(),lat,true_sid,naive_sid,res)
    assert grid_n == 384
    assert 1 < max_sidereal_shortcut_arcsec < 20

    rows=[]
    for lat in LATS:
        all_speeds=[]
        all_uniform_errors=[]
        all_sunrise_diffs=[]
        for y,m,d in DATES:
            sunrise=find_geometric_sunrise((y,m,d),lat)
            angles=[xyz_asc_mc(jd(sunrise+timedelta(hours=k)),lat,LON)[0]
                    for k in range(25)]
            sun_lon=swe.calc_ut(jd(sunrise),swe.SUN,swe.FLG_MOSEPH)[0][0]
            # At the geometric sunrise, Sun must be on the rising horizon ecliptic point.
            same_as_asc=abs(distance(angles[0],sun_lon))
            assert same_as_asc < 0.001, (lat,(y,m,d),same_as_asc)
            all_sunrise_diffs.append(same_as_asc)
            speeds=[angle(angles[k+1]-angles[k]) for k in range(24)]
            assert all(0<x<50 for x in speeds)
            all_speeds.extend(speeds)
            all_uniform_errors.extend(
                abs(distance(angles[k],angle(angles[0]+15*k))) for k in range(25))
        rows.append(dict(latitude_deg=lat, sample_seasons=4,
                         min_rise_deg_per_hour=round(min(all_speeds),6),
                         max_rise_deg_per_hour=round(max(all_speeds),6),
                         max_uniform_15deg_error_deg=round(max(all_uniform_errors),6),
                         sunrise_sun_asc_max_arcsec=round(max(all_sunrise_diffs)*3600,6)))
    assert all(rows[i]['max_uniform_15deg_error_deg'] <
               rows[i+1]['max_uniform_15deg_error_deg'] for i in range(3))
    assert 76 < rows[-1]['max_uniform_15deg_error_deg'] < 77
    assert 10 < rows[-1]['min_rise_deg_per_hour'] < 10.1
    assert 41.9 < rows[-1]['max_rise_deg_per_hour'] < 42.0

    print('pyswisseph',swe.version,'MOSEPH Sun; true_obliquity; apparent_sidereal_time')
    print('P267 GRID_PASS',grid_n,'independent_ASC_max_diff_deg',f'{max_geo_diff:.12e}',
          'MC_max_diff_deg',f'{max_mc_diff:.12e}')
    print('SIDEREAL_SHORTCUT_NONIDENTITY_max_arcsec',round(max_sidereal_shortcut_arcsec,6),
          'counterexample',sidereal_counterexample)
    for row in rows:
        print('LATITUDE_SUMMARY',row)
    print('P267 E1_PASS independent_ASC_MC_384/384, geometric_sunrise_16/16, '
          '15deg_per_hour_hypothesis_FAIL_at_55deg, sidereal_shortcut_NOT_EXACT')
    print('HISTORY Chinese_Qizheng/Ziping/Ziwei/Liuren historic mappings NOT_TESTED')
    if csv_path:
        with open(csv_path,'w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys())
            w.writeheader()
            w.writerows(rows)
        print('CSV_SAVED',csv_path)
    return rows


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--csv',type=Path)
    args=parser.parse_args()
    run(args.csv)
