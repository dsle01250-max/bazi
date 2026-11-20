#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P129: 12-palace integer quotient/remainder closure fingerprint.

Witnesses are electronic transcriptions, NOT primary physical-glyph checks:
星學大成卷01: https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷01
星學大成卷13: https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷13
三辰通載卷01: https://www.shidianguji.com/zh/book/7461522579262537769/chapter/1loio4766bv2h
古今律厯考: https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/全覽2
The source's day-number and degree-number are tagged separately.
"""
from dataclasses import dataclass
import json
import unittest

N = 12
TICKS_PER_DEGREE = 10000  # 古度 = 百分 = 萬秒
ZI, WU = 0, 6


def tick(d, f=0, s=0):
    if any(not isinstance(x, int) for x in (d, f, s)):
        raise TypeError('integer tokens only')
    if d < 0 or not (0 <= f < 100 and 0 <= s < 100):
        raise ValueError('non-canonical mixed-radix input')
    return d * 10000 + f * 100 + s


def triple(t):
    d, r = divmod(t, 10000)
    f, s = divmod(r, 100)
    return d, f, s


OBSERVED = tuple(tick(30,43,80) if i in (ZI,WU) else tick(30,43,79)
                 for i in range(N))
VOLUME1_PRINTED = tick(365,20,50)
INFERRED_SUM = sum(OBSERVED)
CLASSICAL_365_QUARTER = tick(365,25,0)
CANDIDATE_365_2550 = tick(365,25,50)
LATER_365_2578 = tick(365,25,78)
# In the present online 三辰通載 transcription the phrase '四十九分' is not
# arithmetically compatible even with its own printed 365度25分50秒.
OCR_SAN_CHEN_OTHER = tick(30,49,79)


def split_integers(total, extra_indices=(ZI,WU)):
    q, r = divmod(total, N)
    if len(extra_indices) != r or len(set(extra_indices)) != len(extra_indices):
        raise ValueError('remainder does not match chosen extra slots')
    if any(not 0 <= i < N for i in extra_indices):
        raise ValueError('bad index')
    return tuple(q + (1 if i in extra_indices else 0) for i in range(N))


def candidate_signature(total):
    q, r = divmod(total, N)
    return {'total':triple(total), 'quotient':triple(q), 'remainder_ticks':r}


def source_gate(printed_total, widths, ink_verified=False):
    if not ink_verified:
        return {'status':'TEXTUAL_CLOSURE_ONLY','can_use_as_historical_default':False,
                'difference_ticks':sum(widths)-printed_total}
    if sum(widths)!=printed_total:
        return {'status':'CIRCLE_NOT_CLOSED','can_use_as_historical_default':False,
                'difference_ticks':sum(widths)-printed_total}
    return {'status':'CONSISTENT_NOT_YET_NATAL_VALIDATED',
            'can_use_as_historical_default':False,'difference_ticks':0}


def report():
    return {
       'observed_total':triple(INFERRED_SUM),
       'observed_zi_wu':triple(OBSERVED[ZI]),
       'observed_other':triple(OBSERVED[1]),
       'candidate_365_2550':candidate_signature(CANDIDATE_365_2550),
       'literal_volume1_365_2050':candidate_signature(VOLUME1_PRINTED),
       'quarter_365_2500':candidate_signature(CLASSICAL_365_QUARTER),
       'later_365_2578':candidate_signature(LATER_365_2578),
       'candidate_reproduces_all_12':split_integers(CANDIDATE_365_2550)==OBSERVED,
       'literal_reproduces_all_12':False,
       'san_chen_online_other_30_4979_sum':triple(2*tick(30,43,80)+10*OCR_SAN_CHEN_OTHER),
       'san_chen_online_other_record_suspect':True,
       'volume1_gate':source_gate(VOLUME1_PRINTED,OBSERVED),
       'source_genealogy_proven':False,
       'same_physical_edition_verified':False,
       'observed_365_2550_original_glyph_verified':False,
       'P114_P117_P120_unchanged':True,
       'P120_independent_historical_holdouts':0,
       'complete_natal_chart_E3':0,
       'remote_CI':'NOT_RUN'}


class TestP129(unittest.TestCase):
    def test01(self):self.assertEqual(N,12)
    def test02(self):self.assertEqual(TICKS_PER_DEGREE,10000)
    def test03(self):self.assertEqual(ZI,0)
    def test04(self):self.assertEqual(WU,6)
    def test05(self):self.assertEqual(len(OBSERVED),12)
    def test06(self):self.assertEqual(OBSERVED[ZI],tick(30,43,80))
    def test07(self):self.assertEqual(OBSERVED[WU],tick(30,43,80))
    def test08(self):self.assertEqual(sum(x==tick(30,43,80) for x in OBSERVED),2)
    def test09(self):self.assertEqual(sum(x==tick(30,43,79) for x in OBSERVED),10)
    def test10(self):self.assertEqual(triple(INFERRED_SUM),(365,25,50))
    def test11(self):self.assertEqual(INFERRED_SUM,CANDIDATE_365_2550)
    def test12(self):self.assertEqual(divmod(CANDIDATE_365_2550,12),(304379,2))
    def test13(self):self.assertEqual(triple(304379),(30,43,79))
    def test14(self):self.assertEqual(split_integers(CANDIDATE_365_2550),OBSERVED)
    def test15(self):self.assertEqual(divmod(VOLUME1_PRINTED,12),(304337,6))
    def test16(self):self.assertEqual(triple(VOLUME1_PRINTED),(365,20,50))
    def test17(self):self.assertEqual(INFERRED_SUM-VOLUME1_PRINTED,tick(0,5,0))
    def test18(self):self.assertEqual(divmod(CLASSICAL_365_QUARTER,12),(304375,0))
    def test19(self):self.assertEqual(INFERRED_SUM-CLASSICAL_365_QUARTER,50)
    def test20(self):self.assertEqual(divmod(LATER_365_2578,12),(304381,6))
    def test21(self):self.assertNotEqual(LATER_365_2578,INFERRED_SUM)
    def test22(self):self.assertEqual(candidate_signature(CANDIDATE_365_2550)['remainder_ticks'],2)
    def test23(self):self.assertEqual(candidate_signature(VOLUME1_PRINTED)['remainder_ticks'],6)
    def test24(self):self.assertEqual(candidate_signature(CLASSICAL_365_QUARTER)['remainder_ticks'],0)
    def test25(self):self.assertRaises(ValueError,split_integers,VOLUME1_PRINTED)
    def test26(self):self.assertRaises(ValueError,split_integers,CANDIDATE_365_2550,(0,0))
    def test27(self):self.assertRaises(ValueError,split_integers,CANDIDATE_365_2550,(-1,6))
    def test28(self):self.assertEqual(triple(2*tick(30,43,80)+10*OCR_SAN_CHEN_OTHER),(365,85,50))
    def test29(self):self.assertNotEqual(2*tick(30,43,80)+10*OCR_SAN_CHEN_OTHER,CANDIDATE_365_2550)
    def test30(self):self.assertEqual(source_gate(VOLUME1_PRINTED,OBSERVED)['status'],'TEXTUAL_CLOSURE_ONLY')
    def test31(self):self.assertFalse(source_gate(VOLUME1_PRINTED,OBSERVED)['can_use_as_historical_default'])
    def test32(self):self.assertEqual(source_gate(VOLUME1_PRINTED,OBSERVED,True)['status'],'CIRCLE_NOT_CLOSED')
    def test33(self):self.assertEqual(source_gate(CANDIDATE_365_2550,OBSERVED,True)['status'],'CONSISTENT_NOT_YET_NATAL_VALIDATED')
    def test34(self):self.assertFalse(source_gate(CANDIDATE_365_2550,OBSERVED,True)['can_use_as_historical_default'])
    def test35(self):self.assertFalse(report()['source_genealogy_proven'])
    def test36(self):self.assertFalse(report()['same_physical_edition_verified'])
    def test37(self):self.assertFalse(report()['observed_365_2550_original_glyph_verified'])
    def test38(self):self.assertEqual(report()['P120_independent_historical_holdouts'],0)
    def test39(self):self.assertEqual(report()['complete_natal_chart_E3'],0)
    def test40(self):self.assertTrue(report()['P114_P117_P120_unchanged'])
    def test41(self):self.assertRaises(ValueError,tick,365,100,0)
    def test42(self):self.assertRaises(TypeError,tick,365,0,0.5)
    def test43(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')


if __name__=='__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
    unittest.main(verbosity=2)
