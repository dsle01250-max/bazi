#!/usr/bin/env python3
"""P20: cross-epoch and north/south synthetic Ascendant transfer test.

E1 computational geometry only. No historical birth charts and no transmission claim.

Contract:
- Astronomical year numbering: -1000, 0, 500, 1000, 1500, 2000, 2027, 2500.
- Proleptic Gregorian is a computational date label, not a historical calendar claim.
- Solve tropical solar longitude 1, 91, 181, 271 degrees at each epoch. Sample from
  the next Greenwich midnight at 00,02,...22 UT. At 0E, UT = local mean solar time.
  The 2027 dates reproduce P19 exactly: Mar 22, Jun 23, Sep 25, Dec 24.
- Latitudes -55,-40,-20,0,+20,+40,+55 degrees.
- Jie month: 315deg tropical longitude starts Yin; every 30deg advances.
- Minggong formula unchanged from P19: (14-monthOrdinal-hourOrdinal) mod 12;
  Yin=1,...,Chou=12; Zi=00, Chou=02,...Hai=22.
- Fixed mapping: Aries=戌, Taurus=酉,...Pisces=亥.
- Models: tropical; fixed P19 Lahiri-2027 offset; dynamic Lahiri; dynamic Raman.
- Ascendant from Swiss houses_ex ascmc[0]. Independent geometry check solves the
  eastern ecliptic/horizon intersection analytically from local sidereal time and
  IAU-2006 mean obliquity. It shares Swiss sidereal-time input: this validates the
  horizon/ecliptic transformation, not the Earth-rotation kernel itself.
- Swiss default Delta-T model is used for ancient solar-longitude roots. Ancient
  epochs are synthetic geometry, not historical civil-time reconstructions.

Requires Python 3 and pyswisseph 2.10.03.
"""
import argparse
import collections
import json
import math
import sys
import unittest
import swisseph as swe

EPOCHS=(-1000,0,500,1000,1500,2000,2027,2500)
LATITUDES=(-55.0,-40.0,-20.0,0.0,20.0,40.0,55.0)
QUADRANTS=(
    ("q1",1.0,79.0,2),
    ("q2",91.0,172.0,5),
    ("q3",181.0,265.0,8),
    ("q4",271.0,355.0,11),
)
HOURS=tuple(range(0,24,2))
LON=0.0
BRANCHES=("寅","卯","辰","巳","午","未","申","酉","戌","亥","子","丑")
SIGN_TO_BRANCH=("戌","酉","申","未","午","巳","辰","卯","寅","丑","子","亥")
MONTH_TO_BRANCH=("寅","卯","辰","巳","午","未","申","酉","戌","亥","子","丑")
MODELS=("tropical","fixed_2027_lahiri","dynamic_lahiri","dynamic_raman")

def wrap180(value):
    return (value+180.0)%360.0-180.0

def jd_year_start(year):
    return swe.julday(year,1,1,0.0,swe.GREG_CAL)

def sun_longitude(jd_ut):
    return swe.calc_ut(jd_ut,swe.SUN,swe.FLG_MOSEPH)[0][0]%360.0

def solar_error(jd_ut,target):
    return wrap180(sun_longitude(jd_ut)-target)

def find_solar_longitude_crossing(year,target,approx_day):
    centre=jd_year_start(year)+approx_day
    grid=[centre-10.0+i*0.5 for i in range(41)]
    bracket=None
    for left,right in zip(grid[:-1],grid[1:]):
        fl=solar_error(left,target)
        fr=solar_error(right,target)
        if fl==0.0:
            return left
        if fl*fr<0.0:
            bracket=(left,right)
            break
    if bracket is None:
        raise RuntimeError(f"solar-longitude root not bracketed: {year=} {target=}")
    lo,hi=bracket
    flo=solar_error(lo,target)
    for _ in range(60):
        mid=(lo+hi)/2.0
        fm=solar_error(mid,target)
        if flo*fm<=0.0:
            hi=mid
        else:
            lo=mid
            flo=fm
    return (lo+hi)/2.0

