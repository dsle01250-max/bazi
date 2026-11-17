#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P11: phase-alias and palace-5 projection audit; NOT ancient model proof.

In 924 S.2404 the original male/female natal palace record is 5/7;
in 978 S.612 the age-55 retroactive table for birth-year 924 is 2/1.
The later Qing texts explicitly document two DIFFERENT three-yuan
naming/seed conventions. 1717 correction is not evidence of which
convention the tenth-century scribes used.

Historical 877 S.P.6 printed 94-year register (784..877) has not
been verified to record male/female palace values. It is NOT an E3
prediction hit. Same for 959 P.2623 and 933 S.276.

The ‘5 palace borrowing’ (male 5 ->2, female 5 ->8) is documented
in later marriage/house-matching texts; NEVER replace archival raw
5 with a borrowed 2 or 8 at the transcription stage.
"""
from __future__ import annotations
import argparse
import json
import unittest

# ‘选择要略/中’ and ‘御定星历考原/卷2’ transmit these headings:
POPULAR_YUAN = {"上元":(7,5), "中元":(1,2), "下元":(4,8)}
# ‘钦定协纪辨方书/卷35’ lists the following alternative as corrected:
QING_CORRECTED_YUAN = {"上元":(1,5), "中元":(4,2), "下元":(7,8)}
YUAN = ("上元", "中元", "下元")
PRE_REGISTERED = {959:((3,9),(6,6)),933:((2,1),(5,7)),877:((4,8),(1,2))}
ANCIENT_WITNESSES = (
    (924,"S.2404_当年",(5,7),"edited_transcription"),
    (978,"S.612_当年",(2,1),"edited_transcription"),
    (982,"S.1473+S.11427B_当年",(7,5),"Wang_2016_secondary"),
    (986,"P.3403_当年",(3,9),"Wang_2016_secondary"),
)

def cycle9(number:int)->int:
    return (number-1)%9 + 1

def jiazi_index(year:int)->int:
    return (year-1984)%60

def jiazi_cycle_start(year:int)->int:
    return year-jiazi_index(year)

def historical_yuan(year:int,anchor_low_jiazi:int=1444)->str:
    """A LATER epoch convention, not established for manuscript scribes."""
    start=jiazi_cycle_start(year)
    assert (anchor_low_jiazi-start)%60==0
    n_back=(anchor_low_jiazi-start)//60
    return YUAN[(2-n_back)%3]

def yuan_value(year:int,table:dict,which_yuan:str|None=None)->tuple[int,int]:
    y=which_yuan if which_yuan is not None else historical_yuan(year)
    male,female=table[y]
    k=jiazi_index(year)
    return cycle9(male-k),cycle9(female+k)

def continuous(year:int)->tuple[int,int]:
    dy=year-978
    return cycle9(2-dy),cycle9(1+dy)

def reset60(year:int)->tuple[int,int]:
    k=jiazi_index(year)
    return cycle9(7-k),cycle9(5+k)

def palace_for_matching(raw:int,sex:str)->int:
    """Late marriage/house compatibility: 五宫寄二 for male, 寄八 female."""
    if sex not in ("男","女") or not 1<=raw<=9:
        raise ValueError("need sex and raw palace 1..9")
    if raw!=5:return raw
    return 2 if sex=="男" else 8

def phase_for_value(year:int,observed:tuple[int,int],table:dict)->list[str]:
    return [name for name in YUAN if yuan_value(year,table,name)==observed]


def report()->dict:
    witness_rows=[]
    for y,doc,observed,level in ANCIENT_WITNESSES:
        witness_rows.append({
            "year":y,"source":doc,"source_level":level,
            "observed_raw":list(observed),
            "legacy_popular_phase_by_late_1444_epoch":historical_yuan(y),
            "late_popular_canonical":list(yuan_value(y,POPULAR_YUAN)),
            "late_qing_corrected_canonical":list(yuan_value(y,QING_CORRECTED_YUAN)),
            "P8_continuous":list(continuous(y)),
            "P9_reset60_posthoc":list(reset60(y)),
            "fitting_popular_phase_when_free":phase_for_value(y,observed,POPULAR_YUAN),
            "fitting_corrected_phase_when_free":phase_for_value(y,observed,QING_CORRECTED_YUAN),
            "phase_is_fitted_after_looking_at_text":True,
        })
    all_holdouts=[{
      "year":y,"witness":{959:"P.2623",933:"S.276",877:"S.P.6"}[y],
      "prior_P9_locked_continuous":list(pair[0]),
      "prior_P9_locked_reset60":list(pair[1]),
      "observed_natal_male_female":None,"score":"INELIGIBLE_UNREAD",
    } for y,pair in PRE_REGISTERED.items()]
    return {
      "round":"P11",
      "variant_witnesses":[
        {"source":"御定星历考原 卷2 / 选择要略 中", "table":POPULAR_YUAN,
         "kind":"late received popular three-yuan headings"},
        {"source":"钦定协纪辨方书 卷35", "table":QING_CORRECTED_YUAN,
         "dated_claim":"康熙五十六年 1717 奉旨改正", "kind":"late Qing corrected phase names"}],
      "historical_claim":"A 60/120-year phase-label displacement is textually attested in LATE sources, but not a proved 924/978 causal attribution",
      "age_924_cohort_raw_conflict":{
        "S.2404_924_newborn_raw":[5,7],
        "S.612_978_age55_924_birth_raw":[2,1],
        "raw_equal":False,
        "late_marriage_projection_conditional":{
           "S2404_male":palace_for_matching(5,"男"),
           "S612_male":palace_for_matching(2,"男"),
           "S2404_female":palace_for_matching(7,"女"),
           "S612_female":palace_for_matching(1,"女")},
        "warning":"optional later compatibility projection collapses male mismatch only; female conflict remains; never silently overwrite raw ancient palace"},
      "source_rows":witness_rows,
      "877_early_94_year_register":{
        "source":"S.P.6 唐乾符四年印历", "dated_years_in_register":[784,877],
        "contains_60_year_transition":844,
        "784_is_upper_yuan_under_late_1444_anchor":historical_yuan(784)=="上元",
        "877_natal_sex_palace_original_glyph":None,
        "status":"NOT SCOREABLE without exact male/female palace original glyph"},
      "prior_predicted_holdouts":all_holdouts,
      "japanese_1268":{
        "additional_scholarly_image_paper":"1964 Japanese astronomy research Kyoto University repository jor026_001_058.pdf (bibliographic identification only)",
        "original_natal_house_glyph":None,
        "exact_figure_visual_verification":"NOT ACHIEVED: PDF screenshot redirected to HTML"},
      "evidence":"E1 arithmetic+tests; E2 Qing historical variant; no new independently scoreable 9-palace E3, no E5"}


class P11Tests(unittest.TestCase):
    def test_01_source_tables_not_identical(self):
        self.assertNotEqual(POPULAR_YUAN,QING_CORRECTED_YUAN)
    def test_02_qing_1717_date(self):
        self.assertEqual(1662+56-1,1717) # Kangxi era first year 1662, 56th year=1717
    def test_03_qing_alias_not_same_literal_start(self):
        self.assertEqual(POPULAR_YUAN['上元'],(7,5))
        self.assertEqual(QING_CORRECTED_YUAN['上元'],(1,5))
    def test_04_ancient_dates_160_cycle(self):
        self.assertEqual([jiazi_index(x) for x in [924,978,982,986]],[20,14,18,22])
    def test_05_ancient_phase_924_978(self):
        self.assertEqual((historical_yuan(924),historical_yuan(978)),('下元','上元'))
    def test_06_late_popular_same_continuous_in_long_period(self):
        for y in range(700,1600):
            self.assertEqual(yuan_value(y,POPULAR_YUAN),continuous(y))
    def test_07_popular_free_phase_fits_924_but_epoch_phase_does_not(self):
        self.assertEqual(yuan_value(924,POPULAR_YUAN,'上元'),(5,7))
        self.assertEqual(yuan_value(924,POPULAR_YUAN,'下元'),(2,1))
        self.assertEqual(phase_for_value(924,(5,7),POPULAR_YUAN),['上元'])
    def test_08_corrected_any_phase_no_raw_924_full_pair(self):
        self.assertEqual(phase_for_value(924,(5,7),QING_CORRECTED_YUAN),[])
    def test_09_978_popular_has_canonical_match(self):
        self.assertEqual(yuan_value(978,POPULAR_YUAN),(2,1))
        self.assertEqual(phase_for_value(978,(2,1),POPULAR_YUAN),['上元'])
    def test_10_924_cross_witness_mismatch_immutable(self):
        self.assertEqual(continuous(924),(2,1))
        self.assertEqual(reset60(924),(5,7))
        self.assertNotEqual((2,1),(5,7))
    def test_11_five_palace_projected_only_in_compatibility(self):
        self.assertEqual(palace_for_matching(5,'男'),2)
        self.assertEqual(palace_for_matching(5,'女'),8)
        self.assertEqual(palace_for_matching(7,'女'),7)
        self.assertEqual((palace_for_matching(5,'男'),7),(2,7))
        self.assertNotEqual((2,7),(2,1))
    def test_12_no_false_new_877_witness(self):
        self.assertIsNone(report()['877_early_94_year_register']['877_natal_sex_palace_original_glyph'])
    def test_13_877_784_to_877_crosses_844(self):
        self.assertLess(784,844);self.assertLess(844,877)
        self.assertEqual(historical_yuan(784),'上元')
        self.assertEqual(historical_yuan(844),'中元')
    def test_14_pre_registered_values_stay_locked(self):
        self.assertEqual(PRE_REGISTERED,{959:((3,9),(6,6)),933:((2,1),(5,7)),877:((4,8),(1,2))})
    def test_15_no_missing_1268_extrapolation(self):
        self.assertIsNone(report()['japanese_1268']['original_natal_house_glyph'])
    def test_16_924_no_reclassification_as_clean_win(self):
        r=report()['age_924_cohort_raw_conflict']
        self.assertFalse(r['raw_equal'])
        self.assertNotEqual(r['late_marriage_projection_conditional']['S2404_female'],r['late_marriage_projection_conditional']['S612_female'])
    def test_17_982_986_later_readings_secondary(self):
        self.assertTrue(all(row['source_level']=='Wang_2016_secondary' for row in report()['source_rows'] if row['year'] in (982,986)))
    def test_18_all_holdouts_unscorable(self):
        self.assertTrue(all(row['score']=='INELIGIBLE_UNREAD' and row['observed_natal_male_female'] is None for row in report()['prior_predicted_holdouts']))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--test',action='store_true');v=ap.parse_args()
    if v.test:unittest.main(argv=['p11'],verbosity=2)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
