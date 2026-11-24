#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P298: Historical E2 worked-example (Wubeizhi j.169 and Jiangwu Quanshu j.21).

This is an INTERNAL arithmetic reconstruction, NOT an independent historical
birth, astronomical mean-new-moon validation, or attested natal Guanchen star.
Do not equate Wubeizhi 箕-led Taiyi 七元禽 with Xingxue Dacheng 角-led 管辰.
"""
from fractions import Fraction as F
import json

STEMS=list("甲乙丙丁戊己庚辛壬癸")
BRANCHES=list("子丑寅卯辰巳午未申酉戌亥")
H=list("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫")
assert len(H)==28 and len(set(H))==28
N_STAR=171309

def sexagenary_from_one_based(index):
    """Traditional '命起甲子一算' ordinal, not modern 0-based index."""
    assert 1 <= index <= 60
    j=index-1
    return STEMS[j % 10]+BRANCHES[j % 12]

def convert_28_from_one_based(day_count, origin="箕"):
    """Conditional reading: remainder 1=origin; remainder 0=28th station."""
    assert day_count>=0 and origin in H
    r=day_count % 28
    ordinal=r if r else 28
    return {"day_count":day_count,"mod28":r,"one_based_ordinal":ordinal,
            "from_origin":origin,"station":H[(H.index(origin)+ordinal-1)%28]}

def reconstruct():
    epoch_year=424 # source '魏太武始光元年' (calendar start still not audited S1)
    target_year=1570 # source 隆慶庚午
    inclusive_years=1147
    assert target_year-epoch_year==1146 and inclusive_years-1==1146
    base_months=1146*12
    month_real=base_months+3
    assert (base_months,month_real)==(13752,13755)
    leap_divisor=F("32.57")
    leap_intercalations=month_real//leap_divisor
    assert leap_intercalations==422
    total_months=month_real+leap_intercalations
    elapsed_months=total_months-1
    assert (total_months,elapsed_months)==(14177,14176)
    synodic_mean=F("29.5306")
    full_day_count=elapsed_months*synodic_mean
    integer_days=full_day_count.numerator//full_day_count.denominator
    assert full_day_count==F("418625.7856") and integer_days==418625
    remainder_360=integer_days%360
    remainder_60=remainder_360%60
    assert (remainder_360,remainder_60)==(305,5)
    cited_pre_month_end=sexagenary_from_one_based(remainder_60)
    cited_first_month_sixth=sexagenary_from_one_based(remainder_60+6)
    assert (cited_pre_month_end,cited_first_month_sixth)==("戊辰","甲戌")
    actual_example_day_number=integer_days+6
    taiyi_28_conditional=convert_28_from_one_based(actual_example_day_number,"箕")
    assert taiyi_28_conditional["mod28"]==3 and taiyi_28_conditional["station"]=="牛"

    # E2 textual 51/53 discrepant: source Wubeizhi example line reads 51;
    # its rule line and Jiangwu Quanshu's example read 53.
    variant_51=elapsed_months*F("29.5106")
    assert variant_51==F("418342.2656")
    assert full_day_count-variant_51==F("283.5200")
    assert variant_51.numerator//variant_51.denominator != integer_days
    assert (int(variant_51)%60 + 6) != 11

    # A synthetic intercalation ablation with M frozen: *not* a real date.
    no_leap=(month_real-1)*synodic_mean
    plus_one_leap=(elapsed_months+1)*synodic_mean
    assert no_leap==F("406163.8724")
    assert plus_one_leap==F("418655.3162")
    plus_one_dated=int(plus_one_leap)+6
    assert (plus_one_dated - actual_example_day_number)%28==2
    assert convert_28_from_one_based(plus_one_dated,"箕")["station"]=="虛"

    # Mathematical proximity to 19-year / 7-intercalation structure:
    # 19*12 regular months / 7 intercalations = 228/7, not 32.57 exactly.
    metonic_months_per_intercalation=F(228,7)
    assert metonic_months_per_intercalation-leap_divisor==F(1,700)
    assert month_real//metonic_months_per_intercalation==422
    first_disagreement_regular_month=3257
    assert first_disagreement_regular_month//leap_divisor==100
    assert first_disagreement_regular_month//metonic_months_per_intercalation==99
    assert 3256//leap_divisor==3256//metonic_months_per_intercalation==99
    assert 3258//leap_divisor==3258//metonic_months_per_intercalation==100

    # P297 no-historical-epoch gate: 171309 ≡ 5 (mod 28).
    # Wubeizhi's elapsed-days epoch cannot automatically be identified with
    # Xingxue's 171309, which has a separate, undefined day-count origin.
    assert N_STAR%28==5
    return {
      "status":"P298_FRACTION_E1_PASS",
      "source_grade":"E2 electronic transcriptions, S1 fine-read 0",
      "epoch_statement":"魏太武始光元年天正合朔甲子十一月 (text assertion only)",
      "target_statement":"隆慶庚午年正月初六 (1570 worked example)",
      "inclusive_accumulated_years":inclusive_years,
      "elapsed_years":1146,
      "base_months":base_months,
      "month_real":month_real,
      "leap_divisor":str(leap_divisor),
      "leap_count":leap_intercalations,
      "total_months":total_months,
      "elapsed_months":elapsed_months,
      "mean_synodic_month_days":str(synodic_mean),
      "elapsed_days_exact":str(full_day_count),
      "elapsed_days_integer":integer_days,
      "remainder_360":remainder_360,"remainder_60":remainder_60,
      "book_day_at_previous_month_end":cited_pre_month_end,
      "book_day_on_first_month_sixth":cited_first_month_sixth,
      "candidate_28_station_NOT_book_attested":taiyi_28_conditional,
      "variant_evidence":{
        "Wubeizhi_rule":"29.5306",
        "Wubeizhi_example_text":"29.5106",
        "Jiangwu_Quanshu_example":"29.5306",
        "51_model_elapsed_days":str(variant_51),
        "51_model_discrepancy_days":str(full_day_count-variant_51),
        "conclusion":"51 incompatible with worked example under same decimal scheme; S1 manuscript unresolved"},
      "synthetic_sensitivity":{
        "no_leap_months_elapsed_days":str(no_leap),
        "extra_one_leap_elapsed_days":str(plus_one_leap),
        "extra_one_leap_28_station_phase_change":2},
      "19_year_7_leap_negative_control":{
        "regular_months_per_intercalation_exact":str(metonic_months_per_intercalation),
        "difference_vs_32_57":str(metonic_months_per_intercalation-leap_divisor),
        "worked_example_both_leap_counts":422,
        "first_disagreement_M":first_disagreement_regular_month,
        "32_57_leaps_at_3257":100,
        "19_year_7_intercalation_leaps_at_3257":99,
        "historical_origin":"UNPROVEN_COMPUTATIONAL_SIMILARITY"},
      "Guanchen_171309":"OTHER_UNLINKED_EPOCH_IN_XINGXUE_JUAN2",
      "nonhistorical_output_guard":"Taiyi 牛 is an E1 projection not printed in historical example",
      "S1_original_double_read":0,
      "E3_independent_birth":0,"E4_full_natal_chart":0,"E5_specific_transmission":"OPEN",
      "remote_CI":"NOT_RUN"
    }
if __name__=="__main__":
    print(json.dumps(reconstruct(),ensure_ascii=False,indent=2))