def next_midnight_after(jd_ut):
    return math.floor(jd_ut+0.5)+0.5

def month_ordinal(sun_lon):
    return int(((sun_lon-315.0)%360.0)//30.0)+1

def hour_ordinal(hour):
    return (hour//2+10)%12+1

def bazi_branch(month,hour):
    return BRANCHES[(14-month-hour_ordinal(hour)-1)%12]

def mean_obliquity_iau2006(jd_ut):
    jd_tt=jd_ut+swe.deltat(jd_ut)
    T=(jd_tt-2451545.0)/36525.0
    arcsec=(84381.406-46.836769*T-0.0001831*T*T+0.00200340*T**3
            -5.76e-7*T**4-4.34e-8*T**5)
    return arcsec/3600.0

def independent_eastern_ascendant(jd_ut,latitude,longitude=0.0):
    theta=(swe.sidtime(jd_ut)*15.0+longitude)%360.0
    eps=math.radians(mean_obliquity_iau2006(jd_ut))
    phi=math.radians(latitude)
    t=math.radians(theta)
    a=math.cos(phi)*math.cos(t)
    b=math.cos(phi)*math.sin(t)*math.cos(eps)+math.sin(phi)*math.sin(eps)
    first=math.degrees(math.atan2(-a,b))%360.0
    for lam in (first,(first+180.0)%360.0):
        lr=math.radians(lam)
        ra=math.degrees(math.atan2(math.cos(eps)*math.sin(lr),math.cos(lr)))%360.0
        hour_angle=wrap180(theta-ra)
        if hour_angle<0.0:
            return lam
    raise RuntimeError("eastern horizon intersection not found")

def branch_index_for_asc(asc):
    return int((asc%360.0)//30.0)

def stats(rows):
    n=len(rows)
    out={"n":n}
    for model in MODELS:
        hits=sum(bool(r[model+"_hit"]) for r in rows)
        out[model+"_hits"]=hits
        out[model+"_pct"]=round(100.0*hits/n,3) if n else None
        out[model+"_mean_center_error_deg"]=round(
            sum(r[model+"_center_error_deg"] for r in rows)/n,3) if n else None
    return out

def group_stats(rows,key):
    grouped=collections.defaultdict(list)
    for row in rows:
        grouped[row[key]].append(row)
    return {str(k):stats(v) for k,v in sorted(grouped.items(),key=lambda x:x[0])}

def phase_control(rows,model):
    counts=[0]*12
    for row in rows:
        shift=(row[model+"_sign_index"]-row["target_sign_index"])%12
        counts[shift]+=1
    best=max(counts)
    return {"counts_by_shift_0_to_11":counts,
            "best_posthoc_shift_indices":[i for i,v in enumerate(counts) if v==best],
            "best_posthoc_hits":best,
            "fixed_zero_shift_hits":counts[0]}

def build():
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    p19_reference_jd=swe.julday(2027,3,22,0.0,swe.GREG_CAL)
    fixed_ayan=swe.get_ayanamsa_ut(p19_reference_jd)
    rows=[]
    validation={"max_independent_geometry_difference_deg":0.0,
                "max_lahiri_direct_subtraction_vs_swiss_deg":0.0,
                "max_raman_direct_subtraction_vs_swiss_deg":0.0}
    date_map={}
    for year in EPOCHS:
        for qname,target,approx,expected_month in QUADRANTS:
            event_jd=find_solar_longitude_crossing(year,target,approx)
            midnight=next_midnight_after(event_jd)
            date_map[f"{year}:{qname}"]=list(swe.revjul(midnight,swe.GREG_CAL)[:3])
            for latitude in LATITUDES:
                for hour in HOURS:
                    jd=midnight+hour/24.0
                    solar=sun_longitude(jd)
                    month=month_ordinal(solar)
                    if month!=expected_month:
                        raise AssertionError((year,qname,hour,solar,month,expected_month))
                    bazi=bazi_branch(month,hour)
                    target_idx=SIGN_TO_BRANCH.index(bazi)
                    tropical=swe.houses_ex(jd,latitude,LON,hsys=b'P',flags=0)[1][0]%360.0
                    independent=independent_eastern_ascendant(jd,latitude,LON)
                    geo_diff=abs(wrap180(independent-tropical))
                    validation["max_independent_geometry_difference_deg"]=max(
                        validation["max_independent_geometry_difference_deg"],geo_diff)
                    fixed=(tropical-fixed_ayan)%360.0

                    swe.set_sid_mode(swe.SIDM_LAHIRI)
                    lah_ayan=swe.get_ayanamsa_ut(jd)
                    lahiri=swe.houses_ex(jd,latitude,LON,hsys=b'P',
                                          flags=swe.FLG_SIDEREAL)[1][0]%360.0
                    lah_direct=(tropical-lah_ayan)%360.0
                    validation["max_lahiri_direct_subtraction_vs_swiss_deg"]=max(
                        validation["max_lahiri_direct_subtraction_vs_swiss_deg"],
                        abs(wrap180(lahiri-lah_direct)))

                    swe.set_sid_mode(swe.SIDM_RAMAN)
                    ram_ayan=swe.get_ayanamsa_ut(jd)
                    raman=swe.houses_ex(jd,latitude,LON,hsys=b'P',
                                         flags=swe.FLG_SIDEREAL)[1][0]%360.0
                    ram_direct=(tropical-ram_ayan)%360.0
                    validation["max_raman_direct_subtraction_vs_swiss_deg"]=max(
                        validation["max_raman_direct_subtraction_vs_swiss_deg"],
                        abs(wrap180(raman-ram_direct)))

                    asc_models={"tropical":tropical,
                                "fixed_2027_lahiri":fixed,
                                "dynamic_lahiri":lahiri,
                                "dynamic_raman":raman}
                    row={
                        "epoch_astronomical_year":year,
                        "quadrant":qname,
                        "target_solar_longitude_deg":target,
                        "grid_date_proleptic_gregorian":list(swe.revjul(midnight,swe.GREG_CAL)[:3]),
                        "latitude_deg":latitude,
                        "hemisphere":"north" if latitude>0 else "south" if latitude<0 else "equator",
                        "longitude_deg":LON,
                        "hour_utc_local_mean_solar":hour,
                        "jd_ut":jd,
                        "sun_tropical_longitude_deg":solar,
                        "month_ordinal_yin1_chou12":month,
                        "month_branch":MONTH_TO_BRANCH[month-1],
                        "hour_branch":BRANCHES[hour_ordinal(hour)-1],
                        "bazi_minggong_branch":bazi,
                        "target_sign_index":target_idx,
                        "independent_geometric_asc_deg":independent,
                        "tropical_asc_deg":tropical,
                        "lahiri_ayanamsa_deg":lah_ayan,
                        "raman_ayanamsa_deg":ram_ayan,
                        "fixed_2027_lahiri_ayanamsa_deg":fixed_ayan,
                        "independent_geometry_difference_deg":geo_diff,
                    }
                    for model,asc in asc_models.items():
                        sign_idx=branch_index_for_asc(asc)
                        row[model+"_asc_deg"]=asc
                        row[model+"_sign_index"]=sign_idx
                        row[model+"_branch"]=SIGN_TO_BRANCH[sign_idx]
                        row[model+"_hit"]=(sign_idx==target_idx)
                        row[model+"_center_error_deg"]=abs(
                            wrap180(asc-30.0*(target_idx+0.5)))
                    rows.append(row)

    by_epoch={}
    for year in EPOCHS:
        rr=[r for r in rows if r["epoch_astronomical_year"]==year]
        by_epoch[str(year)]=stats(rr)
    by_latitude=group_stats(rows,"latitude_deg")
    by_quadrant=group_stats(rows,"quadrant")
    by_hemisphere={}
    for hemi in ("north","south","equator"):
        rr=[r for r in rows if r["hemisphere"]==hemi]
        if rr:
            by_hemisphere[hemi]=stats(rr)
    phase_by_epoch={}
    for year in EPOCHS:
        rr=[r for r in rows if r["epoch_astronomical_year"]==year]
        phase_by_epoch[str(year)]={m:phase_control(rr,m) for m in MODELS}
    ayan_by_epoch={}
    for year in EPOCHS:
        rr=[r for r in rows if r["epoch_astronomical_year"]==year]
        ayan_by_epoch[str(year)]={
            "lahiri_deg":round(rr[0]["lahiri_ayanamsa_deg"],6),
            "raman_deg":round(rr[0]["raman_ayanamsa_deg"],6),
            "lahiri_unwrapped_deg":round(wrap180(rr[0]["lahiri_ayanamsa_deg"]),6),
            "raman_unwrapped_deg":round(wrap180(rr[0]["raman_ayanamsa_deg"]),6)}
    p19_reproduction=[r for r in rows if r["epoch_astronomical_year"]==2027
                      and r["latitude_deg"]>=0]
    summary={
        "experiment":"P20",
        "evidence_level":"E1 synthetic computational geometry only",
        "swisseph_version":swe.version,
        "ephemeris":"Moshier",
        "epoch_year_numbering":"astronomical year numbering; year 0 = 1 BCE",
        "date_label":"proleptic Gregorian computational labels, not historical local calendar claims",
        "epochs":list(EPOCHS),
        "latitudes_deg":list(LATITUDES),
        "longitude_deg":LON,
        "local_time":"UTC at 0E = local mean solar time; samples 00,02,...22",
        "solar_targets_deg":[1.0,91.0,181.0,271.0],
        "date_rule":"solve exact tropical solar-longitude crossing; sample from next Greenwich midnight",
        "jie_month_rule":"315deg tropical longitude starts Yin; +30deg each month",
        "bazi_formula":"(14 - monthOrdinal - hourOrdinal) mod 12; Yin=1,...,Chou=12",
        "branch_sign_mapping":"Aries=戌, Taurus=酉, Gemini=申, Cancer=未, Leo=午, Virgo=巳, Libra=辰, Scorpio=卯, Sagittarius=寅, Capricorn=丑, Aquarius=子, Pisces=亥",
        "sidereal_models":"dynamic Lahiri and dynamic Raman; fixed-2027-Lahiri is a constant-offset null, not a fixed-star zodiac",
        "fixed_2027_lahiri_ayanamsa_deg":fixed_ayan,
        "n_rows":len(rows),
        "overall":stats(rows),
        "by_epoch":by_epoch,
        "by_latitude":by_latitude,
        "by_solar_quadrant":by_quadrant,
        "by_hemisphere":by_hemisphere,
        "phase_controls_by_epoch":phase_by_epoch,
        "ayanamsa_by_epoch":ayan_by_epoch,
        "p19_reproduction_2027_lat0_to55":{
            "n":len(p19_reproduction),
            "dynamic_lahiri_hits":sum(r["dynamic_lahiri_hit"] for r in p19_reproduction),
            "tropical_hits":sum(r["tropical_hit"] for r in p19_reproduction),
            "dynamic_raman_hits":sum(r["dynamic_raman_hit"] for r in p19_reproduction)},
        "date_map_2027":{k:v for k,v in date_map.items() if k.startswith("2027:")},
        "validation":validation,
        "limitations":[
            "The rows are a deterministic synthetic grid, not independent birth charts.",
            "The fixed 2027 Lahiri offset is a phase-control null, not a historical sidereal zodiac.",
            "Swiss default Delta-T is used for ancient solar-longitude roots; ancient clock chronology is not claimed.",
            "The independent horizon solver shares Swiss sidereal time and Delta-T input; it independently checks the spherical ecliptic/horizon intersection, not the time-scale kernel.",
            "No E3 historical blind test, E4 multi-fingerprint, or E5 transmission evidence is added."
        ]
    }
    return summary,rows

class P20Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.summary,cls.rows=build()
    def test_grid_size_and_axes(self):
        self.assertEqual(len(self.rows),2688)
        self.assertEqual(set(r["epoch_astronomical_year"] for r in self.rows),set(EPOCHS))
        self.assertEqual(set(r["latitude_deg"] for r in self.rows),set(LATITUDES))
        self.assertEqual(set(r["hour_utc_local_mean_solar"] for r in self.rows),set(HOURS))
    def test_2027_exact_p19_reproduction(self):
        p=self.summary["p19_reproduction_2027_lat0_to55"]
        self.assertEqual(p,{"n":192,"dynamic_lahiri_hits":133,"tropical_hits":64,"dynamic_raman_hits":135})
        self.assertEqual(self.summary["date_map_2027"],{
            "2027:q1":[2027,3,22],"2027:q2":[2027,6,23],
            "2027:q3":[2027,9,25],"2027:q4":[2027,12,24]})
    def test_all_quadrants_keep_frozen_month(self):
        expected={"q1":2,"q2":5,"q3":8,"q4":11}
        for r in self.rows:
            self.assertEqual(r["month_ordinal_yin1_chou12"],expected[r["quadrant"]])
    def test_independent_horizon_geometry(self):
        self.assertLess(self.summary["validation"]["max_independent_geometry_difference_deg"],0.01)
    def test_sidereal_ayanamsa_subtraction(self):
        self.assertLess(self.summary["validation"]["max_lahiri_direct_subtraction_vs_swiss_deg"],0.01)
        self.assertLess(self.summary["validation"]["max_raman_direct_subtraction_vs_swiss_deg"],0.01)
    def test_cross_epoch_numeric_regression(self):
        self.assertEqual(
            (self.summary["overall"]["tropical_hits"],
             self.summary["overall"]["fixed_2027_lahiri_hits"],
             self.summary["overall"]["dynamic_lahiri_hits"],
             self.summary["overall"]["dynamic_raman_hits"]),
            (929,1750,1344,1339))
        expected_lahiri={"-1000":42,"0":91,"500":161,"1000":222,
                         "1500":226,"2000":222,"2027":219,"2500":161}
        for year,hits in expected_lahiri.items():
            self.assertEqual(self.summary["by_epoch"][year]["dynamic_lahiri_hits"],hits)
    def test_north_south_mirror_counts(self):
        for abs_lat in (20.0,40.0,55.0):
            north=[r for r in self.rows if r["latitude_deg"]==abs_lat]
            south=[r for r in self.rows if r["latitude_deg"]==-abs_lat]
            for model in MODELS:
                nh=sum(r[model+"_hit"] for r in north)
                sh=sum(r[model+"_hit"] for r in south)
                self.assertLessEqual(abs(nh-sh),5)
    def test_p19_fixed_offset_is_constant_and_ayanamsa_unwrap(self):
        vals=[self.summary["ayanamsa_by_epoch"][str(y)]["lahiri_unwrapped_deg"] for y in EPOCHS]
        self.assertEqual(vals,sorted(vals))
        self.assertAlmostEqual(self.summary["fixed_2027_lahiri_ayanamsa_deg"],24.237324865858,6)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--test",action="store_true")
    parser.add_argument("--output",default=None,help="write full JSON rows")
    args=parser.parse_args()
    if args.test:
        result=unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(P20Tests))
        raise SystemExit(0 if result.wasSuccessful() else 1)
    summary,rows=build()
    if args.output:
        with open(args.output,"w",encoding="utf-8") as f:
            json.dump({"summary":summary,"records":rows},f,ensure_ascii=False,indent=2)
        print(f"wrote {args.output}: {len(rows)} records")
    else:
        print(json.dumps(summary,ensure_ascii=False,indent=2))
