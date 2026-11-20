#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P128 internal closure audit for Xingxue Dacheng 01/13/18.

Electronic witnesses (not original ink):
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷01
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷13
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷18
One '古度' = 100 '分' = 10000 '秒'.  A day in vol.18 is a separate dimension.
"""
import json
import unittest

TICKS_PER_FEN = 100
TICKS_PER_DU = 10000

def ticks(du, fen=0, sec=0):
    if not (isinstance(du, int) and isinstance(fen, int) and isinstance(sec, int)):
        raise TypeError('decimal-degree tokens must be integers')
    if min(du, fen, sec) < 0 or fen >= 100 or sec >= 100:
        raise ValueError('not valid hundredth-base denomination')
    return TICKS_PER_DU * du + TICKS_PER_FEN * fen + sec

def digits(n):
    if n < 0: raise ValueError('negative total')
    d, rem = divmod(n, TICKS_PER_DU)
    f, s = divmod(rem, TICKS_PER_FEN)
    return d, f, s

PALACE_ZI_WU = ticks(30, 43, 80)
PALACE_OTHER = ticks(30, 43, 79)
PALACE_TOTAL = 2 * PALACE_ZI_WU + 10 * PALACE_OTHER
VOLUME_01_HEADER = ticks(365, 20, 50)
VOLUME_13_QUARTER = ticks(365, 25, 0)  # 365 + 1/4 ancient degree
VOLUME_18_SOLAR_YEAR = ticks(365, 25, 50)  # *day* unit, NOT an angle
SUGGESTED_READING_CANDIDATE = ticks(365, 25, 50)
PLAIN_30_COLUMN_GRID = 12 * ticks(30)


def ensure_closed(palace_total, stated_circumference):
    if palace_total != stated_circumference:
        raise ValueError('CIRCLE_NOT_CLOSED: preserve witness, never silently rescale')
    return True


def report():
    return {
        'units': 'base-100 ancient-degree; vol18 365d25f50s separately in days',
        'zi_wu_palace': digits(PALACE_ZI_WU),
        'other_palace': digits(PALACE_OTHER),
        'palace_sum': digits(PALACE_TOTAL),
        'volume_01_header': digits(VOLUME_01_HEADER),
        'palace_minus_header': digits(PALACE_TOTAL - VOLUME_01_HEADER),
        'volume_13_quarter': digits(VOLUME_13_QUARTER),
        'palace_minus_quarter': digits(PALACE_TOTAL - VOLUME_13_QUARTER),
        'header_minus_quarter_ticks': VOLUME_01_HEADER - VOLUME_13_QUARTER,
        'volume_18_year_days': digits(VOLUME_18_SOLAR_YEAR),
        'numeric_versus_vol18_equal_but_units_not_equal': PALACE_TOTAL == VOLUME_18_SOLAR_YEAR,
        'candidate_20_to_25_repairs_numerical_sum': SUGGESTED_READING_CANDIDATE == PALACE_TOTAL,
        'candidate_emendation_historically_verified': False,
        'table_12x30_cells': 12 * 30,
        'table_cells_are_exact_one_ancient_degree_each_proven': False,
        'quarter_minus_360': digits(VOLUME_13_QUARTER - PLAIN_30_COLUMN_GRID),
        'P114_P117_P120_parameters_modified': False,
        'real_historical_complete_E3': 0,
        'P120_pre_registered_zi_chou_examples_verified': 0,
        'physical_original_glyph_verified_count': 0,
        'remote_CI': 'NOT_RUN'
    }


class TestP128(unittest.TestCase):
    def test01(self): self.assertEqual(TICKS_PER_DU, 10000)
    def test02(self): self.assertEqual(ticks(1), 10000)
    def test03(self): self.assertEqual(ticks(0, 1), 100)
    def test04(self): self.assertEqual(ticks(0, 0, 1), 1)
    def test05(self): self.assertEqual(digits(ticks(30,43,80)), (30,43,80))
    def test06(self): self.assertEqual(digits(ticks(30,43,79)), (30,43,79))
    def test07(self): self.assertEqual(digits(PALACE_TOTAL), (365,25,50))
    def test08(self): self.assertEqual(digits(VOLUME_01_HEADER), (365,20,50))
    def test09(self): self.assertEqual(digits(PALACE_TOTAL-VOLUME_01_HEADER), (0,5,0))
    def test10(self): self.assertEqual(digits(VOLUME_13_QUARTER), (365,25,0))
    def test11(self): self.assertEqual(digits(PALACE_TOTAL-VOLUME_13_QUARTER), (0,0,50))
    def test12(self): self.assertEqual(digits(VOLUME_13_QUARTER-VOLUME_01_HEADER), (0,4,50))
    def test13(self): self.assertEqual(digits(VOLUME_18_SOLAR_YEAR), (365,25,50))
    def test14(self): self.assertTrue(PALACE_TOTAL == VOLUME_18_SOLAR_YEAR)
    def test15(self): self.assertTrue(PALACE_TOTAL == SUGGESTED_READING_CANDIDATE)
    def test16(self): self.assertFalse(report()['candidate_emendation_historically_verified'])
    def test17(self): self.assertRaises(ValueError,ensure_closed,PALACE_TOTAL,VOLUME_01_HEADER)
    def test18(self): self.assertRaises(ValueError,ensure_closed,PALACE_TOTAL,VOLUME_13_QUARTER)
    def test19(self): self.assertTrue(ensure_closed(PALACE_TOTAL,SUGGESTED_READING_CANDIDATE))
    def test20(self): self.assertEqual(digits(VOLUME_13_QUARTER-PLAIN_30_COLUMN_GRID), (5,25,0))
    def test21(self): self.assertEqual(report()['table_12x30_cells'], 360)
    def test22(self): self.assertFalse(report()['table_cells_are_exact_one_ancient_degree_each_proven'])
    def test23(self): self.assertRaises(ValueError,ticks,1,100,0)
    def test24(self): self.assertRaises(ValueError,ticks,1,1,100)
    def test25(self): self.assertRaises(ValueError,ticks,1,-1,0)
    def test26(self): self.assertRaises(TypeError,ticks,365,0,0.5)
    def test27(self): self.assertEqual(report()['real_historical_complete_E3'], 0)
    def test28(self): self.assertEqual(report()['P120_pre_registered_zi_chou_examples_verified'], 0)
    def test29(self): self.assertFalse(report()['P114_P117_P120_parameters_modified'])
    def test30(self): self.assertEqual(report()['physical_original_glyph_verified_count'], 0)
    def test31(self): self.assertEqual(report()['remote_CI'], 'NOT_RUN')


if __name__ == '__main__':
    print(json.dumps(report(), ensure_ascii=False, indent=2))
    unittest.main(verbosity=2)
