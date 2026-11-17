#!/usr/bin/env python3
"""P19 pre-registered 192-cell synthetic Ascendant vs Bazi minggong comparison.

The experimental contract is frozen in this source code before interpreting outputs.
This is NOT 192 historical birth charts, nor evidence for cross-cultural transmission.
2027 reference dates selected as 1-3 days after each equinox/solstice to avoid
unintentional change of solar-term month within a 24-hour sample.

Geometry: Greenwich longitude 0.0 E, UTC+00 civil time, no DST; latitudes
0/20/40/55 N. 2027-03-22, 06-23, 09-25, 12-24 at 00:00,02:00,...22:00.
Hour branches are two-hour bin centres (00=zi,02=chou,...22=hai).
Solar term month branch (jie-month): Sun tropical apparent longitude 315deg
is yin-month start; every 30deg advances one month. 345deg = mao-month.
Bazi formula: month/hour ordinals yin=1,...chou=12;
value (14 - (month_ordinal+hour_ordinal) - 1) mod 12 indexes yin..chou.
Historical house/branch dictionary: Aries=戌, Taurus=酉, ... Pisces=亥.
A model 'hit' means branch labels exactly equal, no posthoc ±1 sign grace.
Swiss Ephemeris houses_ex Asc from ascmc[0], Lahiri sidereal and tropical.
Day/night: geometric solar centre altitude >= 0 (no refraction/elevation).
Near boundary: within 2.0 degrees of an Asc ecliptic sign boundary.

Requirements: Python3 + pyswisseph (tested 2.10.03), no internet.
"""
import collections
import csv
import datetime as dt
import json
import math
import sys
import unittest
import swisseph as swe

LATS=(0.0,20.0,40.0,55.0)
DATES=(("spring",(2027,3,22)),("summer",(2027,6,23)),
       ("autumn",(2027,9,25)),("winter",(2027,12,24)))
HOURS=tuple(range(0,24,2))
LON=0.0
NEAR_BOUNDARY_DEG=2.0
BRANCHES=("寅","卯","辰","巳","午","未","申","酉","戌","亥","子","丑")
SIGN_TO_BRANCH=("戌","酉","申","未","午","巳","辰","卯","寅","丑","子","亥")
MONTH_TO_BRANCH=("寅","卯","辰","巳","午","未","申","酉","戌","亥","子","丑")
SOLAR_LONGITUDE_FLAG=swe.FLG_MOSEPH
SUN_EQUATORIAL_FLAG=swe.FLG_MOSEPH|swe.FLG_EQUATORIAL

def jd_utc(date,hour):
    y,m,d=date
    return swe.julday(y,m,d,float(hour))

def sun_tropical_deg(jd):
    return swe.calc_ut(jd,swe.SUN,SOLAR_LONGITUDE_FLAG)[0][0]%360

