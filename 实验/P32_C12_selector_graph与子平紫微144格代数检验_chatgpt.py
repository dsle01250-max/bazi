#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P32: C12 selector graph and Bazi-vs-Ziwei algebra.

Research-only reconstruction; no fate interpretation.

Core question:
Does Bazi minggong share a fixed C12 transformation with Ziwei minggong/shengong?

Important:
The algebra below uses the same abstract month index m=1..12 for selector-kernel
comparison. It does NOT assert that historical Bazi and Ziwei bind m to the same
physical/civil month register. Month binding remains source/version specific.
"""
from __future__ import annotations
import json
import unittest

BRANCHES=("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")

def br(i:int)->str:
    return BRANCHES[i%12]

def bazi_minggong_index(month:int,hour:int)->int:
    """Received Sanming-style selector.
    month=1..12; hour: 子=0 ... 亥=11.
    Algebraically B = 4 - m - h mod12.
    """
    if not 1<=month<=12 or not 0<=hour<12:
        raise ValueError
    return (4-month-hour)%12

def ziwei_minggong_index(month:int,hour:int)->int:
    """Received Ziwei selector: 寅起正月, from birth-month 子时 reverse to birth hour.
    ZM = m + 1 - h mod12.
    """
    if not 1<=month<=12 or not 0<=hour<12:
        raise ValueError
    return (month+1-hour)%12

def ziwei_shengong_index(month:int,hour:int)->int:
    """Received Ziwei selector: 寅起正月, from birth-month 子时 forward to birth hour.
    ZS = m + 1 + h mod12.
    """
    if not 1<=month<=12 or not 0<=hour<12:
        raise ValueError
    return (month+1+hour)%12

def dihedral_fit(source_fn,target_fn):
    """Search output-space D12 transforms y=a*x+c, a=+/-1."""
    rows=[]
    for a in (1,-1):
        for c in range(12):
            hits=sum(
                (a*source_fn(m,h)+c)%12==target_fn(m,h)
                for m in range(1,13) for h in range(12)
            )
            rows.append({"a":a,"c":c,"hits":hits,"n":144})
    rows.sort(key=lambda x:(x["hits"],x["a"]==-1),reverse=True)
    return rows

def selector_graph():
    return [
      {
        "id":"P4071_section2_solar_minggong",
        "tradition":"Dunhuang_P4071_930",
        "input_registers":["Sun/lodge position"],
        "selector":"solar-sign semantic field (section-specific)",
        "output_register":"C12 zodiac",
        "output_field":"命宫 (section-specific scholarly interpretation)",
        "evidence":"E2; same manuscript has competing 命宫 semantics",
        "warning":"NOT an Ascendant identity",
      },
      {
        "id":"P4071_minggongri",
        "tradition":"Dunhuang_P4071_930",
        "input_registers":["duty/natal lodge","Seven-Epoch/day-sequence context"],
        "selector":"lodge/day-system to zodiac semantic field",
        "output_register":"C12 zodiac",
        "output_field":"命宫日",
        "evidence":"E2",
        "warning":"research explicitly says this is not automatically western Ascendant",
      },
      {
        "id":"Japan1113_benming",
        "tradition":"Japanese_Sukuyodo_1113",
        "input_registers":["Ascendant sign"],
        "selector":"Ascendant",
        "output_register":"C12 zodiac/branch",
        "output_field":"本命宫",
        "evidence":"E2 + prior P27 astronomical discrimination",
      },
      {
        "id":"Japan1113_benzhu",
        "tradition":"Japanese_Sukuyodo_1113",
        "input_registers":["Moon sign"],
        "selector":"Moon",
        "output_register":"C12 zodiac/branch",
        "output_field":"本主宫",
        "evidence":"E2 + prior P27 astronomical discrimination",
      },
      {
        "id":"Japan1268_benming",
        "tradition":"Japanese_Sukuyodo_1268",
        "input_registers":["Moon sign"],
        "selector":"Moon-selected natal zodiac sign",
        "output_register":"C12 zodiac/branch",
        "output_field":"本命黄道宫",
        "evidence":"E2 semantic selector; exact ancient sign glyph still unread",
      },
      {
        "id":"Bazi_minggong",
        "tradition":"Sanming_received",
        "input_registers":["versioned month index m","double-hour h"],
        "selector":"B=4-m-h mod12",
        "output_register":"C12 earthly branch",
        "output_field":"命宫",
        "evidence":"E2 text + E1 algebra",
        "month_binding":"SOURCE_VERSIONED; selector-kernel test does not force lunar/jie/qi identity",
      },
      {
        "id":"Ziwei_minggong",
        "tradition":"Ziwei_Doushu_Quanshu_received",
        "input_registers":["lunar birth month m","double-hour h"],
        "selector":"ZM=m+1-h mod12",
        "output_register":"C12 earthly branch",
        "output_field":"命宫",
        "evidence":"E2 received text + E1 algebra",
      },
      {
        "id":"Ziwei_shengong",
        "tradition":"Ziwei_Doushu_Quanshu_received",
        "input_registers":["lunar birth month m","double-hour h"],
        "selector":"ZS=m+1+h mod12",
        "output_register":"C12 earthly branch",
        "output_field":"身宫",
        "evidence":"E2 received text + E1 algebra",
      },
    ]

def summary():
    shen_fit=dihedral_fit(bazi_minggong_index,ziwei_shengong_index)
    ming_fit=dihedral_fit(bazi_minggong_index,ziwei_minggong_index)
    invariant=all(
        (bazi_minggong_index(m,h)+ziwei_shengong_index(m,h))%12==5
        for m in range(1,13) for h in range(12)
    )
    exact_shen=[x for x in shen_fit if x["hits"]==144]
    exact_ming=[x for x in ming_fit if x["hits"]==144]
    rows=[]
    for m in range(1,13):
        for h in range(12):
            rows.append({
                "month":m,"hour_index":h,"hour_branch":br(h),
                "bazi":br(bazi_minggong_index(m,h)),
                "ziwei_ming":br(ziwei_minggong_index(m,h)),
                "ziwei_shen":br(ziwei_shengong_index(m,h)),
            })
    mirror_pairs={br(x):br(5-x) for x in range(12)}
    return {
      "experiment":"P32",
      "date":"2026-11-18",
      "coordinate":"branch index 子=0..亥=11",
      "formulas":{
        "Bazi_minggong":"B = 4 - m - h (mod12)",
        "Ziwei_minggong":"ZM = m + 1 - h (mod12)",
        "Ziwei_shengong":"ZS = m + 1 + h (mod12)",
      },
      "main_result":{
        "identity":"B + ZS = 5 (mod12), equivalently B = 5 - ZS",
        "all_144":invariant,
        "unique_exact_D12_transform_B_to_ZS":exact_shen,
        "exact_D12_transform_B_to_ZM":exact_ming,
        "best_B_to_ZM_D12_hits":ming_fit[0]["hits"],
        "best_B_to_ZM_D12_n":144,
        "interpretation":"Bazi minggong and Ziwei shengong are the same m+h cyclic kernel with reversed C12 orientation and a fixed zero-point shift; Ziwei minggong uses m-h and is a different selector family.",
      },
      "reflection_pairs":mirror_pairs,
      "source_examples":{
        "Ziwei_month1_zi":{"ming":br(ziwei_minggong_index(1,0)),"shen":br(ziwei_shengong_index(1,0))},
        "Ziwei_month1_chou":{"ming":br(ziwei_minggong_index(1,1)),"shen":br(ziwei_shengong_index(1,1))},
        "Ziwei_month1_yin":{"ming":br(ziwei_minggong_index(1,2)),"shen":br(ziwei_shengong_index(1,2))},
        "Sanming_month3_xu":{"ming":br(bazi_minggong_index(3,10))},
      },
      "selector_graph":selector_graph(),
      "historical_binding_warning":{
        "selector_kernel_equivalence":"PROVEN_E1",
        "same_real_birth_month_register":"NOT_PROVEN",
        "reason":"Ziwei received rule explicitly uses lunar birth month and leap-month handling; Bazi minggong month binding is source/version dependent in this project (jie/qi/received formulations must remain separate).",
      },
      "correction":{
        "supersedes_old_claim":"Old project note saying Bazi minggong = Ziwei minggong 'same formula' is algebraically false.",
        "new_claim":"Bazi minggong is fixed-reflection equivalent to Ziwei shengong at the abstract month-hour selector level.",
      },
      "grid":rows,
      "evidence":"E1 algebra on E2 received-text formulas; no new E3/E5 transmission claim",
    }

class T(unittest.TestCase):
    def test_01_source_examples_ziwei(self):
        self.assertEqual((br(ziwei_minggong_index(1,0)),br(ziwei_shengong_index(1,0))),("寅","寅"))
        self.assertEqual((br(ziwei_minggong_index(1,1)),br(ziwei_shengong_index(1,1))),("丑","卯"))
        self.assertEqual((br(ziwei_minggong_index(1,2)),br(ziwei_shengong_index(1,2))),("子","辰"))
    def test_02_source_example_sanming(self):
        self.assertEqual(br(bazi_minggong_index(3,10)),"卯")
    def test_03_exact_reflection_all_144(self):
        for m in range(1,13):
            for h in range(12):
                self.assertEqual((bazi_minggong_index(m,h)+ziwei_shengong_index(m,h))%12,5)
    def test_04_unique_D12_B_to_ZS(self):
        exact=[x for x in dihedral_fit(bazi_minggong_index,ziwei_shengong_index) if x["hits"]==144]
        self.assertEqual(exact,[{"a":-1,"c":5,"hits":144,"n":144}])
    def test_05_no_D12_B_to_ZM(self):
        fit=dihedral_fit(bazi_minggong_index,ziwei_minggong_index)
        self.assertFalse(any(x["hits"]==144 for x in fit))
        self.assertEqual(fit[0]["hits"],24)
    def test_06_same_sum_kernel(self):
        # B=4-(m+h); ZS=1+(m+h)
        for m in range(1,13):
            for h in range(12):
                s=(m+h)%12
                self.assertEqual(bazi_minggong_index(m,h),(4-s)%12)
                self.assertEqual(ziwei_shengong_index(m,h),(1+s)%12)
    def test_07_ziwei_ming_is_difference_kernel(self):
        for m in range(1,13):
            for h in range(12):
                self.assertEqual(ziwei_minggong_index(m,h),(m+1-h)%12)
    def test_08_graph_has_distinct_selectors(self):
        ids={x["id"] for x in selector_graph()}
        self.assertTrue({"P4071_section2_solar_minggong","Japan1113_benming","Japan1268_benming",
                         "Bazi_minggong","Ziwei_minggong","Ziwei_shengong"}.issubset(ids))

if __name__=="__main__":
    s=summary()
    print(json.dumps({k:v for k,v in s.items() if k!="grid"},ensure_ascii=False,indent=2,sort_keys=True))
    unittest.main(argv=["p32"],exit=False,verbosity=2)
