#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P148: direct-scan example typing & historical-source provenance gate.
Run: python3 实验/历推P148_百中经双入口_同例绑定门禁_chatgpt.py
Pure Python stdlib. THIS TEST DOES NOT RECONSTRUCT THE BAI-ZHONG-JING DEGREE TABLE.
"""
from dataclasses import dataclass
import unittest

ZHI = "子丑寅卯辰巳午未申酉戌亥"
MING_NLC_SCAN_READ = False
YUAN_BAIZHONG_ORIGINAL_BOOK_READ = False
P148_SOURCELIBRARY_PAGE15_16_VISUAL_READ = True
SOURCE_PLATFORM_DATES_EDITION_1657 = True

def idx(z):
    if z not in ZHI: raise ValueError("invalid branch")
    return ZHI.index(z)
def bazi_month(m, birth_hour):
    if m not in range(1,13): raise ValueError("month index unknown")
    return ZHI[(4-m-idx(birth_hour))%12]
def sun_hour_palace(sun, birth_hour):
    # Algebraic model from P147, not an ephemeris or an observed birth case.
    return ZHI[(idx(sun)+idx("卯")-idx(birth_hour))%12]
def branch_count(start_branch, start_label, target_label="卯"):
    return ZHI[(idx(start_branch)+idx(target_label)-idx(start_label))%12]

@dataclass(frozen=True)
class TextualExample:
    witness_id: str
    kind: str
    month: int | None
    birth_hour: str | None
    sun_palace: str | None
    start_label: str | None
    expected_output: str

FIXED = TextualExample("CADAL1657_P16","month",4,"寅",None,None,"戌")
SOLAR = TextualExample("CADAL1657_P16","solar",None,None,"午","子","酉")
# Both occur on p16, but the solar example does NOT supply a matched
# birth month and hour for the prior fixed-month case.

class P148Tests(unittest.TestCase):
    def test_original_image_witness_known(self):
        self.assertTrue(P148_SOURCELIBRARY_PAGE15_16_VISUAL_READ)
        self.assertTrue(SOURCE_PLATFORM_DATES_EDITION_1657)
    def test_no_ming_scan_promote(self):
        self.assertFalse(MING_NLC_SCAN_READ)
    def test_no_baizhong_original_promote(self):
        self.assertFalse(YUAN_BAIZHONG_ORIGINAL_BOOK_READ)
    def test_fixed_example_month4_yin_to_xu(self):
        self.assertEqual(bazi_month(FIXED.month,FIXED.birth_hour), FIXED.expected_output)
    def test_literal_solar_series_wu_zi_to_you(self):
        self.assertEqual(branch_count(SOLAR.sun_palace,SOLAR.start_label),SOLAR.expected_output)
    def test_solar_model_with_given_start_label(self):
        self.assertEqual(sun_hour_palace("午","子"),"酉")
    def test_cannot_bind_two_examples_as_same_birth(self):
        self.assertIsNone(SOLAR.month)
        self.assertIsNone(SOLAR.birth_hour)
        self.assertIsNone(FIXED.sun_palace)
        # If the separately described solar example WERE (unjustifiably)
        # assigned birth hour 寅, its calculated output would be 申, not 酉.
        self.assertEqual(sun_hour_palace("午","寅"),"申")
        self.assertNotEqual(sun_hour_palace("午","寅"),SOLAR.expected_output)
    def test_p147_conditional_algebra_not_retracted(self):
        for m in range(1,13):
            for h in ZHI:
                s=ZHI[(1-m)%12]
                self.assertEqual(bazi_month(m,h),sun_hour_palace(s,h))
    def test_degree_table_has_no_transcription(self):
        # Tao Zongyi vol 29 retains a degree table. We have not validated its
        # cell coordinates, columns or offsets against manuscript images.
        with self.assertRaisesRegex(LookupError,"UNTRANSCRIBED"):
            lookup_baizhong_table("子","女",9,"酉")
    def test_no_automatic_witness_multiplication(self):
        # Shidian OCR CADAL02094346 + SourceLibrary images are same CADAL
        # bibliographic stream unless independent original signatures proven.
        labels={"SHIDIAN_CADAL02094346":"CADAL1657",
                "SOURCELIBRARY_P15":"CADAL1657",
                "SOURCELIBRARY_P16":"CADAL1657"}
        self.assertEqual(len(set(labels.values())),1)

def lookup_baizhong_table(*args, **kwargs):
    raise LookupError("BAIZHONG_JING_DEGREE_TABLE_UNTRANSCRIBED")

if __name__=="__main__":
    unittest.main(verbosity=2)
    print("E1: independently typed monthly and solar examples;")
    print("the solar example's birth hour/month are explicitly unknown.")