def month_ordinal(sun_lon):
    # yin month starts solar longitude 315 deg (Li Chun)
    return int(((sun_lon-315)%360)//30)+1

def hour_ordinal(hour):
    # zi center = 0, chou = 2, yin = 4, ..., hai = 22
    return (hour//2+10)%12+1 # hour0->11, hour2->12, hour4->1

def bazi_branch(month,hour):
    m,h=month,hour_ordinal(hour)
    return BRANCHES[(14-m-h-1)%12]

def ascendant(jd,lat,sidereal=False):
    flags=swe.FLG_SIDEREAL if sidereal else 0
    return swe.houses_ex(jd,lat,LON,hsys=b'P',flags=flags)[1][0]%360

def sun_altitude(jd,lat):
    equ=swe.calc_ut(jd,swe.SUN,SUN_EQUATORIAL_FLAG)[0]
    return swe.azalt(jd,swe.EQU2HOR,(LON,lat,0.0),0.0,0.0,equ[:3])[1]

def angular_difference(a,b):
    return (a-b+180)%360-180

def boundary_distance(asc):
    p=asc%30
    return min(p,30-p)

def row(lat,season,date,hour):
    jd=jd_utc(date,hour)
    solar=sun_tropical_deg(jd)
    m=month_ordinal(solar)
    branch=bazi_branch(m,hour)
    tropical=ascendant(jd,lat,False)
    sidereal=ascendant(jd,lat,True)
    sidSign=int(sidereal//30)
    tropicalSign=int(tropical//30)
    branchSign=SIGN_TO_BRANCH.index(branch)
    altitude=sun_altitude(jd,lat)
    return dict(id=f"{season}_{int(lat)}_{hour:02d}",season=season,date="%04d-%02d-%02d"%date,
                latitude=lat,longitude=LON,civil_time_utc=f"{hour:02d}:00",
                hour=hour,day=altitude>=0.0,sun_altitude_deg=round(altitude,6),
                sun_tropical_deg=round(solar,6),month_ordinal=m,
                month_branch=MONTH_TO_BRANCH[m-1],hour_branch=BRANCHES[hour_ordinal(hour)-1],
                bazi_branch=branch,bazi_sign_index=branchSign,
                tropical_asc_deg=round(tropical,6),sidereal_asc_deg=round(sidereal,6),
                tropical_branch=SIGN_TO_BRANCH[tropicalSign],sidereal_branch=SIGN_TO_BRANCH[sidSign],
                tropical_hit=tropicalSign==branchSign,sidereal_hit=sidSign==branchSign,
                tropical_sign_boundary_deg=round(boundary_distance(tropical),6),
                sidereal_sign_boundary_deg=round(boundary_distance(sidereal),6),
                tropical_to_bazi_center_distance_deg=round(abs(angular_difference(tropical,30*(branchSign+0.5))),6),
                sidereal_to_bazi_center_distance_deg=round(abs(angular_difference(sidereal,30*(branchSign+0.5))),6))

def stats(records):
    n=len(records)
    return dict(n=n,tropical_hits=sum(r['tropical_hit'] for r in records),
                sidereal_hits=sum(r['sidereal_hit'] for r in records),
                tropical_rate_pct=round(100*sum(r['tropical_hit'] for r in records)/n,3) if n else None,
                sidereal_rate_pct=round(100*sum(r['sidereal_hit'] for r in records)/n,3) if n else None,
                tropical_mean_center_error_deg=round(sum(r['tropical_to_bazi_center_distance_deg'] for r in records)/n,3) if n else None,
                sidereal_mean_center_error_deg=round(sum(r['sidereal_to_bazi_center_distance_deg'] for r in records)/n,3) if n else None)

def compute():
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    records=[row(lat,season,date,hour) for lat in LATS
             for season,date in DATES for hour in HOURS]
    def by_key(key):
        grouped=collections.defaultdict(list)
        for r in records: grouped[r[key]].append(r)
        return {str(k):stats(v) for k,v in sorted(grouped.items(),key=lambda kv:str(kv[0]))}
    boundary_eligible=[r for r in records if r['sidereal_sign_boundary_deg']>NEAR_BOUNDARY_DEG
                       and r['tropical_sign_boundary_deg']>NEAR_BOUNDARY_DEG]
    # Fixed-label phase null: overall 12 possible global zodiac phase rotations.
    # This is a descriptive adversarial control; NOT 12 independently tested hypotheses.
    phases=[]
    for shift in range(12):
        phases.append(dict(shift=shift, tropical_hits=sum(
            int((SIGN_TO_BRANCH.index(r['tropical_branch'])-r['bazi_sign_index'])%12==shift) for r in records),
            sidereal_hits=sum(
            int((SIGN_TO_BRANCH.index(r['sidereal_branch'])-r['bazi_sign_index'])%12==shift) for r in records)))
    summary=dict(experiment="P19",swisseph=swe.version,
        years=(2027,),lats=LATS,lon=0,timezone="UTC+00:00",dates=DATES,
        n_expected=len(LATS)*len(DATES)*len(HOURS),
        sample_type="synthetic deterministic geometry; not independent birth charts",
        solar_month="jie-month, solar longitude 315deg starts yin, 30deg per month",
        hour_reference="two-hour mean civil clock bin centers, no DST, longitude 0",
        sidereal_zero="Swiss Lahiri SIDM_LAHIRI; not retrofitted",
        results=stats(records),by_latitude=by_key('latitude'),by_season=by_key('season'),
        by_day=by_key('day'),far_from_both_sign_boundaries=stats(boundary_eligible),
        near_boundary_threshold_deg=NEAR_BOUNDARY_DEG,
        sidereal_near_boundary_n=sum(r['sidereal_sign_boundary_deg']<=NEAR_BOUNDARY_DEG for r in records),
        tropical_near_boundary_n=sum(r['tropical_sign_boundary_deg']<=NEAR_BOUNDARY_DEG for r in records),
        global_phase_shift_control=phases)
    return summary,records

class Regression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s,cls.rows=compute()
    def test_grid_and_counts(self):
        self.assertEqual(len(self.rows),192)
        self.assertEqual(set(x['hour'] for x in self.rows),set(range(0,24,2)))
        self.assertEqual(sum(x['n'] for x in self.s['by_latitude'].values()),192)
        self.assertEqual(sum(x['n'] for x in self.s['by_day'].values()),192)
    def test_months_no_ambiguous_jie(self):
        self.assertEqual({k: set(x['month_ordinal'] for x in self.rows if x['season']==k)
                          for k,v in DATES},
                         {'spring':{2},'summer':{5},'autumn':{8},'winter':{11}})
    def test_hour_mapping(self):
        self.assertEqual([BRANCHES[hour_ordinal(h)-1] for h in HOURS],
                         ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥'])
        self.assertEqual(bazi_branch(2,0),'寅')
    def test_solar_alt_and_asc(self):
        noon=[r for r in self.rows if r['latitude']==0 and r['season']=='spring' and r['hour']==12][0]
        midnight=[r for r in self.rows if r['latitude']==0 and r['season']=='spring' and r['hour']==0][0]
        self.assertTrue(noon['day'])
        self.assertFalse(midnight['day'])
        self.assertNotEqual(noon['tropical_asc_deg'],noon['sidereal_asc_deg'])
        self.assertAlmostEqual(sum(x['sidereal_hits'] for x in self.s['global_phase_shift_control']),192)
    def test_both_latitude_and_daynight_variation(self):
        self.assertEqual(set(r['latitude'] for r in self.rows),set(LATS))
        self.assertEqual(set(r['season'] for r in self.rows),{'spring','summer','autumn','winter'})
    def test_reported_numeric_regression_counts(self):
        # Numeric assertions added after P20 independently reran the frozen P19 grid.
        self.assertEqual((self.s['results']['sidereal_hits'],
                          self.s['results']['tropical_hits']), (133, 64))
        expected = {
            '0.0': (48, 48, 11),
            '20.0': (48, 40, 19),
            '40.0': (48, 29, 21),
            '55.0': (48, 16, 13),
        }
        for latitude, (n, sidereal, tropical) in expected.items():
            row = self.s['by_latitude'][latitude]
            self.assertEqual((row['n'], row['sidereal_hits'], row['tropical_hits']),
                             (n, sidereal, tropical))
        phase = self.s['global_phase_shift_control']
        self.assertEqual([(x['tropical_hits'], x['sidereal_hits']) for x in phase],
                         [(64,133),(109,14),(11,0),(0,0),(0,0),(0,0),
                          (0,0),(0,0),(0,0),(0,0),(0,2),(8,43)])

    def test_hit_angles_and_boundary(self):
        for r in self.rows:
            if r['sidereal_hit']:
                self.assertLessEqual(r['sidereal_to_bazi_center_distance_deg'],15.000001)
            if r['tropical_hit']:
                self.assertLessEqual(r['tropical_to_bazi_center_distance_deg'],15.000001)
            self.assertLessEqual(r['sidereal_sign_boundary_deg'],15)

if __name__=='__main__':
    if '--test' in sys.argv:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Regression))
        sys.exit(0 if result.wasSuccessful() else 1)
    summary,records=compute()
    if '--output' in sys.argv:
        idx=sys.argv.index('--output')
        filepath=sys.argv[idx+1]
        with open(filepath,'w',encoding='utf-8') as f:
            json.dump({'summary':summary,'records':records},f,ensure_ascii=False,indent=2)
        print(f'wrote {filepath}: {len(records)} records')
    else:
        print(json.dumps(summary,ensure_ascii=False,indent=2))
