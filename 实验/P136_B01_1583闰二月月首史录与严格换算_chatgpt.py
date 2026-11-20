#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P136/B01: bounded Ming Wanli 11 (1583) month/date adapter.
Attestations: Ming Shenzong Shilu vols 132-136, modern Gregorian crosswalk.
Evidence is transcribed, NOT original printed almanac-page verification.
Python standard library only. Run: python P136_B01_1583闰二月月首史录与严格换算_chatgpt.py
"""
from dataclasses import dataclass
from datetime import date, timedelta
import json
import unittest

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
YEAR = 1583
REIGN = "万历十一年"
LEAP_REQUIREMENT = "explicit_boolean"

@dataclass(frozen=True)
class MonthStart:
    month: int
    leap: bool
    gregorian: date
    gz: str
    shilu_roll: int
    source_url: str

# Proleptic Gregorian labels supplied by a modern historical crosswalk,
# never inferred uniquely from sixty-day sexagenary residues.
STARTS = (
    MonthStart(1, False, date(1583, 1, 24), "乙卯", 132,
        "https://www.shidianguji.com/book/LS0026/chapter/1k6q5d6duv5l6"),
    MonthStart(2, False, date(1583, 2, 22), "甲申", 133,
        "https://www.shidianguji.com/book/LS0026/chapter/1k6q5d74hq2ia"),
    MonthStart(2, True, date(1583, 3, 24), "甲寅", 134,
        "https://www.shidianguji.com/zh/book/LS0026/chapter/1k6q5d7smvns5"),
    MonthStart(3, False, date(1583, 4, 22), "癸未", 135,
        "https://www.shidianguji.com/zh/book/LS0026/chapter/1k6q5d8allyq1"),
    MonthStart(4, False, date(1583, 5, 21), "壬子", 136,
        "https://www.shidianguji.com/zh/book/LS0026/chapter/1k6q5d931i3oa")
)

def gregorian_jdn(value):
    if not isinstance(value, date):
        raise TypeError("requires datetime.date; do not silently accept a Julian calendar label")
    y, m, d = value.year, value.month, value.day
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045

def date_ganzhi(value):
    # P135 historical day-number convention, with 1949-10-01 JDN2433191 = 甲子.
    index = (gregorian_jdn(value) + 49) % 60
    return STEMS[index % 10] + BRANCHES[index % 12]

def month_lengths():
    return tuple((STARTS[k+1].gregorian - STARTS[k].gregorian).days
                 for k in range(len(STARTS)-1))

def inspect_months():
    for index, month in enumerate(STARTS):
        if date_ganzhi(month.gregorian) != month.gz:
            raise ValueError("transcription vs Gregorian crosswalk sexagenary mismatch")
        if index and STARTS[index-1].gregorian >= month.gregorian:
            raise ValueError("not strictly chronological")
    if month_lengths() != (29, 30, 29, 29):
        raise ValueError("unexpected month duration; not silently corrected")
    return True

def to_gregorian(month, day, leap=None):
    if type(leap) is not bool:
        raise ValueError("explicit leap=True or False required")
    if type(month) is not int or type(day) is not int:
        raise TypeError("month and day must be integers")
    matches = [k for k, value in enumerate(STARTS)
               if value.month == month and value.leap is leap]
    if len(matches) != 1:
        raise ValueError("not an attested Wanli 11 month")
    i = matches[0]
    if i == len(STARTS)-1:
        raise ValueError("fourth month end is unknown; require next month anchor")
    max_day = (STARTS[i+1].gregorian - STARTS[i].gregorian).days
    if not 1 <= day <= max_day:
        raise ValueError("day outside historically bounded month")
    return STARTS[i].gregorian + timedelta(days=day-1)

def from_gregorian(gregorian):
    if not isinstance(gregorian, date):
        raise TypeError("requires explicit Gregorian date object")
    for i in range(len(STARTS)-1):
        if STARTS[i].gregorian <= gregorian < STARTS[i+1].gregorian:
            base = STARTS[i]
            return {"reign":REIGN,"month":base.month,"leap":base.leap,
                    "day":(gregorian-base.gregorian).days+1,
                    "ganzhi_date_label":date_ganzhi(gregorian),
                    "proleptic_gregorian":gregorian.isoformat()}
    raise ValueError("outside independently bounded month range")

def audit():
    inspect_months()
    return {
        "experiment":"P136/B01",
        "scope":"Wanli 11 first four complete lunations and fourth-month initial bound only",
        "evidence":"E1 date algebra + Ming Shilu transcriptions; almanac pages uninspected",
        "book_catalog":"https://catalog.digitalarchives.tw/item/00/07/ec/c6.html",
        "book_shelfmark":"NCL Taiwan 06316; printed Ming imperial calendar; images pending",
        "anchors":[{"month":x.month,"leap":x.leap,"shilu_roll":x.shilu_roll,
                    "gregorian":x.gregorian.isoformat(),"jdn":gregorian_jdn(x.gregorian),
                    "ganzhi":x.gz,"transcription":x.source_url}
                   for x in STARTS],
        "completed_month_lengths_days":list(month_lengths()),
        "wanli_11_1st_month_day14":from_gregorian(date(1583,2,6)),
        "wanli_11_leap_2nd_month_day11":from_gregorian(date(1583,4,3)),
        "cross_text_note":"Ming Shi vol20 has 1st-month 壬戌 and leap-2nd 甲子; not independent calendar edition",
        "uncertainties":["NCL Taiwan 06316 printed month-entry glyphs not read",
                         "modern Gregorian crosswalk does not follow from sexagenary sequence alone",
                         "not an astronomical true-new-moon reconstruction",
                         "not a historical birth chart or E3 test",
                         "day-branch label is not a resolved historical hour/day-boundary contract"]
    }

class TestP136B01(unittest.TestCase):
    def test_source_entry_ganzhi(self):
        self.assertTrue(inspect_months())
        self.assertEqual([x.gz for x in STARTS],["乙卯","甲申","甲寅","癸未","壬子"])
    def test_lengths(self):
        self.assertEqual(month_lengths(),(29,30,29,29))
    def test_proleptic_jdn(self):
        self.assertEqual([gregorian_jdn(x.gregorian) for x in STARTS],
                         [2299262,2299291,2299321,2299350,2299379])
    def test_forward_distinguishes_leap_2(self):
        self.assertEqual(to_gregorian(2,1,leap=False),date(1583,2,22))
        self.assertEqual(to_gregorian(2,1,leap=True),date(1583,3,24))
    def test_reverse_distinguishes_leap_2(self):
        self.assertEqual(from_gregorian(date(1583,3,23))["month"],2)
        self.assertFalse(from_gregorian(date(1583,3,23))["leap"])
        self.assertTrue(from_gregorian(date(1583,3,24))["leap"])
    def test_p135_hypothetical_example(self):
        self.assertEqual(to_gregorian(1,14,leap=False),date(1583,2,6))
        self.assertEqual(date_ganzhi(date(1583,2,6)),"戊辰")
    def test_mingshi_zhengyue_day8(self):
        self.assertEqual(from_gregorian(date(1583,1,31))["day"],8)
        self.assertEqual(date_ganzhi(date(1583,1,31)),"壬戌")
    def test_mingshi_intercalary_day11(self):
        self.assertEqual(from_gregorian(date(1583,4,3))["day"],11)
        self.assertEqual(date_ganzhi(date(1583,4,3)),"甲子")
    def test_leap_flag_mandatory(self):
        for fn in (lambda:to_gregorian(2,1),lambda:to_gregorian(2,1,leap=None),
                   lambda:to_gregorian(2,1,leap="false")):
            with self.assertRaises(ValueError):fn()
    def test_out_of_month(self):
        for args in ((1,30,False),(3,30,False),(2,31,True)):
            with self.assertRaises(ValueError):to_gregorian(*args)
    def test_unknown_final_month(self):
        with self.assertRaises(ValueError):to_gregorian(4,2,leap=False)
        with self.assertRaises(ValueError):from_gregorian(date(1583,5,21))
    def test_outside_scope(self):
        with self.assertRaises(ValueError):from_gregorian(date(1583,1,23))
        with self.assertRaises(ValueError):to_gregorian(5,1,leap=False)
    def test_1949_control(self):
        self.assertEqual(gregorian_jdn(date(1949,10,1)),2433191)
        self.assertEqual(date_ganzhi(date(1949,10,1)),"甲子")
    def test_sixty_day_ambiguity(self):
        a=STARTS[0].gregorian
        self.assertEqual(date_ganzhi(a),date_ganzhi(a+timedelta(days=60)))
        self.assertNotEqual(a,a+timedelta(days=60))

if __name__ == "__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(TestP136B01)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():raise SystemExit(1)
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
