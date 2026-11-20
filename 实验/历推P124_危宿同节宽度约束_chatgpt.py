#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P124: 星学大成卷五危宿区间内部计数与整体零点平移负控。

Electronic witnesses, NOT independent ink readings:
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷05
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷01
亥危13..18与子危初..12均属卷五《十二宫各度喜忌说》。
陈都宪段危13..15末；郑幼学段危6..15只是论断区间，非全宿宽。
"""
from dataclasses import dataclass
import json
import unittest

@dataclass(frozen=True)
class Witness:
    subsection: str
    palace: str
    lo: int
    hi: int
    claim: str

EARLY_ZI = Witness('十二宫各度喜忌说','子',0,12,'SPAN')
EARLY_HAI = Witness('十二宫各度喜忌说','亥',13,18,'SPAN')
CHEN_HAI = Witness('陈都宪/亥宫安命论','亥',13,15,'FINAL_LABEL')
ZHENG = Witness('郑幼学二十八宿元髓血脉经','不定',6,15,'TREATMENT_SPAN')
VERSE_WIDTH = 16
HOLDOUTS = [('子','虚6','丑','斗17'),('子','女3','丑','斗3'),('丑','斗19','子','虚8')]

def labels(w):
    if w.lo < 0 or w.hi < w.lo:raise ValueError('bad interval')
    return set(range(w.lo,w.hi+1))

def early_partition():
    if EARLY_ZI.subsection != EARLY_HAI.subsection:raise ValueError('different sections')
    a,b=labels(EARLY_ZI),labels(EARLY_HAI)
    return {'zi':len(a),'hai':len(b),'overlap':len(a&b),
            'total':len(a|b),'first':min(a|b),'last':max(a|b),
            'gap':len(set(range(min(a|b),max(a|b)+1))-(a|b))}

def translated(seq,shift):
    if not isinstance(shift,int):raise TypeError('integer label shift only')
    return [x+shift for x in seq]

def span_width(seq):
    if not seq or sorted(seq)!=list(range(min(seq),max(seq)+1)):
        raise ValueError('noncontinuous labels')
    return max(seq)-min(seq)+1

def step_from_wei13(last,first_shi,steps=6):
    path=[('危',i) for i in range(13,last+1)]
    path += [('室',i) for i in range(first_shi,first_shi+18)]
    if steps < 0 or steps >= len(path):raise ValueError('unsupported steps')
    return path[steps]

def report():
    p=early_partition(); base=list(range(VERSE_WIDTH)); shifted=translated(base,3)
    return {'witnesses':{'early_zi':[0,12],'early_hai':[13,18],
             'chen_hai_final':15,'zheng_treatment':[6,15]},
             'early_partition':p,'verse_approx_width':VERSE_WIDTH,
             'implied_width_if_zero_based':p['last']+1,
             'excess_labels':p['total']-VERSE_WIDTH,
             'translation_plus3':[min(shifted),max(shifted)],
             'translation_preserves_width':span_width(shifted)==VERSE_WIDTH,
             'translation_reproduces_early_0_to_18':set(shifted)==labels(EARLY_ZI)|labels(EARLY_HAI),
             'chen_zero_based_wei13_plus6':step_from_wei13(15,0),
             'mixed_wei13_plus6':step_from_wei13(16,0),
             'zheng_asserts_last_degree':False,
             'historical_transcription_error_proven':False,
             'alternate_epoch_proven':False,
             'independent_ancient_print_glyph_verified':False,
             'external_independent_edition_count':0,
             'pre_registered_zi_chou_holdouts':HOLDOUTS,
             'holdouts_verified':0,'historical_E3_full_natal':0,'remote_CI':'NOT_RUN'}

class P124Tests(unittest.TestCase):
    def test_same_early_section(self):self.assertEqual(EARLY_ZI.subsection,EARLY_HAI.subsection)
    def test_distinct_early_palaces(self):self.assertNotEqual(EARLY_ZI.palace,EARLY_HAI.palace)
    def test_early_zi13(self):self.assertEqual(len(labels(EARLY_ZI)),13)
    def test_early_hai6(self):self.assertEqual(len(labels(EARLY_HAI)),6)
    def test_early_no_overlap(self):self.assertEqual(early_partition()['overlap'],0)
    def test_early_no_gap(self):self.assertEqual(early_partition()['gap'],0)
    def test_early_total19(self):self.assertEqual(early_partition()['total'],19)
    def test_early_first0(self):self.assertEqual(early_partition()['first'],0)
    def test_early_last18(self):self.assertEqual(early_partition()['last'],18)
    def test_implied_width19(self):self.assertEqual(report()['implied_width_if_zero_based'],19)
    def test_verse16(self):self.assertEqual(VERSE_WIDTH,16)
    def test_difference3(self):self.assertEqual(report()['excess_labels'],3)
    def test_H16_no_cover_18(self):self.assertNotIn(18,range(VERSE_WIDTH))
    def test_H19_cover(self):self.assertEqual(labels(EARLY_ZI)|labels(EARLY_HAI),set(range(19)))
    def test_CHEN_final15(self):self.assertEqual(CHEN_HAI.hi,15)
    def test_CHEN_within_H16(self):self.assertTrue(max(labels(CHEN_HAI))<16)
    def test_ZHENG_range10(self):self.assertEqual(len(labels(ZHENG)),10)
    def test_ZHENG_is_treatment(self):self.assertEqual(ZHENG.claim,'TREATMENT_SPAN')
    def test_translated_width16(self):self.assertEqual(span_width(translated(list(range(16)),3)),16)
    def test_translated_starts3(self):self.assertEqual(translated(list(range(16)),3)[0],3)
    def test_translated_ends18(self):self.assertEqual(translated(list(range(16)),3)[-1],18)
    def test_translation_fails_zero_start(self):self.assertFalse(report()['translation_reproduces_early_0_to_18'])
    def test_CHEN_discrete_6(self):self.assertEqual(step_from_wei13(15,0),('室',3))
    def test_mixed_discrete_6(self):self.assertEqual(step_from_wei13(16,0),('室',2))
    def test_models_different(self):self.assertNotEqual(step_from_wei13(15,0),step_from_wei13(16,0))
    def test_no_ink(self):self.assertFalse(report()['independent_ancient_print_glyph_verified'])
    def test_no_independent_edition(self):self.assertEqual(report()['external_independent_edition_count'],0)
    def test_not_proven_transcription_error(self):self.assertFalse(report()['historical_transcription_error_proven'])
    def test_not_proven_epoch(self):self.assertFalse(report()['alternate_epoch_proven'])
    def test_holdouts_unchecked(self):self.assertEqual(report()['holdouts_verified'],0)
    def test_E3_unverified(self):self.assertEqual(report()['historical_E3_full_natal'],0)
    def test_no_CI(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')
    def test_bad_span(self):
        with self.assertRaises(ValueError):labels(Witness('x','子',4,3,'SPAN'))
    def test_bad_translation(self):
        with self.assertRaises(TypeError):translated([0],1.2)
    def test_bad_contiguity(self):
        with self.assertRaises(ValueError):span_width([0,2])
    def test_bad_step(self):
        with self.assertRaises(ValueError):step_from_wei13(15,0,-1)
    def test_json(self):self.assertEqual(json.loads(json.dumps(report(),ensure_ascii=False))['early_partition']['total'],19)

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
