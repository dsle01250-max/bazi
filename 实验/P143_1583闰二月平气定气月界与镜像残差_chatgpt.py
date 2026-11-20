#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P143 B01/D01/D02: 1583 & 2023 leap-second-month solar-boundary audit.

REQUIRES pyswisseph / Swiss Ephemeris 2.10.03, Moshier mode.
All date labels are proleptic Gregorian; 12:00 Local Mean Solar Time
at east longitude 120° = UT 04:00 by construction, NOT Ming civil clocks.
The flat-24 mean-term proxy is anchored at a MODERN ASTRONOMICAL
winter solstice, NOT an authentic Ming 大统历 term epoch/气应.
This is an E1 counterfactual comparator, not original-chart E3 validation.
Run: python P143_1583闰二月平气定气月界与镜像残差_chatgpt.py
"""
from datetime import date, timedelta
from collections import Counter
import json
import unittest
import swisseph as swe

BRANCHES="子丑寅卯辰巳午未申酉戌亥"
EPHFLAG=swe.FLG_MOSEPH
SAMPLES=(
    (1583,date(1583,3,24),date(1583,4,22),1582),
    (2023,date(2023,3,22),date(2023,4,20),2022)
)
LMT_EAST_DEGREES=120.0
LMT_NOON=12.0
UT_HOUR=LMT_NOON-LMT_EAST_DEGREES/15.0
TROPICAL_YEAR_TOY=365.2425

def jd_greg(day,ut_hour=0.0):
    if not isinstance(day,date):
        raise ValueError("requires date with proleptic Gregorian label")
    return swe.julday(day.year,day.month,day.day,ut_hour,swe.GREG_CAL)

def longitude_ut(julian_day_ut):
    result,retflag=swe.calc_ut(julian_day_ut,swe.SUN,EPHFLAG)
    if not (retflag & swe.FLG_MOSEPH):
        raise ValueError("Moshier ephemeris flag not actually used")
    return result[0]%360.0

def find_crossing(target,lo,hi):
    """Only for brackets not crossing the 0/360 longitude wrap."""
    a,b=jd_greg(lo),jd_greg(hi)
    if not (longitude_ut(a)<target<longitude_ut(b)):
        raise ValueError("strictly increasing solar longitude root needs a real bracket")
    for _ in range(54):
        mid=(a+b)/2
        if longitude_ut(mid)<target:
            a=mid
        else:
            b=mid
    return (a+b)/2

def branch_from_palace(idx):
    return BRANCHES[idx%12]

def two_competing_solar_boundaries(year,winter_year):
    true_q=find_crossing(15.0,date(year,4,3),date(year,4,7))
    winter_true=find_crossing(270.0,date(winter_year,12,19),
                              date(winter_year,12,25))
    # 7 mean steps after solstice: 小寒 / 大寒 / 立春 / 雨水 /
    # 惊蛰 / 春分 / 清明. This is intentionally not Ming 历元推步.
    mean_toy=winter_true+7*TROPICAL_YEAR_TOY/24
    return true_q,mean_toy,winter_true

def solar_month_at_jd(jd_ut):
    lam=longitude_ut(jd_ut)
    return 1+int(((lam-315.0)%360.0)//30.0)

def sanming_ming(month,h):
    return (4-month-h)%12

def ziwei_shen(month,h):
    return (month+1+h)%12

def row_for_day(d,daynum,true_q,mean_q,h=5):
    ut_noon=jd_greg(d,UT_HOUR)
    m_true=solar_month_at_jd(ut_noon)
    if m_true not in (2,3):
        raise ValueError("invalid sample range: true solar month not 2/3")
    m_mean=2 if ut_noon<mean_q else 3
    m_half=2 if daynum<=15 else 3
    m_ziwei=3 # The conditional natal rule for leap second month.
    zs=ziwei_shen(m_ziwei,h)
    return {
      "lunar_day":daynum,"gregorian_label":d.isoformat(),
      "local_mean_solar_time":"12:00 at 120E",
      "sun_longitude_at_noon_deg":round(longitude_ut(ut_noon),8),
      "ziwei_natal_effective_month_conditional":m_ziwei,
      "candidate_sanming_months":{"literal_leap2":2,"ziwei_next_month":3,
         "true_solar_jie":m_true,"mean_term_proxy":m_mean,"natal_half_candidate":m_half},
      "bazi_ming_true_jie":branch_from_palace(sanming_ming(m_true,h)),
      "bazi_ming_mean_proxy":branch_from_palace(sanming_ming(m_mean,h)),
      "ziwei_shen":branch_from_palace(zs),
      "mirror_residuals":{
         "literal_leap2":(sanming_ming(2,h)+zs-5)%12,
         "ziwei_next_month":(sanming_ming(3,h)+zs-5)%12,
         "true_solar_jie":(sanming_ming(m_true,h)+zs-5)%12,
         "mean_term_proxy":(sanming_ming(m_mean,h)+zs-5)%12},
      "mean_equals_half":m_mean==m_half,
      "true_equals_half":m_true==m_half
    }

def audit_year(year,start,end,winter_year):
    days=(end-start).days
    if days!=29:
        raise ValueError("leap lunar month here must be independently bounded at 29 days")
    true_q,mean_q,winter_true=two_competing_solar_boundaries(year,winter_year)
    rows=[row_for_day(start+timedelta(days=i),i+1,true_q,mean_q)
          for i in range(days)]
    diffs=[r["lunar_day"] for r in rows
           if r["candidate_sanming_months"]["true_solar_jie"] !=
              r["candidate_sanming_months"]["mean_term_proxy"]]
    return {
      "year":year,"lunar_label":"閏二月","first_lunar_day":start.isoformat(),
      "next_lunar_month_start":end.isoformat(),
      "n_days":days,"fixed_local_time":"120E LMT noon = UT04",
      "solstice_true_root_jd_ut":round(winter_true,9),
      "qingming_true_lambda15_root_jd_ut":round(true_q,9),
      "qingming_mean_toy_root_jd_ut":round(mean_q,9),
      "toy_offset_days_from_true":round(mean_q-true_q,8),
      "early_true_solar_month_2":sum(r["candidate_sanming_months"]["true_solar_jie"]==2 for r in rows),
      "early_mean_proxy_month_2":sum(r["candidate_sanming_months"]["mean_term_proxy"]==2 for r in rows),
      "true_vs_half_matches":sum(r["true_equals_half"] for r in rows),
      "mean_proxy_vs_half_matches":sum(r["mean_equals_half"] for r in rows),
      "difference_lunar_days_true_vs_mean":diffs,
      "n_mirror_residual_true_one":sum(r["mirror_residuals"]["true_solar_jie"]==1 for r in rows),
      "n_mirror_residual_mean_one":sum(r["mirror_residuals"]["mean_term_proxy"]==1 for r in rows),
      "rows":rows
    }

def report():
    audits=[audit_year(*args) for args in SAMPLES]
    return {
      "experiment":"P143","evidence_grade":"E1_COMPUTATIONAL_COUNTERFACTUAL",
      "software":{"swisseph_version":swe.version,"ephemeris_flag":"MOSEPH",
                  "calendar_labels":"proleptic Gregorian",
                  "solar_longitude":"apparent tropical geocentric by calc_ut default"},
      "rule_sources":{"三命通会_论坐命宫":"monthly ordinal m, NO EXPLICIT leap or jie boundary in this clause",
       "明刊七卷_安身命例":"for intercalary month, next month for natal ming/shen",
       "明大统历":"mean qi used, but historical epoch and timing are NOT reproduced by this toy",
       "现代二十四节气":"solar ecliptic longitude crossings at 15deg intervals"},
      "formula":{"bazi_ming":"B=(4-mB-hB)mod12",
                 "ziwei_shen":"S=(mZ+1+hZ)mod12",
                 "mirror_residual":"B+S-5=(mZ-mB)+(hZ-hB) mod12"},
      "boundary_control":{"LMT":"longitude +120E; local noon UTC04 assumed",
                          "historic_legal_clock":"UNKNOWN",
                          "Ming_official_mean_qi":"NOT_CALCULATED",
                          "winter_anchor":"modern true solar winter solstice, NOT Ming qi-ying"},
      "audits":audits,
      "target_original_jinshi_chart_frame":None,
      "original_ming_almanac_1583_book_06316":"NOT_READ",
      "inference_ban":["Do not assert 三命通会 论坐命宫 used solar jie month",
                       "Do not equate modern true longitude or toy mean to Ming Daitong mean qi",
                       "One matched leap month cannot establish origin of a half-month policy",
                       "2023 negative control is modern and not a historical adoption test",
                       "P142 144-cell symmetry still correct only on identical input ordinals",
                       "No E3/E4/E5 historical validation or source transmission upgraded"]
    }

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a1583=audit_year(*SAMPLES[0])
        cls.a2023=audit_year(*SAMPLES[1])
    def test_ephemeris_mode(self):
        _,f=swe.calc_ut(jd_greg(date(1583,4,5),4),swe.SUN,EPHFLAG)
        self.assertTrue(f&swe.FLG_MOSEPH)
    def test_both_months_29(self):
        self.assertEqual((self.a1583["n_days"],self.a2023["n_days"]),(29,29))
    def test_1583_true_boundary(self):
        self.assertEqual(swe.revjul(self.a1583["qingming_true_lambda15_root_jd_ut"],swe.GREG_CAL)[:3],(1583,4,5))
    def test_1583_proxy_boundary(self):
        self.assertEqual(swe.revjul(self.a1583["qingming_mean_toy_root_jd_ut"],swe.GREG_CAL)[:3],(1583,4,7))
    def test_1583_true_toy_gap(self):
        self.assertGreater(self.a1583["toy_offset_days_from_true"],2.0)
        self.assertLess(self.a1583["toy_offset_days_from_true"],2.3)
    def test_1583_true_before_term_count(self):
        self.assertEqual(self.a1583["early_true_solar_month_2"],13)
    def test_1583_proxy_before_term_count(self):
        self.assertEqual(self.a1583["early_mean_proxy_month_2"],15)
    def test_1583_boundary_discriminator(self):
        self.assertEqual(self.a1583["difference_lunar_days_true_vs_mean"],[14,15])
    def test_1583_toy_vs_half(self):
        self.assertEqual(self.a1583["mean_proxy_vs_half_matches"],29)
    def test_1583_true_vs_half(self):
        self.assertEqual(self.a1583["true_vs_half_matches"],27)
    def test_2023_nonuniversal_toy(self):
        self.assertEqual((self.a2023["mean_proxy_vs_half_matches"],
                          self.a2023["true_vs_half_matches"]),(27,28))
    def test_2023_early_counts(self):
        self.assertEqual((self.a2023["early_true_solar_month_2"],
                          self.a2023["early_mean_proxy_month_2"]),(14,17))
    def test_1583_day14(self):
        r=self.a1583["rows"][13]
        self.assertEqual((r["gregorian_label"],r["candidate_sanming_months"]["true_solar_jie"],
                          r["candidate_sanming_months"]["mean_term_proxy"]),("1583-04-06",3,2))
    def test_1583_day15(self):
        r=self.a1583["rows"][14]
        self.assertEqual((r["gregorian_label"],r["mirror_residuals"]["true_solar_jie"],
                          r["mirror_residuals"]["mean_term_proxy"]),("1583-04-07",0,1))
    def test_1583_day16(self):
        r=self.a1583["rows"][15]
        self.assertEqual((r["mirror_residuals"]["true_solar_jie"],
                          r["mirror_residuals"]["mean_term_proxy"]),(0,0))
    def test_literal_month_residual_all_days(self):
        self.assertTrue(all(r["mirror_residuals"]["literal_leap2"]==1 for r in self.a1583["rows"]))
    def test_next_month_residual_all_days(self):
        self.assertTrue(all(r["mirror_residuals"]["ziwei_next_month"]==0 for r in self.a1583["rows"]))
    def test_lmt_noon_palace(self):
        r=self.a1583["rows"][0]
        self.assertEqual((r["bazi_ming_true_jie"],r["ziwei_shen"]),("酉","酉"))
        self.assertEqual(r["mirror_residuals"]["true_solar_jie"],1)
    def test_solar_term_discontinuous_same_day(self):
        # 1583 Apr 5: LMT noon is before solar longitude 15 crossing;
        # LMT 20:00 is after. No historical clock interpretation implied.
        d=date(1583,4,5)
        before=jd_greg(d,12-8)
        after=jd_greg(d,20-8)
        self.assertEqual((solar_month_at_jd(before),solar_month_at_jd(after)),(2,3))
    def test_crossing_wrong_bracket_is_rejected(self):
        with self.assertRaises(ValueError):
            find_crossing(15.0,date(1583,4,6),date(1583,4,7))
    def test_historical_source_not_claimed(self):
        self.assertEqual(report()["boundary_control"]["Ming_official_mean_qi"],"NOT_CALCULATED")

if __name__=="__main__":
    tests=unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(Tests))
    if not tests.wasSuccessful():raise SystemExit(1)
    print(json.dumps(report(),ensure_ascii=False,indent=2))
