#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P31: versioned temporal-register -> pillars / C12 field pipeline.

Research target only. No fate interpretation.

Cases:
- Han Zhen 1019: Chinese same-day calibration, full four pillars.
- Japan 1113 Sukuyodo: +1 technical-day calibration; NO Chinese five-rat hour stem.
- Ouyang Xiu 1007: source-conflict control; excluded from boundary fitting.
"""
from __future__ import annotations

import importlib.util
import json
from dataclasses import asdict, dataclass
from pathlib import Path
import sys
import unittest
from typing import Any, Optional

source=Path(__file__).with_name("历史排盘引擎P8_版本化字段契约_chatgpt.py")
spec=importlib.util.spec_from_file_location("p8_hist_engine_p31",source)
p8=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=p8
spec.loader.exec_module(p8)

MINGGONG_BRANCHES=("寅","卯","辰","巳","午","未","申","酉","戌","亥","子","丑")

@dataclass(frozen=True)
class IdentityMetadata:
    raw_source_label: str
    normalized_identity: Optional[str]
    identity_confidence: str
    textual_emendation: str

def bazi_minggong_branch(month_index:int, hour_branch:str)->str:
    """P21 / Sanming received month-hour quantizer.
    month_index: 寅月=1 ... 丑月=12. Output is C12 branch, NOT Ascendant.
    """
    if not 1<=month_index<=12 or hour_branch not in MINGGONG_BRANCHES:
        raise ValueError("Need month_index 1..12 and a valid double-hour branch")
    h=MINGGONG_BRANCHES.index(hour_branch)+1
    return MINGGONG_BRANCHES[(13-month_index-h)%12]

def temporal_stage(record_day:str, hour_branch:str, technical_day_offset:int,
                   boundary_operator:str, hour_stem_operator:Optional[str])->dict[str,Any]:
    if technical_day_offset not in (-1,0,1):
        raise ValueError("technical_day_offset must be explicit -1/0/+1")
    technical=p8.shift_stem_branch(record_day,technical_day_offset)
    if hour_stem_operator is None:
        technical_hour=None
    elif hour_stem_operator=="five_rat":
        technical_hour=p8.hour_pillar(technical[0],hour_branch)
    else:
        raise ValueError("Unknown hour_stem_operator")
    return {
        "record_sexagenary_day":record_day,
        "hour_branch":hour_branch,
        "technical_day_offset_from_record":technical_day_offset,
        "technical_sexagenary_day":technical,
        "boundary_operator":boundary_operator,
        "hour_stem_operator":hour_stem_operator,
        "technical_hour_pillar":technical_hour,
    }

def build_pipeline(
    case_id:str,
    identity:IdentityMetadata,
    *,
    record_day:str,
    hour_branch:str,
    technical_day_offset:int,
    boundary_operator:str,
    year_pillar:Optional[str]=None,
    solar_month_index:Optional[int]=None,
    month_basis:Optional[str]=None,
    month_stem_operator:Optional[str]=None,
    hour_stem_operator:Optional[str]=None,
    attested_pillars:Optional[list[str]]=None,
    c12_inputs:Optional[dict[str,str]]=None,
    c12_selectors:tuple[str,...]=(),
    calibration_role:str="control",
)->dict[str,Any]:
    t=temporal_stage(record_day,hour_branch,technical_day_offset,
                     boundary_operator,hour_stem_operator)
    month=None
    if month_stem_operator is not None:
        if month_stem_operator!="five_tiger":
            raise ValueError("Unknown month_stem_operator")
        if year_pillar is None or solar_month_index is None:
            raise ValueError("five_tiger needs explicit year pillar and month index")
        if month_basis not in ("solar_jie_month","source_explicit_month_register"):
            raise ValueError("month basis must be explicit; no lunar/solar silent coercion")
        month=p8.month_pillar(year_pillar[0],solar_month_index)

    full=None
    if all((year_pillar,month,t["technical_sexagenary_day"],t["technical_hour_pillar"])):
        full=[year_pillar,month,t["technical_sexagenary_day"],t["technical_hour_pillar"]]

    inputs=c12_inputs or {}
    c12={}
    for selector in c12_selectors:
        if selector=="bazi_minggong_month_hour":
            if solar_month_index is None:
                raise ValueError("bazi minggong selector needs explicit month index")
            c12[selector]={
                "input_domain":"month_index + double-hour branch",
                "branch":bazi_minggong_branch(solar_month_index,hour_branch),
                "status":"computed_unattested",
            }
        elif selector=="ascendant_sign_to_branch":
            sign=inputs["ascendant_sign"]
            c12[selector]={
                "input_domain":"attested zodiac sign",
                "input_sign":sign,
                "branch":p8.sign_to_branch(sign),
                "status":"archival_sign_reencoded",
            }
        elif selector=="moon_sign_to_branch":
            sign=inputs["moon_sign"]
            c12[selector]={
                "input_domain":"attested lunar zodiac sign",
                "input_sign":sign,
                "branch":p8.sign_to_branch(sign),
                "status":"archival_sign_reencoded",
            }
        else:
            raise ValueError(f"Unknown C12 selector: {selector}")

    return {
        "engine":"P31-versioned-temporal-to-chart-field-pipeline-v0.1",
        "case":case_id,
        "identity_metadata":asdict(identity),
        "temporal":t,
        "pillar_policy":{
            "month_basis":month_basis,
            "month_stem_operator":month_stem_operator,
            "hour_stem_operator":hour_stem_operator,
        },
        "computed":{
            "year_pillar":year_pillar,
            "month_pillar":month,
            "day_pillar":t["technical_sexagenary_day"],
            "hour_pillar":t["technical_hour_pillar"],
            "four_pillars":full,
        },
        "attested_pillars":attested_pillars,
        "pillar_match":None if attested_pillars is None or full is None else full==attested_pillars,
        "c12_fields":c12,
        "calibration_role":calibration_role,
    }

def han_zhen_1019(offset:int=0, raw_label:str="韩琦丞相")->dict[str,Any]:
    return build_pipeline(
        "Han_Zhen_1019",
        IdentityMetadata(raw_label,"韩缜（韩庄敏）","HIGH_CONFIDENCE_RECONSTRUCTION","UNATTESTED"),
        record_day="甲子",hour_branch="寅",
        technical_day_offset=offset,
        boundary_operator="source_specific_same_day" if offset==0 else "forced_counter_model",
        year_pillar="己未",solar_month_index=7,month_basis="solar_jie_month",
        month_stem_operator="five_tiger",hour_stem_operator="five_rat",
        attested_pillars=["己未","壬申","甲子","丙寅"],
        c12_selectors=("bazi_minggong_month_hour",),
        calibration_role="boundary_and_four_pillar_calibration",
    )

def japan_1113()->dict[str,Any]:
    return build_pipeline(
        "Japan_Sukuyodo_1113",
        IdentityMetadata("1113 horoscope subject",None,"ANONYMOUS","NOT_APPLICABLE"),
        record_day="戊申",hour_branch="丑",technical_day_offset=1,
        boundary_operator="P24_P27_sukuyodo_dual_day_register",
        hour_stem_operator=None,
        c12_inputs={"ascendant_sign":"天蝎","moon_sign":"人马"},
        c12_selectors=("ascendant_sign_to_branch","moon_sign_to_branch"),
        calibration_role="boundary_and_C12_interface_calibration",
    )

def ouyang_1007(offset:int)->dict[str,Any]:
    return build_pipeline(
        f"Ouyang_Xiu_1007_offset_{offset:+d}",
        IdentityMetadata("欧阳永叔","欧阳修","SECURE","NOT_APPLICABLE"),
        record_day="乙卯",hour_branch="寅",technical_day_offset=offset,
        boundary_operator="same_day_control" if offset==0 else "received_plus_one_candidate",
        year_pillar="丁未",solar_month_index=6,month_basis="solar_jie_month",
        month_stem_operator="five_tiger",hour_stem_operator="five_rat",
        attested_pillars=["丁未","丁未","丙辰","庚寅"],
        calibration_role="SOURCE_CONFLICT_CONTROL__EXCLUDED_FROM_BOUNDARY_FIT",
    )

def summary()->dict[str,Any]:
    han=han_zhen_1019(0)
    han_bad=han_zhen_1019(1)
    jp=japan_1113()
    oy0=ouyang_1007(0)
    oy1=ouyang_1007(1)
    han_alt_label=han_zhen_1019(0,"故意替换的raw label仅用于负控")
    identity_invariance=(
        han["temporal"]==han_alt_label["temporal"]
        and han["computed"]==han_alt_label["computed"]
        and han["c12_fields"]==han_alt_label["c12_fields"]
    )
    required_offsets={"Han_Zhen_1019":0,"Japan_1113":1}
    return {
        "experiment":"P31","date":"2026-11-18",
        "cases":{
            "Han_Zhen_1019":han,
            "Han_Zhen_forced_plus1_negative_control":han_bad,
            "Japan_1113":jp,
            "Ouyang_same_day_control":oy0,
            "Ouyang_plus1_source_conflict_control":oy1,
        },
        "hard_gates":{
            "identity_metadata_does_not_change_calendar_output":identity_invariance,
            "universal_boundary_offset_possible":len(set(required_offsets.values()))==1,
            "required_calibration_offsets":required_offsets,
            "Japanese_case_generates_Chinese_five_rat_hour_stem":jp["computed"]["hour_pillar"] is not None,
            "Ouyang_plus1_matches_but_is_fit_eligible":oy1["pillar_match"] and "EXCLUDED" not in oy1["calibration_role"],
            "C12_common_codomain":"earthly-branch C12 register",
            "C12_selector_equivalence":"NOT_ESTABLISHED",
        },
        "architecture":{
            "pipeline":"record time -> record day -> versioned boundary -> technical day -> optional month/day/hour operators -> optional C12 selector",
            "shared":"typed registers and C12 codomain",
            "not_shared":"selector semantics, hour-stem rules, boundary rules, ephemeris method",
        },
        "evidence":{
            "Han_Zhen":"E1 arithmetic + E2/E2+ source separation; identity high-confidence reconstruction; textual emendation unverified",
            "Japan_1113":"E2 historical horoscope + P27 E1 astronomical discrimination; author-explicit day-boundary statement absent",
            "Ouyang":"E1 arithmetic + E2 sources, but source dependency unresolved; excluded from fit",
            "P31":"engineering/model-separation result; no new E3/E5 transmission claim",
        },
    }

class P31Tests(unittest.TestCase):
    def test_01_han_full_pillars(self):
        h=han_zhen_1019()
        self.assertEqual(h["computed"]["four_pillars"],["己未","壬申","甲子","丙寅"])
        self.assertTrue(h["pillar_match"])
    def test_02_han_plus1_is_negative_control(self):
        h=han_zhen_1019(1)
        self.assertEqual(h["computed"]["day_pillar"],"乙丑")
        self.assertEqual(h["computed"]["hour_pillar"],"戊寅")
        self.assertFalse(h["pillar_match"])
    def test_03_identity_is_not_calendar_input(self):
        a=han_zhen_1019(0,"韩琦丞相"); b=han_zhen_1019(0,"任意错误标签")
        self.assertEqual(a["temporal"],b["temporal"])
        self.assertEqual(a["computed"],b["computed"])
        self.assertEqual(a["c12_fields"],b["c12_fields"])
    def test_04_japan_boundary_without_five_rat_import(self):
        j=japan_1113()
        self.assertEqual(j["temporal"]["technical_sexagenary_day"],"己酉")
        self.assertIsNone(j["computed"]["hour_pillar"])
        self.assertIsNone(j["computed"]["four_pillars"])
    def test_05_japan_C12_reencoding(self):
        j=japan_1113()["c12_fields"]
        self.assertEqual(j["ascendant_sign_to_branch"]["branch"],"卯")
        self.assertEqual(j["moon_sign_to_branch"]["branch"],"寅")
    def test_06_bazi_minggong_is_different_selector(self):
        h=han_zhen_1019()["c12_fields"]["bazi_minggong_month_hour"]
        self.assertEqual(h["branch"],"未")
        self.assertEqual(h["input_domain"],"month_index + double-hour branch")
    def test_07_no_global_boundary_offset(self):
        self.assertFalse(summary()["hard_gates"]["universal_boundary_offset_possible"])
    def test_08_ouyang_is_control_not_fit(self):
        a,b=ouyang_1007(0),ouyang_1007(1)
        self.assertFalse(a["pillar_match"]); self.assertTrue(b["pillar_match"])
        self.assertIn("EXCLUDED_FROM_BOUNDARY_FIT",b["calibration_role"])
    def test_09_no_silent_month_basis(self):
        with self.assertRaises(ValueError):
            build_pipeline("bad",IdentityMetadata("x",None,"x","x"),
                record_day="甲子",hour_branch="寅",technical_day_offset=0,
                boundary_operator="bad",year_pillar="己未",solar_month_index=7,
                month_basis=None,month_stem_operator="five_tiger",hour_stem_operator="five_rat")
    def test_10_unknown_selector_rejected(self):
        with self.assertRaises(ValueError):
            build_pipeline("bad2",IdentityMetadata("x",None,"x","x"),
                record_day="甲子",hour_branch="寅",technical_day_offset=0,
                boundary_operator="bad",c12_selectors=("same_name_means_same_algorithm",))

if __name__=="__main__":
    print(json.dumps(summary(),ensure_ascii=False,indent=2,sort_keys=True))
    unittest.main(argv=["p31"],exit=False,verbosity=2)
