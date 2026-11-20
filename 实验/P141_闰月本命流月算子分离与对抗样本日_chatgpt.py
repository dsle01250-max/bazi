#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P141: strict layer-typed leap-month selector and discriminating-day registry.
E1 mathematical test only. No Ming original chart leaf newly verified.
Standard-library Python 3; execute directly for 18 tests and JSON report.
"""
from enum import Enum
from datetime import date, timedelta
import json
import unittest

class Layer(Enum):
    NATAL_MING_SHEN="NATAL_MING_SHEN"
    FLOW_DOUJUN="FLOW_DOUJUN"
    NATAL_MONTH_STAR="NATAL_MONTH_STAR"
    BAZI_MINGGONG="BAZI_MINGGONG"

POLICIES={
    Layer.NATAL_MING_SHEN:("all_next","all_same","natal_half_late"),
    Layer.FLOW_DOUJUN:("flow_half","flow_all_next"),
}
BR="子丑寅卯辰巳午未申酉戌亥"
LEAP2_1583_START=date(1583,3,24)
LEAP2_1583_END_EXCLUSIVE=date(1583,4,22)

def select_month(layer,policy,month,is_leap,day,length=29):
    """Effective symbolic month; excludes date conversion and year policy.

    all_next: Ming 7-volume 安身命 e-transcription / 2010 quoted Wang Q&A.
    all_same: comparison only, not necessarily an attested historical rule.
    natal_half_late: some later natal schools; no verified Ming print source.
    flow_half: later flow-month/斗君-specific 1..15 and 16..end rule.
    """
    if layer not in POLICIES or policy not in POLICIES[layer]:
        raise ValueError("unsupported or non-evidenced layer-policy combination")
    if (type(month)!=int or not 1<=month<=12
            or type(day)!=int or not 1<=day<=length
            or length not in(29,30) or type(is_leap)!=bool):
        raise ValueError("invalid explicitly typed historical lunisolar date")
    if not is_leap:
        return month
    if policy in ("all_next","flow_all_next"):
        choice=month+1
    elif policy=="all_same":
        choice=month
    else:
        choice=month if day<=15 else month+1
    if choice==13:
        raise ValueError("leap December to following year needs an explicit year policy")
    return choice

def ziwei_mingshen(m,h):
    if type(m)!=int or not 1<=m<=12 or h not in BR or len(h)!=1:
        raise ValueError("valid month 1-12 and hour branch required")
    i=(2+m-1)%12
    j=BR.index(h)
    return BR[(i-j)%12],BR[(i+j)%12]

def sanming_tonghui_minggong(m,h):
    """Ming 命宮 of 三命通會 vol2: 正月起子，月逆；生時放月位，
    逐時順數至卯，終宮即命。This is not Ziwei 安身命.
    e-text from Wikisource 四庫 transcription; early printed plate not checked.
    """
    if type(m)!=int or not 1<=m<=12 or h not in BR or len(h)!=1:
        raise ValueError("valid moon month and hour branch required")
    month_position=(-(m-1))%12
    return BR[(month_position+BR.index("卯")-BR.index(h))%12]

def distinguishing_days(policy_a,policy_b,layer=Layer.NATAL_MING_SHEN):
    if policy_a==policy_b:
        raise ValueError("need distinct competing rules")
    return [d for d in range(1,30)
            if select_month(layer,policy_a,2,True,d)!=
               select_month(layer,policy_b,2,True,d)]

def report():
    dates=[]
    for day in (1,14,15,16,29):
        vals={}
        for layer,policy in (
            (Layer.NATAL_MING_SHEN,"all_next"),
            (Layer.NATAL_MING_SHEN,"all_same"),
            (Layer.NATAL_MING_SHEN,"natal_half_late"),
            (Layer.FLOW_DOUJUN,"flow_half")):
            key=layer.value+"::"+policy
            vals[key]=select_month(layer,policy,2,True,day)
        dates.append({"lunar_day":day,"proleptic_gregorian":
                      (LEAP2_1583_START+timedelta(days=day-1)).isoformat(),
                      "effective_month_by_layer":vals})
    return {
        "phase":"P141", "scope":"B01->D01 chart input, E1 layer-typed",
        "new_original_chart_glyphs_verified":0,
        "ming_print_scan":"Japan 7-volume book 2, 266 total frames, volume6 frames 193..250 (58 frames)",
        "candidate_jinshi_exact_frame":None,
        "wanli_11_leap2_length_days":(LEAP2_1583_END_EXCLUSIVE-LEAP2_1583_START).days,
        "policy_evidence":{
            "natal_all_next":"Ming edition electronical clause plus 2010 later Wang transcription",
            "natal_half_late":"later author says some natal schools; NOT demonstrated Ming seven-volume convention",
            "flow_half":"later 中洲派 流月/流日 and 斗數精成 斗君流月, not natal",
            "all_same":"null-hypothesis mathematical comparator only"},
        "distinct_natal_same_vs_half_days":distinguishing_days("all_same","natal_half_late"),
        "distinct_natal_next_vs_half_days":distinguishing_days("all_next","natal_half_late"),
        "distinct_natal_next_vs_same_days":distinguishing_days("all_next","all_same"),
        "dates":dates,
        "cross_tradition_example":{"month":3,"hour":"戌",
             "sanming_tonghui_minggong":sanming_tonghui_minggong(3,"戌"),
             "ziwei_ming":ziwei_mingshen(3,"戌")[0],
             "interpretation":"same names but different algorithms; symbolic E1 only"},
        "historical_validation":"Ming Jinshi already-exposed sample remains post-hoc. E3/E4/E5 OPEN"
    }

class Tests(unittest.TestCase):
    def test_layer_natal_day15(self):
        self.assertEqual(select_month(Layer.NATAL_MING_SHEN,"all_next",2,True,15),3)
    def test_layer_flow_day15(self):
        self.assertEqual(select_month(Layer.FLOW_DOUJUN,"flow_half",2,True,15),2)
    def test_layer_flow_day16(self):
        self.assertEqual(select_month(Layer.FLOW_DOUJUN,"flow_half",2,True,16),3)
    def test_layer_natal_day16(self):
        self.assertEqual(select_month(Layer.NATAL_MING_SHEN,"all_next",2,True,16),3)
    def test_natal_half_day15(self):
        self.assertEqual(select_month(Layer.NATAL_MING_SHEN,"natal_half_late",2,True,15),2)
    def test_natal_half_day16(self):
        self.assertEqual(select_month(Layer.NATAL_MING_SHEN,"natal_half_late",2,True,16),3)
    def test_wang_not_half(self):
        self.assertEqual([select_month(Layer.NATAL_MING_SHEN,"all_next",2,True,k)
                          for k in (14,15,16)],[3]*3)
    def test_same_vs_half_falsifier(self):
        self.assertEqual(distinguishing_days("all_same","natal_half_late"),list(range(16,30)))
    def test_next_vs_half_falsifier(self):
        self.assertEqual(distinguishing_days("all_next","natal_half_late"),list(range(1,16)))
    def test_next_vs_same_falsifier(self):
        self.assertEqual(distinguishing_days("all_next","all_same"),list(range(1,30)))
    def test_natal_month_star_requires_own_rule(self):
        with self.assertRaises(ValueError):
            select_month(Layer.NATAL_MONTH_STAR,"all_next",2,True,15)
    def test_bazi_rule_not_ziwei(self):
        self.assertEqual(sanming_tonghui_minggong(3,"戌"),"卯")
        self.assertEqual(ziwei_mingshen(3,"戌")[0],"午")
    def test_natal_palace_difference_1583_day15(self):
        self.assertEqual(ziwei_mingshen(2,"巳"),("戌","申"))
        self.assertEqual(ziwei_mingshen(3,"巳"),("亥","酉"))
    def test_bad_layer_policy(self):
        with self.assertRaises(ValueError):
            select_month(Layer.FLOW_DOUJUN,"all_same",2,True,15)
    def test_bad_month_day(self):
        with self.assertRaises(ValueError):
            select_month(Layer.NATAL_MING_SHEN,"all_next",2,True,30,29)
    def test_no_boolean_coercion(self):
        with self.assertRaises(ValueError):
            select_month(Layer.NATAL_MING_SHEN,"all_next",2,1,15)
    def test_leap12_rejected(self):
        with self.assertRaisesRegex(ValueError,"December"):
            select_month(Layer.NATAL_MING_SHEN,"all_next",12,True,20)
    def test_non_leap_identity(self):
        self.assertEqual(select_month(Layer.NATAL_MING_SHEN,"all_next",2,False,15),2)

if __name__=="__main__":
    results=unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(Tests))
    if not results.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps(report(),ensure_ascii=False,indent=2))
