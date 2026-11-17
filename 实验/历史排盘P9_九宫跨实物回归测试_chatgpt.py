#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests P9 evidence preserving success AND source conflicts.
Run alongside the unchanged P8 regression suite.
"""
import importlib.util
from pathlib import Path
import sys
import unittest
p=Path(__file__).with_name('历史排盘P9_六十甲子与九宫回溯分源审计_chatgpt.py')
s=importlib.util.spec_from_file_location('p9_nine',p)
p9=importlib.util.module_from_spec(s);sys.modules[s.name]=p9;s.loader.exec_module(p9)

class P9Nines(unittest.TestCase):
    def test_01_records(self):
        self.assertEqual({x.y:(x.observed_m,x.observed_f) for x in p9.SOURCES},
                         {924:(5,7),978:(2,1),982:(7,5),986:(3,9)})
    def test_02_978_s612_age55_record(self):
        self.assertEqual(p9.s612_978_retrospective(924),(2,1))
    def test_03_same_year_conflict(self):
        self.assertNotEqual(p9.s612_978_retrospective(924),(5,7))
    def test_04_p8_continuous_out_of_witness_matches_only_two(self):
        r=p9.analyzed();self.assertEqual([x['y'] for x in r if x['continuous_match']],[978,982,986])
    def test_05_924_hard_negative(self):
        self.assertEqual(p9.annual_continuous(924),(2,1))
        self.assertEqual((p9.SOURCES[0].observed_m,p9.SOURCES[0].observed_f),(5,7))
    def test_06_jiazi_index_different_not_jdn(self):
        self.assertEqual([p9.sexagenary_index(y) for y in (924,978,982,986)],[20,14,18,22])
    def test_07_posthoc_fits_not_an_independent_holdout(self):
        r=p9.analyzed();self.assertEqual(sum(x['posthoc_reset_match'] for x in r),4)
        self.assertIn('post hoc',p9.test()['reset_score'])
    def test_08_forecast_separates_both_models(self):
        for v in p9.test()['holdout_predictions_frozen_for_next_round'].values():
            self.assertNotEqual(v['continuous'],v['jiazi_reset'])
            self.assertIn('NOT ATTESTED',v['status'])
    def test_09_no_nine_to_twelve_equivalence(self):
        self.assertIn('12 zodiac',p9.test()['limitations'][5])
    def test_10_preserve_missing_ancient_glyphs(self):
        self.assertIn('1268', ' '.join(p9.test()['limitations']))
    def test_11_930_978_age49(self):
        self.assertEqual(p9.s612_978_retrospective(930),(5,7))
    def test_12_out_of_range_s612(self):
        with self.assertRaises(ValueError):p9.s612_978_retrospective(986)

if __name__=='__main__':unittest.main(verbosity=2)
