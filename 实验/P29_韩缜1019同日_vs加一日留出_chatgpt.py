#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P29: Han Zhen 1019 same-day vs +1-day dawn discriminator.

The record side comes from the Han Zhuangmin family-biography tradition.
The technical chart side is printed in Sanming Tonghui under the impossible
literal label 'Han Qi chancellor'. Therefore identity is a hypothesis and the
experiment must remain NOT E3 until early-edition collation closes it.
"""
import json
import unittest

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
SEX=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]

def idx(x): return SEX.index(x)
def shift(x,n): return SEX[(idx(x)+n)%60]

def hour_pillar(day_stem,hour_branch):
    h=BRANCHES.index(hour_branch)
    return STEMS[(2*(STEMS.index(day_stem)%5)+h)%10]+hour_branch

def run():
    # 1019 seventh-month day 1 = 丙辰
    record=shift("丙辰",8)
    same_hour=hour_pillar(record[0],"寅")
    next_day=shift(record,1)
    next_hour=hour_pillar(next_day[0],"寅")

    assert record=="甲子"
    assert same_hour=="丙寅"
    assert next_day=="乙丑"
    assert next_hour=="戊寅"

    transmitted=["己未","壬申","甲子","丙寅"]
    return {
      "experiment":"P29",
      "record":{
        "person":"韩缜/韩庄敏",
        "lunar_date":"天禧三年己未七月九日",
        "hour":"寅",
        "month_start":"丙辰",
        "record_day":record
      },
      "models":{
        "same_day":{"day":record,"hour":same_hour,
                    "matches_transmitted_day_hour":[record,same_hour]==transmitted[2:]},
        "plus_one":{"day":next_day,"hour":next_hour,
                    "matches_transmitted_day_hour":[next_day,next_hour]==transmitted[2:]}
      },
      "technical_witness":{
        "printed_label":"韩琦丞相",
        "pillars":transmitted,
        "literal_identity":"REFUTED_HAN_QI_BORN_1008",
        "Han_Zhen_correction":"HIGHLY_PLAUSIBLE_NOT_TEXTUALLY_PROVEN"
      },
      "decision":{
        "same_day":"CONDITIONAL_EXACT_MATCH",
        "universal_plus_one_at_yin":"CONDITIONAL_COUNTEREXAMPLE",
        "Ouyang_plus_one_generalization":"DOWNGRADED",
        "evidence":"E1 + E2/E2+ source-separated candidate; NOT E3"
      }
    }

class T(unittest.TestCase):
    def test_record(self):
        self.assertEqual(shift("丙辰",8),"甲子")
    def test_same_day(self):
        self.assertEqual(hour_pillar("甲","寅"),"丙寅")
        self.assertTrue(run()["models"]["same_day"]["matches_transmitted_day_hour"])
    def test_plus_one_fails(self):
        self.assertEqual(shift("甲子",1),"乙丑")
        self.assertEqual(hour_pillar("乙","寅"),"戊寅")
        self.assertFalse(run()["models"]["plus_one"]["matches_transmitted_day_hour"])
    def test_identity_guard(self):
        self.assertIn("NOT E3",run()["decision"]["evidence"])

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
    unittest.main()
