#!/usr/bin/env python3
"""P18 inverse audit of the historical five-chart Ascendant positions.

Source: 凭证/04_五盘交叉验证纪要_v3_伪规律撤回.md
Dependency: pyswisseph 2.10.03; Python 3.9+ tzdata Asia/Shanghai.
Inverse offsets are counterfactual, NEVER modifications to birth records.
"""
import datetime as dt
import json
import unittest
from zoneinfo import ZoneInfo
import swisseph as swe

LAT, LON = 39.9042, 116.4074  # assumed Beijing centre, not original metadata
TZ = ZoneInfo("Asia/Shanghai")
# Degree precision: ld and B arcminute; the three others approximate integer.
CASES = (
    ("ld", (1987,10,12,6,50), 183+8/60, "辰"),
    ("lwy",(1988,3,22,13,30), 97.0, "未"),
    ("A",  (2026,4,27,4,30), 350.0, "亥"),
    ("B",  (2026,5,27,4,30), 33+48/60, "戌"),
    ("C",  (2026,6,27,10,30), 139.0, "午"),
)
BRANCHES = ("戌","酉","申","未","午","巳","辰","卯","寅","丑","子","亥")

def circular_diff(a, b):
    return (a-b+180)%360-180

def civil_jd(parts):
    utc=dt.datetime(*parts,tzinfo=TZ).astimezone(dt.timezone.utc)
    return swe.julday(utc.year,utc.month,utc.day,
                      utc.hour + utc.minute/60 + utc.second/3600)

def asc(jd, lat=LAT, lon=LON, hsys=b"P"):
    return swe.houses_ex(jd,lat,lon,hsys=hsys,flags=swe.FLG_SIDEREAL)[1][0]%360

def inverse_minutes(jd, target):
    left,right=-60.0,60.0
    assert circular_diff(asc(jd+left/1440),target)<0
    assert circular_diff(asc(jd+right/1440),target)>0
    for _ in range(44):
        middle=(left+right)/2
        if circular_diff(asc(jd+middle/1440),target)<0: left=middle
        else: right=middle
    return (left+right)/2

def compute():
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    out=[]
    for name,parts,old,formula in CASES:
        jd=civil_jd(parts)
        new=asc(jd)
        eot=swe.time_equ(jd)*1440  # equation of time = LAT - LMT
        lon_corr=(LON-120)*4       # 120 degrees East is UTC+8 meridian
        rows=dict(
            id=name, clock="%04d-%02d-%02d %02d:%02d"%parts,
            old_angle_deg=round(old,6),
            old_precision="arcminute" if name in ("ld","B") else "approx_one_degree",
            lahiri_angle_deg=round(new,6),
            residual_old_minus_lahiri_deg=round(circular_diff(old,new),6),
            counterfactual_clock_offset_min=round(inverse_minutes(jd,old),3),
            equation_of_time_LAT_minus_LMT_min=round(eot,3),
            longitude_correction_min=round(lon_corr,3),
            apparent_minus_civil_min=round(eot+lon_corr,3),
            eot_only_naive_angle_deg=round(asc(jd+eot/1440),6),
            solar_corrected_time_naively_used_as_civil_angle_deg=round(asc(jd+(eot+lon_corr)/1440),6),
            house_system_asc_span_deg=round(max(asc(jd,hsys=h) for h in (b"P",b"E",b"O"))-
                                           min(asc(jd,hsys=h) for h in (b"P",b"E",b"O")),9),
            formula_branch=formula,
            calculated_asc_branch=BRANCHES[int(new//30)]
        )
        out.append(rows)
    residuals=[r["residual_old_minus_lahiri_deg"] for r in out]
    return dict(experiment="P18",swisseph=swe.version,latitude=LAT,longitude=LON,
                timezone="Asia/Shanghai",
                residual_span_deg=round(max(residuals)-min(residuals),6),
                minimax_residual_for_common_angular_shift_deg=round((max(residuals)-min(residuals))/2,6),
                single_uniform_clock_shift_satisfies_all=False,
                cases=out, 
                qualifier="Old approximate degrees are rounded. No original time/place/ayanamsa settings recovered.")

class Regression(unittest.TestCase):
    def test_fixed_cases(self):
        rows=compute()["cases"]
        self.assertAlmostEqual(rows[0]["lahiri_angle_deg"],179.35971,3)
        self.assertAlmostEqual(rows[3]["lahiri_angle_deg"],33.80217,3)
        self.assertEqual([x["calculated_asc_branch"] for x in rows],
                         ["巳","未","亥","酉","午"])
    def test_reverse_shifts_have_opposite_signs(self):
        rows=compute()["cases"]
        self.assertGreater(rows[0]["counterfactual_clock_offset_min"],18)
        self.assertLess(rows[1]["counterfactual_clock_offset_min"],-13)
        self.assertLess(abs(rows[3]["counterfactual_clock_offset_min"]),0.1)
    def test_solar_time_not_a_free_clock_adjustment(self):
        rows=compute()["cases"]
        self.assertGreater(rows[0]["equation_of_time_LAT_minus_LMT_min"],13)
        self.assertLess(rows[1]["equation_of_time_LAT_minus_LMT_min"],-6)
        self.assertLess(rows[0]["apparent_minus_civil_min"],0)
        self.assertGreater(compute()["residual_span_deg"],6.0)
    def test_asc_independent_of_houses(self):
        for row in compute()["cases"]:
            self.assertLess(row["house_system_asc_span_deg"],1e-6)

if __name__=="__main__":
    import sys
    if "--test" in sys.argv:
        run=unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(Regression))
        raise SystemExit(0 if run.wasSuccessful() else 1)
    print(json.dumps(compute(),ensure_ascii=False,indent=2))
