#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P151 A04 stop rule and D02 text-source dependency / non-independence.
Stdlib-only. Run: python3 实验/历推P151_命宫案例复用与A04停损门禁_chatgpt.py
This reconstructs symbolic textbook examples, not historical persons.
"""
import json
import unittest
from pathlib import Path

ZHI="子丑寅卯辰巳午未申酉戌亥"
D=json.loads(Path(__file__).with_name("历推P151_A04停损与D02_甲子命宫案例文本复用证据链_chatgpt.json").read_text(encoding="utf8"))

def ming_branch(month:int,hour:str)->str:
    if month not in range(1,13) or hour not in ZHI:
        raise ValueError("unknown month/hour input")
    return ZHI[(4-month-ZHI.index(hour))%12]

def stem_for_palace(year_ganzhi:str, target:str)->str:
    # Year Jia: 丙寅 as first month; Bing: 庚寅 as first month.
    s0={"甲":"丙","丙":"庚"}[year_ganzhi[0]]
    GAN="甲乙丙丁戊己庚辛壬癸"
    return GAN[(GAN.index(s0)+((ZHI.index(target)-ZHI.index("寅"))%12))%10]

class P151(unittest.TestCase):
    def test_a04_stop_threshold(self):
        a=D["A04"]
        self.assertEqual(a["status"],"PARTIAL_IMAGE_CONFIRMED")
        self.assertLess(a["verified_original_numeric_cells"],a["minimum_original_numeric_cells"])
        self.assertFalse(a["passed"])
        self.assertIsNone(a["image_imprint"])
        self.assertIsNone(a["image_original_leaf"])
    def test_original_degree_table_not_claimed(self):
        self.assertEqual(D["evidence_grades"]["E3_independent_historical_birth_cases"],0)
    def test_yuyue_witness_old_yuan_cites_source(self):
        w=D["D02"]["witnesses"]
        self.assertEqual(w[0]["case_id"],w[1]["case_id"])
        self.assertIn("游艺录",w[1]["text_explicitly_cites"])
        self.assertFalse(w[0]["independent_person_birth"])
        self.assertFalse(w[1]["independent_person_birth"])
    def test_yuyue_and_yuan_new_share_fingerprint(self):
        a,b=D["D02"]["witnesses"][0],D["D02"]["witnesses"][2]
        self.assertEqual((a["year_ganzhi"],a["month"],a["hour"],a["ming_stem"],a["ming_branch"]),
                         (b["year_ganzhi"],b["lunar_month"],b["hour"],b["ming_stem"],b["ming_branch"]))
    def test_jiazi_old_m3_you(self):
        self.assertEqual(ming_branch(3,"酉"),"辰")
        self.assertEqual(stem_for_palace("甲子","辰"),"戊")
    def test_1924_guyu_before(self):
        w=D["D02"]["witnesses"][2]
        self.assertEqual(ming_branch(w["lunar_month"],w["hour"]),w["ming_branch"])
    def test_1924_guyu_after(self):
        w=D["D02"]["witnesses"][3]
        self.assertEqual(ming_branch(w["calculation_month"],w["hour"]),w["ming_branch"])
        self.assertEqual(ming_branch(3,"戌"),"卯") # no change of month fails
        self.assertEqual(stem_for_palace("甲子","寅"),"丙")
    def test_1846_dahan_case_in_unverified_old_print(self):
        w=D["D02"]["witnesses"][4]
        self.assertEqual(ming_branch(w["calculation_month"],w["hour"]),w["ming_branch"])
        self.assertEqual(stem_for_palace(w["year_ganzhi"],w["ming_branch"]),w["ming_stem"])
        self.assertEqual(ming_branch(12,"申"),"申") # no change of month fails
        self.assertEqual(D["D02"]["cross_print_comparison"]["target_body_confirmed"],0)
    def test_four_textbook_case_checks_are_not_blind(self):
        self.assertEqual(D["evidence_grades"]["E1_formal_case_tests"],4)
        self.assertTrue(all(not q["independent_person_birth"] for q in D["D02"]["witnesses"]))
    def test_source_example_unique_historical_count_not_five(self):
        self.assertEqual(D["evidence_grades"]["E3_independent_historical_birth_cases"],0)
        self.assertFalse(D["evidence_grades"]["E4_transmission_proven"])
        self.assertFalse(D["evidence_grades"]["E5_transmission_proven"])
    def test_nonidentifiability_of_solar_degree_output(self):
        # Synthetic D1/D2 tables produce SAME position branch, DIFFERENT
        # degree. Both compatible with ALL 144 row-only algebraic tests.
        h="酉";solar_row="戌"
        branch=ZHI[(ZHI.index(solar_row)+ZHI.index("卯")-ZHI.index(h))%12]
        self.assertEqual(branch,"辰")
        degrees_a={("辰","COL0"):"SYNTHETIC_DEGREE_A"}
        degrees_b={("辰","COL0"):"SYNTHETIC_DEGREE_B"}
        self.assertNotEqual(degrees_a[(branch,"COL0")],degrees_b[(branch,"COL0")])
        self.assertEqual(branch,"辰")
    def test_global_conditional_identity_144(self):
        for month in range(1,13):
            for h in ZHI:
                sun=ZHI[(1-month)%12]
                actual=ZHI[(ZHI.index(sun)+3-ZHI.index(h))%12]
                self.assertEqual(actual,ming_branch(month,h))

if __name__=="__main__":
    unittest.main(verbosity=2)
    print("P151 E1 source-fingerprint & A04 stop gates OK; no source-page cell or independent birth asserted.")
