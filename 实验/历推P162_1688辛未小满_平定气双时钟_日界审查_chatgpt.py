#!/usr/bin/env python3
# coding: utf-8
"""P162: 1688 proleptic-Gregorian calendar controls and two distinct Xiaoman clocks.

This is NOT evidence of a historical real person's natal chart (E3=0).
Source (separate digital carriers):
 - CText Kangxi 27-year fourth month: 4/21 癸亥 = 1688-05-20, 4/29 辛未 = 1688-05-28.
 - Gujin Tushu Jicheng art dian 697/698: 戊辰丁巳辛未庚寅, "後八日八萬".
 - A contemporary calculated calendar: Xiaoman ~1688-05-20 15:08 (UTC+8 assumed).
 - Independently run Swiss Ephemeris 2.10.03 Moshier fallback:
   Sun apparent tropical longitude 60 deg @ 1688-05-20 07:07:57.8 UT,
   270 deg @ 1687-12-21 13:54:11.0 UT.
 The latter two are MODERN EPHEMERIS estimates and are not Qing official
 Shixianli term times or a verified traditional mean-Qi epoch.
Run: python3 实验/历推P162_1688辛未小满_平定气双时钟_日界审查_chatgpt.py
"""
from datetime import datetime, date, timedelta
from fractions import Fraction as Q
import unittest

ZHI="子丑寅卯辰巳午未申酉戌亥"
GAN="甲乙丙丁戊己庚辛壬癸"
BIRTH_DAY=date(1688,5,28) # proleptic Gregorian, not Qing calendar itself
TRUE_XIAOMAN=date(1688,5,20)
TRUE_SUN_MODEL_TIME=datetime(1688,5,20,15,7,58)  # UT+8 clock, modern Moshier
PREVIOUS_TRUE_WINTER=datetime(1687,12,21,21,54,11)
FEN_PER_DAY=10000
YEAR_DAYS=Q(3652425,FEN_PER_DAY)
MEAN_QI_TERM_DAYS=YEAR_DAYS / 24
MEAN_10_TERM_DAYS=10*MEAN_QI_TERM_DAYS
HYPOTHETICAL_MEAN_XIAOMAN=PREVIOUS_TRUE_WINTER + timedelta(
    seconds=int(MEAN_10_TERM_DAYS*86400))
