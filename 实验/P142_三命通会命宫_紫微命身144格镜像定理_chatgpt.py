#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P142 D01/D02: 144-input formal structural comparison of Sanming Tonghui
命宫, and seven-volume Ming Ziwei Quanshu 命宫/身宫.

Theorem is exact under identical month/hour symbolic inputs, NOT 144
independent historical evidence records or a diffusion/transmission proof.
Texts consulted are electronic transcriptions, not source leaf verification.
Run with Python3 standard library to execute unit tests and JSON report.
"""
import json
import unittest
from collections import Counter

BRANCHES="子丑寅卯辰巳午未申酉戌亥"
MONTHS=range(1,13)
HOURS=range(12)

def require_inputs(month, hour_idx):
    if type(month) is not int or not 1<=month<=12:
        raise ValueError("Requires explicit same-system month ordinal 1..12")
    if type(hour_idx) is not int or not 0<=hour_idx<12:
        raise ValueError("Requires explicit Zi=0..Hai=11 hour branch index")

def sanming_ming(month,hour_idx):
    """正月子，月逆行；生日时叠在月位、顺计到卯；
    B=(4-month-hour_index)%12 on branches starting 子=0.
    """
    require_inputs(month,hour_idx)
    return (4-month-hour_idx)%12

def ziwei_ming(month,hour_idx):
    """正月寅，月顺行；起子时，逆数到出生时辰安命."""
    require_inputs(month,hour_idx)
    return (month+1-hour_idx)%12

def ziwei_shen(month,hour_idx):
    """正月寅，月顺行；起子时，顺数到出生时辰安身."""
    require_inputs(month,hour_idx)
    return (month+1+hour_idx)%12

def mirrored_branch(branch_idx):
    if type(branch_idx) is not int or not 0<=branch_idx<12:
        raise ValueError("Output is twelve-branch palace index")
    return (5-branch_idx)%12

def relabel_ziwei_month(month):
    """Formal dihedral reindex, NOT a historical month convention."""
    if type(month) is not int or not 1<=month<=12:
        raise ValueError("Symbolic month ordinal 1..12 required")
    return ((3-month-1)%12)+1

def residual(month_b,hour_b,month_z,hour_z):
    """If systems encode month/hour differently, loss of mirror:
    B(m_b,h_b)+S(m_z,h_z)-5=(m_z-m_b)+(h_z-h_b) (mod 12).
    This is not an identifiable decomposition without other information.
    """
    return (sanming_ming(month_b,hour_b)
            +ziwei_shen(month_z,hour_z)-5)%12

def all_cells():
    return [
        {"month":m,"hour_branch":BRANCHES[h],
         "bazi_ming":BRANCHES[sanming_ming(m,h)],
         "ziwei_ming":BRANCHES[ziwei_ming(m,h)],
         "ziwei_shen":BRANCHES[ziwei_shen(m,h)],
         "mirror_ok":sanming_ming(m,h)==mirrored_branch(ziwei_shen(m,h)),
         "reflected_ziwei_month":relabel_ziwei_month(m),
         "month_reflection_ok":sanming_ming(m,h)==ziwei_ming(relabel_ziwei_month(m),h),
         "ziwei_ming_minus_bazi_ming":(ziwei_ming(m,h)-sanming_ming(m,h))%12
         }
        for m in MONTHS for h in HOURS]

def scan_dihedral():
    fixed_rotations={str(k):sum(sanming_ming(m,h)==(ziwei_shen(m,h)+k)%12
                           for m in MONTHS for h in HOURS) for k in range(12)}
    fixed_reflections={str(k):sum(sanming_ming(m,h)==(k-ziwei_shen(m,h))%12
                             for m in MONTHS for h in HOURS) for k in range(12)}
    return {"fixed_rotation_hits":fixed_rotations,
            "fixed_reflection_hits":fixed_reflections}

def report():
    cells=all_cells()
    return {
        "phase":"P142", "kind":"E1_EXACT_SYMBOLIC_IDENTITY_NOT_HISTORICAL_MATCH_RATE",
        "assumptions":["Same month numbering m=1..12",
                       "Same hour branch h, 子=0..亥=11",
                       "Sanming 月逆/时顺至卯 and Ziwei 月顺/身时顺 formulas",
                       "Treat formulas as electronic transcription; historical printed plates NOT newly read"],
        "equations":{"B":"(4-m-h)%12","Z_ming":"(m+1-h)%12",
                     "Z_shen":"(m+1+h)%12",
                     "unique_fixed_output_reflection":"B=(5-Z_shen)%12",
                     "relabelled_month_equivalence":"B(m,h)=Z_ming((3-m) mod12,h)",
                     "input_mismatch_residual":"B(mB,hB)+Z_shen(mZ,hZ)-5=(mZ-mB)+(hZ-hB) mod12"},
        "n_cells":len(cells),
        "fixed_reflection_pass":sum(x["mirror_ok"] for x in cells),
        "relabelled_month_pass":sum(x["month_reflection_ok"] for x in cells),
        "direct_ming_match":sum(x["bazi_ming"]==x["ziwei_ming"] for x in cells),
        "direct_shen_match":sum(x["bazi_ming"]==x["ziwei_shen"] for x in cells),
        "ziwei_ming_minus_bazi_ming_distribution":dict(Counter(
            str(x["ziwei_ming_minus_bazi_ming"]) for x in cells)),
        "dihedral":scan_dihedral(),
        "reflected_palace_pairs":[[BRANCHES[k],BRANCHES[mirrored_branch(k)]]
                                  for k in range(12) if k<mirrored_branch(k)],
        "month_map":[{"bazi_month":m,"reflected_ziwei_month":relabel_ziwei_month(m)}
                      for m in MONTHS],
        "same_input_example":{"month":3,"hour":"戌",
            "bazi_ming":"卯","ziwei_ming":"午","ziwei_shen":"寅"},
        "full_grid":cells,
        "original_7vol_jinshi_plate_frame":None,
        "unresolved_input_semantics":[
            "是否同用朔望月或节气月/月将",
            "闰月是否同一有效月序",
            "是否同用地方时/真太阳时/不等时与日界",
            "是否在古刊不同版本使用同一原点/方向/包含端点"],
        "transmission_or_historical_use":"UNOBSERVED_E3_E4_E5_OPEN"
    }

class Tests(unittest.TestCase):
    def test_144_total(self):self.assertEqual(len(all_cells()),144)
    def test_all_mirror(self):
        self.assertEqual(sum(x["mirror_ok"] for x in all_cells()),144)
    def test_all_month_relabel(self):
        self.assertEqual(sum(x["month_reflection_ok"] for x in all_cells()),144)
    def test_no_direct_ming_same_input(self):
        self.assertEqual(sum(x["bazi_ming"]==x["ziwei_ming"] for x in all_cells()),0)
    def test_no_direct_shen_same_input(self):
        self.assertEqual(sum(x["bazi_ming"]==x["ziwei_shen"] for x in all_cells()),0)
    def test_unique_reflection_among_twelve(self):
        self.assertEqual([int(k) for k,v in scan_dihedral()["fixed_reflection_hits"].items() if v==144],[5])
    def test_no_perfect_rotation(self):
        self.assertEqual(max(scan_dihedral()["fixed_rotation_hits"].values()),24)
    def test_odd_displacements_each_24(self):
        expected={str(k):24 for k in (1,3,5,7,9,11)}
        self.assertEqual(report()["ziwei_ming_minus_bazi_ming_distribution"],expected)
    def test_reflection_involution(self):
        self.assertTrue(all(mirrored_branch(mirrored_branch(k))==k for k in range(12)))
    def test_no_reflection_fixed_point(self):
        self.assertFalse(any(mirrored_branch(k)==k for k in range(12)))
    def test_six_reflection_pairs(self):
        self.assertEqual(len(report()["reflected_palace_pairs"]),6)
    def test_month_reflection_involution(self):
        self.assertTrue(all(relabel_ziwei_month(relabel_ziwei_month(m))==m for m in MONTHS))
    def test_month_relabel_specimen(self):
        self.assertEqual([relabel_ziwei_month(m) for m in (1,2,3,12)],[2,1,12,3])
    def test_three_month_xu_hour(self):
        idx=BRANCHES.index("戌")
        self.assertEqual(tuple(BRANCHES[f(3,idx)] for f in
                               (sanming_ming,ziwei_ming,ziwei_shen)),("卯","午","寅"))
    def test_same_inputs_zero_residual(self):
        self.assertTrue(all(residual(m,h,m,h)==0 for m in MONTHS for h in HOURS))
    def test_one_month_offset_breaks_mirror(self):
        self.assertEqual(residual(3,5,4,5),1)
    def test_one_hour_offset_breaks_mirror(self):
        self.assertEqual(residual(3,5,3,6),1)
    def test_compensating_offsets_unidentifiable(self):
        self.assertEqual(residual(3,5,4,4),0)
    def test_reject_bad_input(self):
        for invalid in (0,13,None,True,"3"):
            with self.assertRaises(ValueError):sanming_ming(invalid,0)
        with self.assertRaises(ValueError):ziwei_ming(1,"巳")
    def test_evidence_not_inflated(self):
        self.assertEqual(report()["transmission_or_historical_use"],"UNOBSERVED_E3_E4_E5_OPEN")

if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(Tests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps(report(),ensure_ascii=False,indent=2))
