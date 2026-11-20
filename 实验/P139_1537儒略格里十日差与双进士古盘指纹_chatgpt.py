#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P139 E1 Julian/Gregorian conversion + distinct homonymous print-witness audit.
Source text is electronical transcription/secondary research, NOT Ming plate verification.
Python3 standard library; run this script directly to execute unit tests + JSON report.
"""
import json
import unittest

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
WITNESSES={
 "candidate_1536":{"title":"進士之命","qualifier":"陽男木三局",
   "fingerprint":"二十九、三十歲","other":"官至四品上","birth_source":"SECONDARY"},
 "distinct_homonym":{"title":"進士之命","qualifier":"陰男金四局",
   "fingerprint":"至五十四後方利達","other":"科權守照","birth_source":"UNOBSERVED"}
}
def jdn(y,m,d,kind):
    if kind not in ("Julian","Gregorian"):
        raise ValueError("calendar kind must be explicit")
    if not (y>0 and 1<=m<=12 and 1<=d<=31):
        raise ValueError("invalid date label")
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    p=d+(153*mm+2)//5+365*yy+yy//4
    return p-32083 if kind=="Julian" else p-yy//100+yy//400-32045

def gz_day(day_jdn):
    k=(day_jdn+49)%60
    return STEMS[k%10]+BRANCHES[k%12]

def gz_hour(day_gz,h):
    if len(day_gz)!=2 or day_gz[0] not in STEMS or day_gz[1] not in BRANCHES:
        raise ValueError("valid day ganzhi required")
    if h not in BRANCHES or len(h)!=1:
        raise ValueError("valid hour branch required")
    start=[0,2,4,6,8][STEMS.index(day_gz[0])%5]
    return STEMS[(start+BRANCHES.index(h))%10]+h

def chart_case(year_stem,month, hour="亥"):
    if year_stem not in ("丙","丁") or month not in (1,12):
        raise ValueError("experiment only handles pre-registered case models")
    i=2+month-1
    h=BRANCHES.index(hour)
    ming=BRANCHES[(i-h)%12]
    shen=BRANCHES[(i+h)%12]
    start={"丙":6,"丁":8}[year_stem]
    mg=STEMS[(start+(BRANCHES.index(ming)-2)%12)%10]+ming
    na,game={"庚寅":("松柏木",3),"辛卯":("松柏木",3),
             "癸卯":("金箔金",4)}[mg]
    return {"year_stem":year_stem,"chart_month":month,
            "ming":ming,"shen":shen,"ming_gz":mg,"nayin":na,
            "five_game":game,"male_year_is_yang":year_stem=="丙"}

def report():
    first=jdn(1537,1,12,"Julian")
    tenth=jdn(1537,1,21,"Julian")
    return {
      "experiment":"P139","evidence":"E1 dated arithmetic plus electronic text witnesses, NOT historical E3",
      "ming_shilu_roll_195":"嘉靖十五年閏十二月壬子朔；七日戊午",
      "birth_report_2012":"丙申年閏十二月初十日亥時",
      "day1":{"calendar":"Julian","label":"1537-01-12","JDN":first,"ganzhi":gz_day(first)},
      "day10":{"Julian":"1537-01-21","Gregorian":"1537-01-31",
         "JDN":tenth,"ganzhi":gz_day(tenth),"hour_ganzhi":gz_hour(gz_day(tenth),"亥")},
      "wrong_assumption":{"Gregorian_1537_01_21_day_ganzhi":gz_day(jdn(1537,1,21,"Gregorian"))},
      "homonyms":WITNESSES,
      "frozen_models":{
          "A_same_month_same_year":chart_case("丙",12),
          "B_next_month_no_year_roll":chart_case("丙",1),
          "C_next_month_with_year_roll_COUNTERFACTUAL":chart_case("丁",1)},
      "observational_limit":"Early day10 same-month and first-half-same-month hypotheses are equivalent",
      "source_status":"No exact seven-volume printed plate leaf numbered/read",
      "next":"Find the candidate labelled 陽男木三局 進士之命 in Ming volume six original scanned leaf; check date, hour, ming/shen and earlier 1581 捷覽 copy; seek day16+ independent leap-month chart."
    }

class Tests(unittest.TestCase):
    def test_day1(self):
        self.assertEqual((jdn(1537,1,12,"Julian"),gz_day(jdn(1537,1,12,"Julian"))),(2282459,"壬子"))
    def test_day7(self):
        self.assertEqual(gz_day(jdn(1537,1,18,"Julian")),"戊午")
    def test_day10(self):
        self.assertEqual(gz_day(jdn(1537,1,21,"Julian")),"辛酉")
    def test_two_calendar_labels(self):
        self.assertEqual(jdn(1537,1,21,"Julian"),jdn(1537,1,31,"Gregorian"))
    def test_gregorian_mistake(self):
        self.assertEqual(gz_day(jdn(1537,1,21,"Gregorian")),"辛亥")
    def test_ten_day_difference(self):
        self.assertEqual(jdn(1537,1,21,"Julian")-jdn(1537,1,21,"Gregorian"),10)
    def test_explicit_date_kind(self):
        with self.assertRaises(ValueError): jdn(1537,1,21,None)
    def test_hour_ganzhi(self):
        self.assertEqual(gz_hour("辛酉","亥"),"己亥")
    def test_distinct_homonyms(self):
        self.assertEqual(len(WITNESSES),2)
        self.assertNotEqual(WITNESSES["candidate_1536"]["qualifier"],WITNESSES["distinct_homonym"]["qualifier"])
    def test_same_month_model_A(self):
        x=chart_case("丙",12)
        self.assertEqual((x["ming"],x["shen"],x["ming_gz"],x["nayin"],x["five_game"]),("寅","子","庚寅","松柏木",3))
        self.assertTrue(x["male_year_is_yang"])
    def test_next_month_model_B(self):
        x=chart_case("丙",1)
        self.assertEqual((x["ming"],x["shen"],x["ming_gz"],x["five_game"]),("卯","丑","辛卯",3))
    def test_year_roll_counterfactual_model_C(self):
        x=chart_case("丁",1)
        self.assertEqual((x["ming"],x["shen"],x["ming_gz"],x["five_game"]),("卯","丑","癸卯",4))
        self.assertFalse(x["male_year_is_yang"])
    def test_early_month_observation_not_discriminative(self):
        self.assertEqual(chart_case("丙",12),chart_case("丙",12 if 10<=15 else 1))
    def test_1949_regression(self):
        self.assertEqual(jdn(1949,10,1,"Gregorian"),2433191)
        self.assertEqual(gz_day(2433191),"甲子")
    def test_evidence_stays_unverified(self):
        self.assertIn("NOT historical E3",report()["evidence"])

if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests))
    if not result.wasSuccessful(): raise SystemExit(1)
    print(json.dumps(report(),ensure_ascii=False,indent=2))
