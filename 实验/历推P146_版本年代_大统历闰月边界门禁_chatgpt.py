#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P146: provenance and calendar-input boundary audit. Standard library only.
Run: python3 实验/历推P146_版本年代_大统历闰月边界门禁_chatgpt.py
NO reconstruction of a 1583 official Da-tong term time is attempted.
"""
from datetime import datetime, date, timedelta
import unittest

ZHI = "子丑寅卯辰巳午未申酉戌亥"
YEAR_1915_NCL_CATALOG = 1915
OLD_BOOK_COMPOSED = 1915
OLD_BOOK_PUBLISHED = 1916
EARLIEST_POSSIBLE_TWO_EXAMPLES = 1924
NEW_PREFACE = 1951  # 辛卯仲冬 in scan of NCL-000002203
BOOK_SCAN_ID = "NCL-000002203"
PRE_1951_OTHER_EDITION_ID = "NCL-9910006747"  # 1938 增訂, body unverified
OFFICIAL_MING_1583_GUYU = None
OFFICIAL_MING_1583_QINGMING = None
MODERN_GUYU_1583_UTC = datetime(1583,4,20,19,56,56)
MODERN_GUYU_1924_UTC = datetime(1924,4,20,8,58,33)
EAST_120_LOCAL_MEAN_DELTA = timedelta(hours=8)
MING_1583_LEAP2_FIRST = date(1583,3,24)
MING_1583_LEAP2_LAST = date(1583,4,21)
HISTORICAL_DAITONG_INTERCALATION_RULE = "no_zhongqi_in_intercalary_lunar_month"
SCAN_READ_LEVEL = "PDF_AUTO_TEXT_WITH_PRINT_PAGE_LOCATED_NOT_EYE_VERIFIED"

def bazi_ming(month, hour_branch):
    return ZHI[(4-month-ZHI.index(hour_branch))%12]

def guard_official_term_time(term):
    if term not in {"Guyu","Qingming"}:
        raise ValueError("unknown solar term")
    time = (OFFICIAL_MING_1583_GUYU if term=="Guyu" else OFFICIAL_MING_1583_QINGMING)
    if time is None:
        raise LookupError("MING_1583_DAITONG_ORIGINAL_UNOBSERVED")
    return time

def is_modern_guyu_in_leap2():
    local_day = (MODERN_GUYU_1583_UTC+EAST_120_LOCAL_MEAN_DELTA).date()
    return MING_1583_LEAP2_FIRST<=local_day<=MING_1583_LEAP2_LAST

def validate_composite_metadata():
    # Catalog published date is inconsistent with the self-dated 1951 preface.
    # It is NOT a verified date for the whole digitised book.
    return ("CATALOG_DATE_CONFLICT_WITH_INTERNAL_1951",
            NEW_PREFACE>YEAR_1915_NCL_CATALOG)

class TestP146(unittest.TestCase):
    def test_1951_title_page_new_preface(self):
        self.assertEqual(NEW_PREFACE,1951)
    def test_catalog_date_conflict(self):
        self.assertTrue(validate_composite_metadata()[1])
    def test_oldbook_vs_revisedbook(self):
        self.assertLess(OLD_BOOK_PUBLISHED,NEW_PREFACE)
    def test_1924_examples_cannot_be_1915(self):
        self.assertGreater(EARLIEST_POSSIBLE_TWO_EXAMPLES,OLD_BOOK_COMPOSED)
    def test_1938_is_only_a_catalogued_comparator(self):
        self.assertNotEqual(PRE_1951_OTHER_EDITION_ID,BOOK_SCAN_ID)
    def test_scan_proof_level(self):
        self.assertIn("NOT_EYE_VERIFIED",SCAN_READ_LEVEL)
    def test_yuan_first_known_example(self):
        self.assertEqual(bazi_ming(3,"酉"),"辰")
    def test_yuan_second_known_example(self):
        self.assertEqual(bazi_ming(4,"戌"),"寅")
    def test_non_zhongqi_month_fails_second(self):
        self.assertEqual(bazi_ming(3,"戌"),"卯")
    def test_1924_guyu_is_before_evening_case(self):
        local = MODERN_GUYU_1924_UTC + EAST_120_LOCAL_MEAN_DELTA
        self.assertEqual(local.date(),date(1924,4,20))
        self.assertTrue(16<local.hour<18)
    def test_1583_modern_guyu_last_day(self):
        self.assertTrue(is_modern_guyu_in_leap2())
        local = MODERN_GUYU_1583_UTC+EAST_120_LOCAL_MEAN_DELTA
        self.assertEqual(local.date(),MING_1583_LEAP2_LAST)
        self.assertEqual((local.date()-MING_1583_LEAP2_FIRST).days+1,29)
    def test_historical_rule_different_from_modern_guyu(self):
        self.assertEqual(HISTORICAL_DAITONG_INTERCALATION_RULE,"no_zhongqi_in_intercalary_lunar_month")
        self.assertTrue(is_modern_guyu_in_leap2())
        # This is an INPUT-CONFLICT demonstration, not a historical date reconstruction.
    def test_cannot_relabel_modern_as_daitong(self):
        with self.assertRaisesRegex(LookupError,"UNOBSERVED"):
            guard_official_term_time("Guyu")
        with self.assertRaisesRegex(LookupError,"UNOBSERVED"):
            guard_official_term_time("Qingming")

if __name__=="__main__":
    unittest.main(verbosity=2)