HYPOTHETICAL_PRINTED_EXTRA_1000_FEN=(
    HYPOTHETICAL_MEAN_XIAOMAN + timedelta(seconds=1000*86400//FEN_PER_DAY))
# Historic Qing actual 平气 epoch/冬至 not independently verified.
ORIGINAL_ELECTRONIC_XIAOMAN=Q("1522843.75")
FORMULA_XIAOMAN=Q("1521843.75")
ANCIENT_RECORDED_TIAN=188

def stem_branch_after_eight():
    # independent sequence sanity check only, anchored to CText May20 癸亥
    return GAN[(9+8)%10]+ZHI[(11+8)%12]

def complete_24h_intervals(start:datetime,end:datetime)->int:
    if not isinstance(start,datetime) or not isinstance(end,datetime):
        raise TypeError("use clock timestamps, not dates")
    if end<start: raise ValueError("negative interval")
    return (end-start)//timedelta(days=1)

def term_to_birth_counts(term:date, birth:date):
    if term>=birth:raise ValueError("birth must follow term")
    civil=(birth-term).days
    # Both endpoints inclusive -> civil+1;
    # one endpoint exclusive -> civil;
    # both endpoints exclusive -> civil-1.
    return {"civil_date_difference":civil,
            "inclusive_both":civil+1,
            "exclude_term_only":civil,
            "exclude_birth_only":civil,
            "exclude_both":civil-1}

def historical_day_fen_cycle(xiaoman_fen:Q, counted_days:int):
    if not isinstance(xiaoman_fen,Q) or not isinstance(counted_days,int):
        raise TypeError("strict numerical units")
    if counted_days<0:raise ValueError("negative count")
    total=Q(133235450)+Q(18262125)+xiaoman_fen+Q(counted_days*FEN_PER_DAY)
    rem=(total/FEN_PER_DAY)%720
    # TRUNCATION is a named hypothesis, not a proven printed rule.
    tian=int(rem)
    return {"rem":rem,"tian":tian,"di":tian%72,"ren":tian%12}

def sexagenary_hour_stem(day_stem:int,h:int)->int:
    if not 0<=day_stem<10 or not 0<=h<12:raise ValueError("day/hour")
    return (2*day_stem+h)%10

class P162Tests(unittest.TestCase):
    def test_calendar_span_and_cyclic_day(self):
        self.assertEqual((BIRTH_DAY-TRUE_XIAOMAN).days,8)
        self.assertEqual(stem_branch_after_eight(),"辛未")
        self.assertEqual(GAN[sexagenary_hour_stem(7,2)]+"寅","庚寅")
    def test_endpoints_8_does_not_fix_ancient_counts(self):
        self.assertEqual(term_to_birth_counts(TRUE_XIAOMAN,BIRTH_DAY),
                         {"civil_date_difference":8,"inclusive_both":9,
                          "exclude_term_only":8,"exclude_birth_only":8,
                          "exclude_both":7})
    def test_two_clocks_make_seven_and_six_full_elapsed_days(self):
        self.assertEqual(HYPOTHETICAL_MEAN_XIAOMAN,
                         datetime(1688,5,22,2,19,41))
        self.assertEqual(HYPOTHETICAL_PRINTED_EXTRA_1000_FEN,
                         datetime(1688,5,22,4,43,41))
        for h in (3,4,4):
            self.assertEqual(
                complete_24h_intervals(TRUE_SUN_MODEL_TIME,
                                       datetime(1688,5,28,h)),7)
            self.assertEqual(
                complete_24h_intervals(HYPOTHETICAL_MEAN_XIAOMAN,
                                       datetime(1688,5,28,h)),6)
        self.assertEqual(
          complete_24h_intervals(HYPOTHETICAL_PRINTED_EXTRA_1000_FEN,
                                 datetime(1688,5,28,4,0,0)),5)
        self.assertEqual(
          complete_24h_intervals(HYPOTHETICAL_PRINTED_EXTRA_1000_FEN,
                                 datetime(1688,5,28,4,59,59)),6)
    def test_all_six_competing_inputs_without_posthoc_choice(self):
        expectation={
          (True,8):(190,46,10),(False,8):(189,45,9),
          (True,7):(189,45,9),(False,7):(188,44,8),
          (True,6):(188,44,8),(False,6):(187,43,7)}
        for (printed,days),expected in expectation.items():
            inp=ORIGINAL_ELECTRONIC_XIAOMAN if printed else FORMULA_XIAOMAN
            val=historical_day_fen_cycle(inp,days)
            self.assertEqual((val["tian"],val["di"],val["ren"]),expected)
        self.assertNotEqual(
          historical_day_fen_cycle(ORIGINAL_ELECTRONIC_XIAOMAN,8)["tian"],
          ANCIENT_RECORDED_TIAN)
    def test_mean_qi_vs_electronic_anomaly(self):
        self.assertEqual(YEAR_DAYS,Q("365.2425"))
        self.assertEqual(MEAN_10_TERM_DAYS,Q("152.184375"))
        self.assertEqual(ORIGINAL_ELECTRONIC_XIAOMAN-FORMULA_XIAOMAN,
                         Q(1000))
        self.assertEqual((ORIGINAL_ELECTRONIC_XIAOMAN-
                          FORMULA_XIAOMAN)/FEN_PER_DAY,Q("0.1"))
    def test_clock_uncertainty_not_birth_attestation(self):
        self.assertEqual(TRUE_SUN_MODEL_TIME.date(),TRUE_XIAOMAN)
        self.assertEqual((BIRTH_DAY-TRUE_XIAOMAN).days,8)
        # G1 is public didactic text; the second hypothetical is NOT a
        # historical Qing official solar term or original natal-chart E3.
if __name__=="__main__":
    unittest.main(verbosity=2)
