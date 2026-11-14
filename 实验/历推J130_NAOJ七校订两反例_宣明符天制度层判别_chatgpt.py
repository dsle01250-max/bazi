#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J130: An *independent* correction-policy axis for selected Futian dates.
Frozen J126 Xuanming and J127 reconstructed Futian are imported READ-ONLY.
NAOJ correction dates/reasons are transcribed from the NAOJ official wiki.
Seven historical Futian fits are ALL listed NAOJ correction cases, but this
selection is retrospective and not independent blind evidence. Two additional
NAOJ early-shift corrections (1089,1095) are NEGATIVE controls for the claim
'Futian explains all historical deviations'. Unmodified frozen calculations
predict the uncorrected civil date in both negative cases.
1089 Xuanming xuan k=3 (not k=2) because its first month is one lunation
later than the naive winter-origin bridge; confirm dates and Ganzhi.
Data: https://eco.mtk.nao.ac.jp/koyomi/wiki/C2C0B1A2C2C0CDDBCEF12FC6FCCBDCA4CECEF1C6FCA5C7A1BCA5B9A1BCA5B9.html
Correct NAOJ URL (above conceptual label may not resolve): use NAOJ_SOURCE.
Evidence E1 reproducible arithmetic, E2 NAOJ contemporary editorial table,
NOT original 10th-c official orders, NOT E3 blind trial or E5 adoption.
"""
import importlib.util
from pathlib import Path
from fractions import Fraction as F
import json

BASE=Path(__file__).resolve().parent
NAOJ_SOURCE="https://eco.mtk.nao.ac.jp/koyomi/wiki/C2C0B1A2C2C0CDDBCEF12FC6FCCBDCA4CECEF1C6FCA5C7A1BCA5BFA5D9A1BCA5B9.html"
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,BASE/path)
    if spec is None or spec.loader is None:raise RuntimeError(path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
X=load("j130_frozen_xuan","历推J126_1942小余双样与四大反事实固定模型_chatgpt.py")
FUT=load("j130_frozen_fut","历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py")
# year, Japan civil lunar month, Futian lunation index, NAOJ
# uncorrected *calculated* date, NAOJ corrected historical date, explanation.
FUTIAN_SELECTED=(
 (1018,10,10,(1018,11,10),(1018,11,11),"四大回避"),
 (1026, 9, 9,(1026,10,13),(1026,10,14),"四大回避"),
 (1030, 1, 0,(1030, 2, 5),(1030, 2, 6),"NAOJ原因未注明"),
 (1034, 8, 8,(1034, 9,15),(1034, 9,16),"四大回避"),
 (1037, 4, 3,(1037, 4,18),(1037, 4,19),"NAOJ原因未注明"),
 (1063,10, 9,(1063,10,24),(1063,10,25),"NAOJ原因未注明"),
 (1082, 5, 4,(1082, 5,30),(1082, 5,31),"NAOJ原因未注明")
)
# year, lunar month, X winter-origin index, FUT Jan-origin index,
# naive NAOJ calculated civil day, NAOJ actual civil first day, NAOJ reason
NEGATIVE=(
 (1089,1,3,0,(1089,2,14),(1089,2,13),"四大回避"),
 (1095,1,2,0,(1095,2, 8),(1095,2, 7),"385日回避")
)
# Years appearing in NAOJ online Xuanming correction rows covering 950–1112.
# These are only the published corrections on the wiki, NOT an exhaustive
# 'no correction' certificate for any other Japanese historical month.
PUBLISHED_CORRECTION_YEARS_950_TO_1112=(958,965,973,975,977,982,983,994,
 997,1001,1002,1014,1018,1026,1030,1034,1037,1050,1063,1069,
 1082,1089,1095)
J128_FROZEN_YEARS=tuple(range(950,1113,18))
assert len(J128_FROZEN_YEARS)==10

def run():
    assert FUT.run()["selected_cases_matched"]==7
    a=[]
    for year,lunar_month,k,before,after,reason in FUTIAN_SELECTED:
        f=FUT.futian(year,k)
        b=X.jul_jdn(*before);d=X.jul_jdn(*after)
        assert d-b==1
        day_index=(d-X.JIAZI_MOD)%60
        assert f["normal_advance_index"]==day_index,(year,lunar_month,f,day_index)
        assert f["fraction"]>=F(3,4)
        a.append(dict(year=year,lunar_month=lunar_month,
            NAOJ_uncorrected_julian=before,NAOJ_historical_julian=after,
            NAOJ_reason=reason,futian_normal_advance_day_index=day_index,
            futian_fraction=float(f["fraction"])))
    assert sum(row["NAOJ_reason"]=="四大回避" for row in a)==3
    b=[]
    for year,lunar_month,kx,kf,uncorrected,actual,reason in NEGATIVE:
        x=X.raw_moon(year,kx)
        advanced=int(x["fraction"]>=F(3,4))
        x_jd=x["jd"]+advanced
        assert X.jul_date(x_jd)==uncorrected,(year,X.jul_date(x_jd))
        x_index=(x_jd-X.JIAZI_MOD)%60
        f=FUT.futian(year,kf)
        assert f["normal_advance_index"]==x_index
        assert X.jul_jdn(*uncorrected)-X.jul_jdn(*actual)==1
        historic_idx=(X.jul_jdn(*actual)-X.JIAZI_MOD)%60
        assert (x_index-historic_idx)%60==1
        b.append(dict(year=year,lunar_month=lunar_month,
            NAOJ_uncorrected_julian=uncorrected,
            historical_julian=actual,NAOJ_reason=reason,
            xuanming_advance_index=kx,futian_month_index=kf,
            xuanming_fraction=float(x["fraction"]),
            futian_fraction=float(f["fraction"]),
            xuanming_index=x_index,futian_index=f["normal_advance_index"],
            historical_index=historic_idx,
            both_models_match_uncorrected=True,
            both_models_later_than_historical_by_days=1))
    assert len(a)==7 and len(b)==2
    assert all(y not in PUBLISHED_CORRECTION_YEARS_950_TO_1112
               for y in J128_FROZEN_YEARS)
    return {
        "name":"J130_NAOJ_SELECTED_SEVEN_PLUS_TWO_NEGATIVE_CONTROLS",
        "source":NAOJ_SOURCE,"source_kind":"NAOJ published correction list / editorial reconstruction; not ancient original",
        "selected_futian_cases_also_on_NAOJ_correction_list":7,
        "selected_futian_cases_total":7,
        "selected_listed_four_big":3,
        "selected_listed_but_explanation_unspecified":4,
        "negative_early_corrections_both_models_late":2,
        "all_20_prior_month_years_absent_from_NAOJ_published_correction_years":True,
        "meaning_of_absence":"absence from published table is NOT proof of no historical correction",
        "selected_cases":a,"negative_controls":b,
        "frozen_J129_20_month_counts":"NOT EXECUTED IN THIS SCRIPT; see J129",
        "E1_numerical_recompute":"running script establishes only local math + source transcription",
        "E3_blind_test":"NOT_DONE",
        "original_987_Guchureki_28th_sheet":"LOCATED_BIBLIOGRAPHICALLY_NOT_IMAGE_VERIFIED",
        "NAOJ_direct_20_month_results":"NOT_FETCHED",
        "official_admin_adoption":"NOT_PROVEN",
        "remote_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
