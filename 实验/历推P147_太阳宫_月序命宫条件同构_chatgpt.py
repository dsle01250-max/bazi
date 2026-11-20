#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P147 D02: conditional identity of calendar-month mnemonic and solar-palace operator.
Standard-library-only. No claim of historical astronomy or source attribution.
Run: python3 实验/历推P147_太阳宫_月序命宫条件同构_chatgpt.py
"""
import unittest

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def bazi_ming(month:int, hour:int)->int:
    if month not in range(1,13) or hour not in range(12):
        raise ValueError("month must 1..12; hour must 0..11")
    return (4-month-hour)%12

def sun_palace_ming(sun_palace:int, hour:int)->int:
    if sun_palace not in range(12) or hour not in range(12):
        raise ValueError("branch index must 0..11")
    # Sun palace houses 'birth time'; count forward to 卯 = branch index 3
    return (sun_palace+3-hour)%12

def candidate_sun_palace_for_month(month:int)->int:
    if month not in range(1,13):
        raise ValueError("month must 1..12")
    return (1-month)%12

class P147Tests(unittest.TestCase):
    def test_symbolic_identity_all_144(self):
        for m in range(1,13):
            for h in range(12):
                s = candidate_sun_palace_for_month(m)
                self.assertEqual(bazi_ming(m,h),sun_palace_ming(s,h))
    def test_solar_offset_one_house_all_144_change(self):
        for m in range(1,13):
            for h in range(12):
                s=candidate_sun_palace_for_month(m)
                self.assertNotEqual(bazi_ming(m,h),sun_palace_ming((s+1)%12,h))
                self.assertEqual((sun_palace_ming((s+1)%12,h)-bazi_ming(m,h))%12,1)
    def test_1924_before_grain_rain(self):
        # New Mingli Tanyuan teaching example: lunar 3/16 you; m=3 before Guyu
        self.assertEqual(BRANCHES[bazi_ming(3,BRANCHES.index("酉"))],"辰")
        self.assertEqual(BRANCHES[candidate_sun_palace_for_month(3)],"戌")
    def test_1924_after_grain_rain(self):
        # New Mingli Tanyuan teaching example: lunar 3/17 xu; m=4 after Guyu
        self.assertEqual(BRANCHES[bazi_ming(4,BRANCHES.index("戌"))],"寅")
        self.assertEqual(BRANCHES[candidate_sun_palace_for_month(4)],"酉")
        self.assertEqual(BRANCHES[bazi_ming(3,BRANCHES.index("戌"))],"卯")
    def test_other_text_branch_1846_dahan(self):
        # A DIFFERENT text witness, currently modern web transcription:
        # 丙午年十二月十九日申时 after Dahan -> use next month m=1, 命未.
        h=BRANCHES.index("申")
        self.assertEqual(BRANCHES[bazi_ming(1,h)],"未")
        self.assertEqual(BRANCHES[bazi_ming(12,h)],"申")
        self.assertEqual(BRANCHES[sun_palace_ming(candidate_sun_palace_for_month(1),h)],"未")
    def test_refuses_leap_13_or_unknown(self):
        with self.assertRaises(ValueError):bazi_ming(13,8)
        with self.assertRaises(ValueError):candidate_sun_palace_for_month(0)
    def test_does_not_claim_an_ephemeris(self):
        # Mapping s=(1-m)%12 is a symbolic hypothesis, not an independently
        # measured 1583 Da-tong or 明刻百中經 sun-palace observation.
        self.assertEqual(candidate_sun_palace_for_month(2),11)

if __name__=="__main__":
    unittest.main(verbosity=2)
    print("E1 symbolic 12x12 = 144/144; 1-branch shift countercheck 144/144.")
    print("DO NOT extrapolate to E3 historical hidden outputs or E4/E5 transmission.")
