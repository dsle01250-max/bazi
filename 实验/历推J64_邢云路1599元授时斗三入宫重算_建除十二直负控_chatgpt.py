#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J64: Xing Yunlu Gujin Lvli Kao 65 Ming (1599 work) re-computes Yuan 1281 星纪 cusp.
E1 exact fractions from later SKQS text; early 1599 woodblock volume 25 IS LOCATED
but the target original folio's characters have NOT been read. No remote CI.
"""
import json
from fractions import Fraction as Q
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
JIANCHU="建 除 满 平 定 执 破 危 成 收 开 闭".split()
def jianchu(month_branch,day_branch):
    return JIANCHU[(BRANCHES.index(day_branch)-BRANCHES.index(month_branch))%12]
def main():
    red=Q("4.0928125")
    add_host=Q("0.4")
    red_rate=Q("4.3445")
    red_dif=red+add_host-red_rate
    assert red_dif==Q("0.1483125")
    step1=red_dif/Q("1.0849")
    step2=add_host/Q("1.0865")
    algorithmic_yuan=Q(4)+step1-step2
    assert round(float(algorithmic_yuan),4)==3.7686
    assert abs(algorithmic_yuan-Q("3.7685"))<Q("0.0001")
    assert Q("1")<algorithmic_yuan-Q("2.7685")<Q("1.0001")
    ming=Q("3.7985")
    assert ming-Q("3.7686")==Q("0.0299")
    other_mansion_deltas={"Yuan_Ming_Nu":Q("2.0891")-Q("2.0638"),
                         "Yuan_Ming_Wei":Q("2.9791")-Q("3.0115")}
    assert other_mansion_deltas=={"Yuan_Ming_Nu":Q("0.0253"),
                                  "Yuan_Ming_Wei":Q("-0.0324")}
    assert jianchu("寅","寅")=="建" and jianchu("寅","卯")=="除"
    assert [jianchu("寅",b) for b in BRANCHES]==["收","开","闭","建","除","满","平","定","执","破","危","成"]
    for m in BRANCHES:
        assert len(set(jianchu(m,d) for d in BRANCHES))==12
        assert jianchu(m,m)=="建"
        assert jianchu(m,BRANCHES[(BRANCHES.index(m)+1)%12])=="除"
    modern_precession_deg=318*50.29/3600
    old_deg=modern_precession_deg*365.2578/360
    assert 4.40<modern_precession_deg<4.50
    assert 4.45<old_deg<4.55
    print(json.dumps({
      "evidence":"E1_CALCULATION_FROM_MING_AUTHOR_TEXT_TRANSMITTED_LATER_E2",
      "1599_Ming_Yuan_1281_cusp_calc":{
        "input_red_original":str(red),"input_added_host":str(add_host),
        "red_base_rate":str(red_rate),"delta_red":str(red_dif),
        "converted_to_yellow_old_degree":float(algorithmic_yuan),
        "four_digit_rounded":round(float(algorithmic_yuan),4),
        "YuanShi_Dou3_variant":3.7685,
        "YuanShi_Dou2_variant":2.7685,
        "algorithm_minus_Dou3":float(algorithmic_yuan-Q("3.7685")),
        "algorithm_minus_Dou2":float(algorithmic_yuan-Q("2.7685"))},
      "1599_Ming_Dou_recomputed_cusp_old_degree":float(ming),
      "1599_Ming_minus_Yuan_1281_Dou_cusp":float(ming-Q("3.7686")),
      "other_historical_mansion_relative_deltas":{k:float(v) for k,v in other_mansion_deltas.items()},
      "civil_month_day_branch_jianchu_control":{
        "Yin_month_Yin_day":jianchu("寅","寅"),
        "Yin_month_Mao_day":jianchu("寅","卯"),
        "twelve_day_labels_from_Zi_to_Hai_in_Yin_month":
        [jianchu("寅",b) for b in BRANCHES]},
      "modern_precession_scale_only":{
        "year_span":318,
        "arcsec_per_year_assumed_approx":50.29,
        "sky_deg":modern_precession_deg,
        "old_degree_365point2578_circle":old_deg},
      "limits":[
        "1599 original printed volume43 & volume65 identified online, exact folios NOT visually collated.",
        "Algorithm validates 3.7686 near 3.7685; does NOT decide if 1370 YuanShi printed the 二 or 三 variant.",
        "One mansion's inner-cusp numeric drift is NOT physical precession of winter-solstice Sun.",
        "Jianchu modulo12 is a literal Ming rule and says nothing about ancient origin of twelve branches.",
        "Continuous true astronomy and seasonal month indexing remain different input layers.",
        "Original Hongwu YuanShi vol54 survives in NLC 01484 but exact letter not independently viewed.",
        "No historical 1044 Song full twelve cusps recovered.",
        "No remote GitHub Actions CI."]}
    ,ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
