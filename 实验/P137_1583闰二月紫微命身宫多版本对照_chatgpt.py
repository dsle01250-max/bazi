#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P137 B01/D01: deterministic leap-month chart-input policy comparison.

E1 algebraic audit; Ming printed source stanza is currently supported by
electronic transcription and archival bibliographic metadata, not checked
against the exact image leaf. Source editions must not be merged.
Python3 standard library. Run directly for unit tests and JSON results.
"""
from datetime import date, timedelta
import json
import unittest

HOUR_BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
PALACES_FROM_YIN = "寅卯辰巳午未申酉戌亥子丑"
WANLI_11_LEAP_TWO_START = date(1583,3,24)
WANLI_11_MONTH_THREE_START = date(1583,4,22)
WANLI_11_LEAP_TWO_LENGTH = (WANLI_11_MONTH_THREE_START -
                           WANLI_11_LEAP_TWO_START).days
POLICIES = ("next_all", "same_all", "half_1_to_15",
            "half_1_to_14", "half_boundary_ambiguous")

def effective_month(month, day, length, policy):
    if type(month) is not int or type(day) is not int or type(length) is not int:
        raise TypeError("month/day/length must be integers")
    if not 1 <= month <= 12 or not 1 <= day <= length or length not in (29,30):
        raise ValueError("invalid bounded lunar month/day")
    if policy not in POLICIES:
        raise ValueError("unknown leap-month policy; no silent default")
    if policy == "same_all":
        m = month
    elif policy == "next_all":
        m = month+1
    elif policy == "half_1_to_15":
        m = month if day <= 15 else month+1
    elif policy == "half_1_to_14":
        m = month if day < 15 else month+1
    else:
        if day == 15:
            raise ValueError("day-15 boundary ambiguous until original edition fixed")
        m = month if day < 15 else month+1
    if m == 13:
        raise ValueError("leap-12->month-13 requires an explicit year/month convention")
    return m

def palace_pair(month, hour_branch):
    if type(month) is not int or not 1 <= month <= 12:
        raise ValueError("expected chart effective month 1..12")
    if hour_branch not in HOUR_BRANCHES or len(hour_branch) != 1:
        raise ValueError("explicit sexagenary hour branch required")
    month_start = month-1
    k = HOUR_BRANCHES.index(hour_branch)
    return (PALACES_FROM_YIN[(month_start-k)%12],
            PALACES_FROM_YIN[(month_start+k)%12])

def chart_candidate(year, month, leap, day, hour_branch, policy):
    if (year, month, leap) != (1583,2,True):
        raise ValueError("this audit fixes the Wanli-11 leap-second-month window")
    effective = effective_month(month,day,WANLI_11_LEAP_TWO_LENGTH,policy)
    ming,shen = palace_pair(effective,hour_branch)
    return {"calendar_year":year, "calendar_month":month, "calendar_leap":leap,
            "calendar_day":day, "gregorian_label":(
                WANLI_11_LEAP_TWO_START+timedelta(days=day-1)).isoformat(),
            "chart_month_ordinal":effective, "hour_branch":hour_branch,
            "ming_branch":ming, "shen_branch":shen, "policy":policy}

def run():
    table=[]
    for day in (1,14,15,16,29):
        record={"day":day, "proleptic_gregorian":(
            WANLI_11_LEAP_TWO_START+timedelta(days=day-1)).isoformat(),
            "fixed_hour_branch":"巳","models":{}}
        for policy in POLICIES:
            try:
                p=chart_candidate(1583,2,True,day,"巳",policy)
                record["models"][policy]={
                    "chart_month":p["chart_month_ordinal"],
                    "ming":p["ming_branch"],"shen":p["shen_branch"]}
            except ValueError as e:
                record["models"][policy]={"status":"UNRESOLVED","reason":str(e)}
        table.append(record)
    return {"experiment":"P137/B01-D01",
            "evidence":"E1 symbolic policy comparison, not E3 historical chart validation",
            "window":"Wanli 11 leap-2 1583-03-24..1583-04-21",
            "days_in_window":WANLI_11_LEAP_TWO_LENGTH,
            "book_ming_edition_rule":"next_all",
            "source_status":"Ming print catalog + mirrored transcription; original rule-page leaf NOT independently checked",
            "other_policy_source":"Wang Caishan Doushu Xuanwei 1935 edition via secondary 2012 quote; original wording NOT checked",
            "day_15_boundary":"two explicit alternatives; no backfilled universal rule",
            "tests":table,
            "limitations":["A Ming-printed undated edition is NOT a 1583 manuscript",
                           "Hour branch is supplied, not calculated from an unknown historical clock system",
                           "Chart-effective month is NOT the historical lunisolar calendar month",
                           "No ancient completed birth chart or historically blind target"]}
class P137Tests(unittest.TestCase):
    def test_length_29(self):
        self.assertEqual(WANLI_11_LEAP_TWO_LENGTH,29)
    def test_four_sample_dates(self):
        for k,g in ((1,"1583-03-24"),(15,"1583-04-07"),
                    (16,"1583-04-08"),(29,"1583-04-21")):
            self.assertEqual(chart_candidate(1583,2,True,k,"巳","next_all")["gregorian_label"],g)
    def test_ming_same_vs_next(self):
        self.assertEqual(palace_pair(2,"巳"),("戌","申"))
        self.assertEqual(palace_pair(3,"巳"),("亥","酉"))
    def test_ming_next_rule_whole_month(self):
        for d in range(1,30):
            x=chart_candidate(1583,2,True,d,"巳","next_all")
            self.assertEqual((x["chart_month_ordinal"],x["ming_branch"],x["shen_branch"]),(3,"亥","酉"))
    def test_prev_all_rule_whole_month(self):
        for d in range(1,30):
            self.assertEqual(palace_pair(effective_month(2,d,29,"same_all"),"巳"),("戌","申"))
    def test_mid_month_split(self):
        self.assertEqual(effective_month(2,15,29,"half_1_to_15"),2)
        self.assertEqual(effective_month(2,16,29,"half_1_to_15"),3)
        self.assertEqual(effective_month(2,15,29,"half_1_to_14"),3)
    def test_day15_ambiguous(self):
        with self.assertRaisesRegex(ValueError,"ambiguous"):
            effective_month(2,15,29,"half_boundary_ambiguous")
    def test_no_invalid_length_or_day(self):
        for day in (0,30,31):
            with self.assertRaises(ValueError):
                chart_candidate(1583,2,True,day,"巳","next_all")
    def test_no_leap12_year_rollover(self):
        with self.assertRaisesRegex(ValueError,"leap-12"):
            effective_month(12,1,29,"next_all")
    def test_no_auto_policy(self):
        with self.assertRaises(ValueError):
            effective_month(2,1,29,None)
    def test_no_calendar_month_mutation(self):
        x=chart_candidate(1583,2,True,1,"巳","next_all")
        self.assertEqual((x["calendar_month"],x["calendar_leap"],x["chart_month_ordinal"]),(2,True,3))
    def test_no_civil_hour_assumption(self):
        with self.assertRaises(ValueError):
            palace_pair(3,"09:00")
    def test_144_nonleap_group_pairs(self):
        seen={(m,h) for m in range(1,13) for h in HOUR_BRANCHES
              if len(palace_pair(m,h))==2}
        self.assertEqual(len(seen),144)
    def test_day16_two_split_modes_equal(self):
        self.assertEqual(effective_month(2,16,29,"half_1_to_15"),
                         effective_month(2,16,29,"half_1_to_14"))
if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(
      unittest.defaultTestLoader.loadTestsFromTestCase(P137Tests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps(run(),ensure_ascii=False,indent=2))
