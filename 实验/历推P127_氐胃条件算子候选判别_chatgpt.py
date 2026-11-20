#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P127: Conditional interpretations from Xingxue Dacheng vol. 5.
These are *candidate* mappings over a received electronic text, not proven historical functions.
Electronic witness: https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷05
"""
import json
import unittest

EARTH_MONTHS = ('辰','戌','丑','未')
# For this test only, model the conventional season-to-branch partition.
# This mapping is NOT proven to be the original passage's boundary calendar.
SUMMER_MONTHS = ('巳','午','未')

EVIDENCE = {
 'di_verse': '四季氐宮作土看 餘時只把火相叅〈夏令只把火相兼辰戌丑未月作土〉',
 'di_chen': '氐十以後至夏令以火論餘以土論',
 'wei_verse': '胃四度分皆屬土 酉宮金土亦分明 若生四季皆言土 秋旺餘時只看金',
 'wei_chen': '胃度以土論之……胃九至十四度納音金又秋令庚辛生人金論',
 'di_boundary_other_section': '氐土二度至十度以土論……十度至十六度火垣',
 'wei_boundary_other_section': '胃土初度至十三度以土論……十二度至十五度以金論',
}

def di_candidate(degree, month_branch, boundary='include_ten', priority='earth_month_first'):
    """Precisely stated competing branch models, not an inferred single ancient rule."""
    if not 0 <= degree <= 16: raise ValueError('out of local cited degree range')
    if month_branch not in '子丑寅卯辰巳午未申酉戌亥': raise ValueError('bad month branch')
    if boundary not in ('include_ten','strictly_after_ten'): raise ValueError('bad boundary')
    if priority not in ('earth_month_first','summer_first'): raise ValueError('bad precedence')
    if degree < 10 or (degree == 10 and boundary == 'strictly_after_ten'):
        return '土'
    earth = month_branch in EARTH_MONTHS
    summer = month_branch in SUMMER_MONTHS
    if priority == 'earth_month_first': return '土' if earth else ('火' if summer else '土')
    return '火' if summer else '土'

def wei_candidate(degree, nayin_gold, autumn, stem, grammar='alternative_qualifiers'):
    """Compare plausible OR versus strict AND grammar for an explicit conditional passage."""
    if not 9 <= degree <= 14: raise ValueError('outside Chen stated window')
    if type(nayin_gold) is not bool or type(autumn) is not bool:
        raise ValueError('qualifiers require explicit boolean source')
    if stem not in '甲乙丙丁戊己庚辛壬癸': raise ValueError('bad stem')
    if grammar not in ('alternative_qualifiers','all_required'): raise ValueError('bad grammar')
    a=nayin_gold
    b=autumn and stem in '庚辛'
    return '金' if ((a or b) if grammar == 'alternative_qualifiers' else (a and b)) else '土'

def di_model_set(degree,month_branch):
    return {di_candidate(degree,month_branch,b,p) for b in
            ('include_ten','strictly_after_ten') for p in
            ('earth_month_first','summer_first')}

def wei_model_set(degree,nayin_gold,autumn,stem):
    return {wei_candidate(degree,nayin_gold,autumn,stem,g) for g in
            ('alternative_qualifiers','all_required')}

def report():
    return {
      'distinct_attested_chapter_contexts': ['卷五/宮度主用/二十八宿所屬宮度詩',
          '卷五/十二宮各度喜忌說','卷五/陳都憲十二宮安命論'],
      'di_at_ten_si_month': sorted(di_model_set(10,'巳')),
      'di_at_ten_wei_month': sorted(di_model_set(10,'未')),
      'di_at_eleven_wei_month': sorted(di_model_set(11,'未')),
      'di_at_eleven_wu_month':sorted(di_model_set(11,'午')),
      'wei_at_twelve_nayin_gold_without_autumn': sorted(wei_model_set(12,True,False,'甲')),
      'wei_at_thirteen_autumn_geng_without_nayin_gold':sorted(wei_model_set(13,False,True,'庚')),
      'wei_at_thirteen_all_true':sorted(wei_model_set(13,True,True,'辛')),
      'unresolved_di_boundary_ten': True,
      'unresolved_earth_month_summer_precedence':True,
      'unresolved_wei_grammar':True,
      'evidence_is_same_compilation_not_independent_natal_holdout':True,
      'old_models_P114_P117_P120_modified':False,
      'paper_ink_character_confirmed':0,
      'complete_historical_birth_chart_E3':0,
      'remote_CI':'NOT_RUN'
    }

class TestP127(unittest.TestCase):
    def test01(self): self.assertEqual(len(EVIDENCE),6)
    def test02(self): self.assertEqual(EARTH_MONTHS,('辰','戌','丑','未'))
    def test03(self): self.assertEqual(SUMMER_MONTHS,('巳','午','未'))
    def test04(self): self.assertIn('十以後',EVIDENCE['di_chen'])
    def test05(self): self.assertIn('納音金',EVIDENCE['wei_chen'])
    def test06(self): self.assertIn('庚辛',EVIDENCE['wei_chen'])
    def test07(self): self.assertEqual(di_candidate(9,'巳'), '土')
    def test08(self): self.assertEqual(di_candidate(10,'巳','include_ten'), '火')
    def test09(self): self.assertEqual(di_candidate(10,'巳','strictly_after_ten'), '土')
    def test10(self): self.assertEqual(di_candidate(11,'巳'), '火')
    def test11(self): self.assertEqual(di_candidate(11,'午'), '火')
    def test12(self): self.assertEqual(di_candidate(11,'未',priority='earth_month_first'), '土')
    def test13(self): self.assertEqual(di_candidate(11,'未',priority='summer_first'), '火')
    def test14(self): self.assertEqual(di_candidate(11,'辰'), '土')
    def test15(self): self.assertEqual(di_candidate(11,'酉'), '土')
    def test16(self): self.assertEqual(di_model_set(10,'巳'), {'土','火'})
    def test17(self): self.assertEqual(di_model_set(10,'未'), {'土','火'})
    def test18(self): self.assertEqual(di_model_set(11,'未'), {'土','火'})
    def test19(self): self.assertEqual(di_model_set(11,'午'), {'火'})
    def test20(self): self.assertEqual(wei_candidate(12,False,False,'甲'), '土')
    def test21(self): self.assertEqual(wei_candidate(12,True,False,'甲'), '金')
    def test22(self): self.assertEqual(wei_candidate(12,True,False,'甲',grammar='all_required'), '土')
    def test23(self): self.assertEqual(wei_candidate(13,False,True,'庚'), '金')
    def test24(self): self.assertEqual(wei_candidate(13,False,True,'庚',grammar='all_required'), '土')
    def test25(self): self.assertEqual(wei_candidate(13,True,True,'辛',grammar='all_required'), '金')
    def test26(self): self.assertEqual(wei_candidate(13,True,True,'甲',grammar='all_required'), '土')
    def test27(self): self.assertEqual(wei_model_set(12,True,False,'甲'), {'土','金'})
    def test28(self): self.assertEqual(wei_model_set(13,False,True,'庚'), {'土','金'})
    def test29(self): self.assertEqual(wei_model_set(13,True,True,'辛'), {'金'})
    def test30(self): self.assertTrue(report()['unresolved_di_boundary_ten'])
    def test31(self): self.assertTrue(report()['unresolved_wei_grammar'])
    def test32(self): self.assertFalse(report()['old_models_P114_P117_P120_modified'])
    def test33(self): self.assertEqual(report()['paper_ink_character_confirmed'],0)
    def test34(self): self.assertEqual(report()['complete_historical_birth_chart_E3'],0)
    def test35(self): self.assertEqual(report()['remote_CI'],'NOT_RUN')
    def test36(self): self.assertRaises(ValueError,di_candidate,17,'巳')
    def test37(self): self.assertRaises(ValueError,di_candidate,10,'猫')
    def test38(self): self.assertRaises(ValueError,wei_candidate,8,True,True,'庚')
    def test39(self): self.assertRaises(ValueError,wei_candidate,13,None,True,'庚')
    def test40(self): self.assertRaises(ValueError,wei_candidate,13,True,True,'Q')

if __name__ == '__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
    unittest.main(verbosity=2)
