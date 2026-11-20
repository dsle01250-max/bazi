#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P116: textual solar-house/hour -> minggong cases; degree transfer is
CONDITIONAL cross-book reconstruction, NOT independently dated natal charts.
Sources: https://zh.wikisource.org/wiki/星命總括_(四庫全書本)
https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第567卷
"""
from decimal import Decimal as D
import json
import unittest

BRANCHES="子丑寅卯辰巳午未申酉戌亥"
CASES={
 "A":{"solar_house":"辰","solar_star":"角","solar_degree":D("0"),
      "hour":"子","recorded_minggong":"未","recorded_ming_star":"井",
      "recorded_ming_degree":D("18"),"source_start":("轸",D("10")),
      "source_first_width":D("17"),"destination_start":("井",D("8")),
      "destination_first_width":None,"destination_next_star":None},
 "B":{"solar_house":"寅","solar_star":"尾","solar_degree":D("9"),
      "hour":"午","recorded_minggong":"亥","recorded_ming_star":"室",
      "recorded_ming_degree":D("3"),"source_start":("尾",D("3")),
      "source_first_width":None,"destination_start":("危",D("12")),
      "destination_first_width":D("15"),"destination_next_star":"室"},
}
PROVENANCE={"birth_year":"NOT_ATTESTED","birth_place":"NOT_ATTESTED",
 "actual_historical_epoch_for_cross_book_transfer":"NOT_PROVEN",
 "first_book_original_page_collation":"OPEN",
 "full_independent_birth_chart_E3":"OPEN","remote_CI":"NOT_RUN",
 "P114_mingdu_model":"FROZEN_UNMODIFIED"}

def minggong(solar_house,hour):
    if solar_house not in BRANCHES or hour not in BRANCHES:
        raise ValueError("unknown branch")
    return BRANCHES[(BRANCHES.index(solar_house)+3-BRANCHES.index(hour))%12]

def solar_offset(case):
    start_star,start_degree=case["source_start"]
    if case["solar_star"]==start_star:
        delta=case["solar_degree"]-start_degree
    else:
        if case["source_first_width"] is None:
            raise ValueError("source mansion width required")
        delta=case["source_first_width"]-start_degree+case["solar_degree"]
    if delta<0: raise ValueError("negative solar offset")
    return delta

def transfer(case):
    delta=solar_offset(case)
    dest_star,dest_degree=case["destination_start"]
    first_span=None if case["destination_first_width"] is None else case["destination_first_width"]-dest_degree
    if first_span is None or delta<first_span:
        return dest_star,dest_degree+delta
    if not case["destination_next_star"]: raise ValueError("target mansion missing")
    return case["destination_next_star"],delta-first_span

def audit():
    rows={}
    for name,c in CASES.items():
        got=transfer(c)
        rec=(c["recorded_ming_star"],c["recorded_ming_degree"])
        rows[name]={
         "recorded_minggong":c["recorded_minggong"],
         "calculated_minggong":minggong(c["solar_house"],c["hour"]),
         "minggong_match":minggong(c["solar_house"],c["hour"])==c["recorded_minggong"],
         "solar_offset":str(solar_offset(c)),
         "conditional_predicted_mingdu":got[0]+str(got[1]),
         "book_mingdu":rec[0]+str(rec[1]),
         "conditional_degree_match":got==rec,
         "difference_in_same_star":str(rec[1]-got[1]) if rec[0]==got[0] else None}
    return {"text_cases":rows,
      "number_house_matches":sum(x["minggong_match"] for x in rows.values()),
      "number_conditional_degree_matches":sum(x["conditional_degree_match"] for x in rows.values()),
      "A_book_chen_palace_gloss_nine_degrees":9,
      "A_counterfactual_nine_degree_transfer":"井17",
      "P114_model_changed":False,"provenance":PROVENANCE}

class P116Tests(unittest.TestCase):
    def test_two_cases(self):self.assertEqual(len(CASES),2)
    def test_A_house(self):self.assertEqual(minggong("辰","子"),"未")
    def test_B_house(self):self.assertEqual(minggong("寅","午"),"亥")
    def test_A_offset(self):self.assertEqual(solar_offset(CASES["A"]),D("7"))
    def test_B_offset(self):self.assertEqual(solar_offset(CASES["B"]),D("6"))
    def test_A_prediction(self):self.assertEqual(transfer(CASES["A"]),("井",D("15")))
    def test_A_recorded(self):self.assertEqual((CASES["A"]["recorded_ming_star"],CASES["A"]["recorded_ming_degree"]),("井",D("18")))
    def test_A_residual(self):self.assertEqual(audit()["text_cases"]["A"]["difference_in_same_star"],"3")
    def test_B_prediction(self):self.assertEqual(transfer(CASES["B"]),("室",D("3")))
    def test_B_recorded(self):self.assertEqual((CASES["B"]["recorded_ming_star"],CASES["B"]["recorded_ming_degree"]),("室",D("3")))
    def test_B_no_patch(self):self.assertEqual(audit()["text_cases"]["B"]["difference_in_same_star"],"0")
    def test_no_global_plus_one(self):self.assertNotEqual((transfer(CASES["B"])[1]+D(1)),CASES["B"]["recorded_ming_degree"])
    def test_two_house_matches(self):self.assertEqual(audit()["number_house_matches"],2)
    def test_only_one_conditional_degree_match(self):self.assertEqual(audit()["number_conditional_degree_matches"],1)
    def test_text_gloss_nine_not_silent_update(self):self.assertEqual(audit()["A_counterfactual_nine_degree_transfer"],"井17")
    def test_no_assumed_birth_year(self):self.assertEqual(PROVENANCE["birth_year"],"NOT_ATTESTED")
    def test_no_assumed_birthplace(self):self.assertEqual(PROVENANCE["birth_place"],"NOT_ATTESTED")
    def test_no_E3_claim(self):self.assertEqual(PROVENANCE["full_independent_birth_chart_E3"],"OPEN")
    def test_epoch_mixing_guard(self):self.assertEqual(PROVENANCE["actual_historical_epoch_for_cross_book_transfer"],"NOT_PROVEN")
    def test_no_CI_claim(self):self.assertEqual(PROVENANCE["remote_CI"],"NOT_RUN")
    def test_frozen(self):self.assertFalse(audit()["P114_model_changed"])
    def test_invalid_hour(self):
        with self.assertRaises(ValueError):minggong("辰","?")
    def test_invalid_negative_offset(self):
        d=dict(CASES["B"]);d["solar_degree"]=D("1")
        with self.assertRaises(ValueError):solar_offset(d)

if __name__=="__main__":
    import sys
    if "--test" in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:print(json.dumps(audit(),ensure_ascii=False,indent=2))
