#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P28: Ouyang Xiu dawn temporal-register candidate, standard-library only.

This is an interface/source-criticism experiment, NOT an E3 proof that
Song Ziping universally changed day at 子初.
"""
import json
import unittest

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
SEX=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]

def idx(x):
    return SEX.index(x)

def shift(x,n):
    return SEX[(idx(x)+n)%60]

def hour_pillar(day_stem,hour_branch):
    h=BRANCHES.index(hour_branch)
    return STEMS[(2*(STEMS.index(day_stem)%5)+h)%10]+hour_branch

def lunar_day_from_month_start(month_start,lunar_day):
    return shift(month_start,lunar_day-1)

def run():
    record_day=lunar_day_from_month_start("乙未",21)
    same_hour=hour_pillar(record_day[0],"寅")
    technical_day=shift(record_day,1)
    technical_hour=hour_pillar(technical_day[0],"寅")

    assert record_day=="乙卯"
    assert same_hour=="戊寅"
    assert technical_day=="丙辰"
    assert technical_hour=="庚寅"

    return {
      "experiment":"P28",
      "record_source":{
        "lunar_date":"景德四年六月二十一日",
        "hour":"寅",
        "month_start":"乙未",
        "computed_record_day":record_day
      },
      "transmitted_WuxingJingji":{
        "pillars":["丁未","丁未","丙辰","庚寅"],
        "source_note":"紫虚局"
      },
      "models":{
        "record_equals_technical":{
          "day":record_day,
          "hour":same_hour,
          "matches_transmitted_day_hour":False
        },
        "technical_plus_one":{
          "day":technical_day,
          "hour":technical_hour,
          "matches_transmitted_day_hour":True
        }
      },
      "decision":{
        "temporal_register_interface_required":True,
        "source_independence":"UNRESOLVED",
        "historical_blind_test":"NOT_E3",
        "direct_transmission_from_Japanese_Sukuyodo":"NOT_ESTABLISHED"
      }
    }

class T(unittest.TestCase):
    def test_record_day(self):
        self.assertEqual(lunar_day_from_month_start("乙未",21),"乙卯")
    def test_same_day_hour(self):
        self.assertEqual(hour_pillar("乙","寅"),"戊寅")
    def test_plus_one(self):
        self.assertEqual(shift("乙卯",1),"丙辰")
        self.assertEqual(hour_pillar("丙","寅"),"庚寅")
    def test_not_fake_E3(self):
        self.assertEqual(run()["decision"]["historical_blind_test"],"NOT_E3")

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
    unittest.main()
