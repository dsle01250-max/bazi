#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P9: two non-interchangeable historical nine-palace versions.

Reference witnesses:
  S.2404 (924) edited transcription (directly inspected HTML).
  S.612 (978) edited transcription (directly inspected HTML): natal age 1,
     age 49 (930 birth) and age 55 (924 birth).
  S.1473+S.11427B (982) and P.3403 (986) quotations in Wang Xiaohu 2016,
     not directly checked against their original folios.

Old 978 retrospective 60-row series: male goes +1/age, female -1/age.
Testing across *contemporary new-birth yearly* records requires reversing
that age step: each later birth year male -1/year, female +1/year.
A once-per-sexagenary-cycle PHASE RESET is a POST-HOC candidate introduced
AFTER 924 disagreement; 4/4 is NOT E3. Do not conflate it with the later
standard 180-year san-yuan continuous year-star sequence.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True)
class Witness:
    y:int
    id:str
    observed_m:int
    observed_f:int
    original_reading_level:str

SOURCES=(
    Witness(924,'S.2404_当年',5,7,'S2404 modern edited original-text transcription'),
    Witness(978,'S.612_当年',2,1,'S612 modern edited original-text transcription'),
    Witness(982,'S.1473+S.11427B_当年',7,5,'Wang Xiaohu 2016 quotes physical document'),
    Witness(986,'P.3403_当年',3,9,'Wang Xiaohu 2016 quotes physical document'),
)

def nine(v:int)->int: return ((v-1)%9)+1

def annual_continuous(y:int)->tuple[int,int]:
    dy=y-978
    return nine(2-dy),nine(1+dy)

def sexagenary_index(y:int)->int:
    return (y-1984)%60

def reset_per_jiazi(y:int)->tuple[int,int]:
    """A specific post hoc historical hypothesis, NOT P8's operator."""
    dk=sexagenary_index(y)-sexagenary_index(978)
    return nine(2-dk),nine(1+dk)

def s612_978_retrospective(birth_y:int)->tuple[int,int]:
    age=978-birth_y+1
    if not 1<=age<=60:
        raise ValueError('S612 surviving age rows only 1..60 (919..978)')
    return nine(age+1),nine(2-age)

def analyzed():
    rows=[]
    for w in SOURCES:
        linear=annual_continuous(w.y)
        reset=reset_per_jiazi(w.y)
        rows.append({**asdict(w),'jiazi_index_0based':sexagenary_index(w.y),
            'continuous_nine_year':list(linear),
            'continuous_match':linear==(w.observed_m,w.observed_f),
            'posthoc_jiazi_reset':list(reset),
            'posthoc_reset_match':reset==(w.observed_m,w.observed_f)})
    return rows

def test():
    obs={w.y:(w.observed_m,w.observed_f) for w in SOURCES}
    assert len(SOURCES)==4
    assert [sexagenary_index(y) for y in (924,978,982,986)]==[20,14,18,22]
    assert obs=={924:(5,7),978:(2,1),982:(7,5),986:(3,9)}
    rows=analyzed()
    assert sum(x['continuous_match'] for x in rows)==3
    assert sum(x['posthoc_reset_match'] for x in rows)==4
    assert [(x['y'],x['continuous_match']) for x in rows]==[
        (924,False),(978,True),(982,True),(986,True)]
    # The crucial SAME-BIRTH-YEAR contradictory primary witnesses.
    assert s612_978_retrospective(924)==(2,1)
    assert obs[924]==(5,7)
    assert s612_978_retrospective(930)==(5,7)
    assert s612_978_retrospective(959)==(3,9)
    # In 978 S612, age55 甲申 (born 924) is 2/1 whereas 924 S2404 5/7.
    # A mismatch that survives cycle anchoring; DO NOT reconcile by tuning.
    assert s612_978_retrospective(924)!=obs[924]
    assert annual_continuous(924)==annual_continuous(978) # 54 divisible by9
    assert reset_per_jiazi(924)==obs[924]
    # Narrow source distinction: 924 also has YEAR-palette 5, but that
    # does NOT license replacing all 978 gendered natal palace labels.
    assert (924-904)%60==20 and (978-964)%60==14
    # Predictions frozen for a genuinely NEW ancient contemporary witness.
    holdouts={
        '959 P.2623 if contemporaneous born-male/female labels are found':{
            'continuous':list(annual_continuous(959)),
            'jiazi_reset':list(reset_per_jiazi(959)),
            'status':'NOT ATTESTED: no natal gender palace field has been read'},
        '933 S.276 if contemporaneous born-male/female labels are found':{
            'continuous':list(annual_continuous(933)),
            'jiazi_reset':list(reset_per_jiazi(933)),
            'status':'NOT ATTESTED: no natal gender palace field has been read'},
        '877 S.P.6 if contemporaneous born-male/female labels are found':{
            'continuous':list(annual_continuous(877)),
            'jiazi_reset':list(reset_per_jiazi(877)),
            'status':'NOT ATTESTED: known 60-Jiazi table heading does not prove gendered natal value'},
    }
    assert all(v['continuous']!=v['jiazi_reset'] for v in holdouts.values())
    return {'P9_version':'1.0','base_P8_head':'9cba1efcaea4c7f43fec80f9db025569cb8b4c80',
        'anchor':'S612_978 newborn male2 female1',
        'source_witnesses':rows,
        'continuous_score':'3/4 (924 false), 2/3 other contemporary external documents',
        'reset_score':'4/4 post hoc fits; model adopted after inspecting 924 failure; NOT E3',
        'core_cross_witness_counterexample':{
            'birth_year':924,
            'S2404_924_contemporaneous':list(obs[924]),
            'S612_978_retrospective_age55':list(s612_978_retrospective(924)),
            'same_cohort_different_source':True,
            'status':'UNRESOLVED source-version contradiction'},
        'holdout_predictions_frozen_for_next_round':holdouts,
        'limitations':[
            'Not all three outside rows have original folio glyphs checked; 982/986 via Wang 2016',
            'Reset candidate post hoc is not a passed independent E3 test',
            '60-year reset is not necessarily the later 180-year three-yuan system',
            'The 978 S612 age55 contradiction remains even if contemporary rows fit',
            'One ancient document and scholars reproducing it count as one witness',
            'Do not mix nine palace numeral with 12 zodiac house numbering',
            '1268 Japanese original natal glyph still unavailable',
            'S612 small-luck starting constants only secondary paper quotation']}

if __name__=='__main__':
    print(json.dumps(test(),ensure_ascii=False,indent=2))