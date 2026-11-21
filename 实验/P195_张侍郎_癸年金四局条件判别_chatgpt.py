#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P195: historical-chart conditional discriminator.
Pure arithmetic only. No claim of original image transcription or human birth history.
"""
import json

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
# 30 consecutive two-name pairs of the authentic 60-nayin table.
PAIR_ELEMENTS=("金","火","木","土","金","火","水","土","金","木",
               "水","土","火","木","水","金","火","木","土","金",
               "火","水","土","金","木","水","土","火","木","水")
ELEMENT_TO_BUREAU={"水":"水二局","木":"木三局","金":"金四局","土":"土五局","火":"火六局"}
YEAR_FIRST_MONTH={"甲":"丙","己":"丙","乙":"戊","庚":"戊",
                  "丙":"庚","辛":"庚","丁":"壬","壬":"壬","戊":"甲","癸":"甲"}

def nayin_map():
    if len(PAIR_ELEMENTS)!=30: raise ValueError("Need exactly 30 nayin pairs")
    result={}
    for i in range(60):
        key=STEMS[i%10]+BRANCHES[i%12]
        if key in result: raise ValueError("Duplicate Ganzhi")
        result[key]=PAIR_ELEMENTS[i//2]
    if len(result)!=60: raise ValueError("Incomplete sexagenary cycle")
    for k,e in {"庚戌":"金","壬子":"木","丙辰":"土","戊午":"火","庚申":"木"}.items():
        if result[k]!=e: raise ValueError("P184 regression: "+k)
    return result

NAYIN=nayin_map()

def mansion(year_stem, month_index, hour_branch):
    """Summer lunar named month 1..12, hour branch; leap months intentionally unsupported."""
    if year_stem not in YEAR_FIRST_MONTH: raise ValueError("Unknown year stem")
    if type(month_index) is not int or not 1<=month_index<=12:
        raise ValueError("Month must be a named non-leap month 1..12")
    if hour_branch not in BRANCHES: raise ValueError("Unknown hour branch")
    h=BRANCHES.index(hour_branch)
    zi=(month_index+1-h)%12
    zhi=BRANCHES[zi]
    first=YEAR_FIRST_MONTH[year_stem]
    stem=STEMS[(STEMS.index(first)+((zi-2)%12))%10]
    ganzhi=stem+zhi
    return {"year_stem":year_stem, "named_month":month_index,
            "hour_branch":hour_branch, "ming_branch":zhi,
            "ming_ganzhi":ganzhi, "nayin_element":NAYIN[ganzhi],
            "bureau":ELEMENT_TO_BUREAU[NAYIN[ganzhi]]}

def compatible_hours(year_stem, month_index, observed_bureau):
    if observed_bureau not in ELEMENT_TO_BUREAU.values():
        raise ValueError("Invalid bureau")
    return [h for h in BRANCHES if mansion(year_stem,month_index,h)["bureau"]==observed_bureau]

def fixed_year_bureau_branches(year_stem, observed_bureau):
    # Derive the set of unique command-branch outputs across all legal month/hour pairs.
    return [z for z in BRANCHES if any(
        mansion(year_stem,m,h)["ming_branch"]==z and mansion(year_stem,m,h)["bureau"]==observed_bureau
        for m in range(1,13) for h in BRANCHES)]

def guard_against_fake_blindness(image_identified, image_transcribed, prediction_frozen):
    if not image_identified or not image_transcribed:
        return "SOURCE_VISIBLE_TARGET_UNREAD"
    if not prediction_frozen:
        return "RETROSPECTIVE_ONLY"
    return "ELIGIBLE_FOR_SUBSEQUENT_SOURCE_AUDIT"

def checks():
    # Anchor cases from P184/185 and newly registered prediction for the Zhang example.
    assert mansion("庚",11,"子")["ming_ganzhi"]=="戊子"
    assert mansion("庚",11,"子")["bureau"]=="火六局"
    assert mansion("庚",9,"子")["ming_ganzhi"]=="丙戌"
    assert mansion("庚",9,"子")["bureau"]=="土五局"
    assert mansion("癸",11,"子")["ming_ganzhi"]=="甲子"
    assert mansion("癸",11,"子")["bureau"]=="金四局"
    assert mansion("癸",11,"亥")["ming_ganzhi"]=="乙丑"
    assert mansion("癸",11,"亥")["bureau"]=="金四局"
    assert fixed_year_bureau_branches("癸","金四局")==["子","丑"]
    assert compatible_hours("癸",11,"金四局")==["子","亥"]
    assert compatible_hours("癸",12,"金四局")==["子","丑"]
    all_1440=[mansion(y,m,h) for y in STEMS for m in range(1,13) for h in BRANCHES]
    assert len(all_1440)==1440
    assert sum(x["bureau"]=="金四局" for x in all_1440 if x["year_stem"]=="癸")==24
    assert guard_against_fake_blindness(True,False,False)=="SOURCE_VISIBLE_TARGET_UNREAD"
    return {
        "mode":"E1_CONDITIONAL_ONLY",
        "shuge_source_image":"https://www.shuge.org/wp-content/uploads/2020/03/zi_wei_dou_shu_quan_shu17-1000x932.jpg",
        "chart_label_original_visible":["张侍郎","阴男","金四局"],
        "year_stem_source":"shidianguji electronic annotation: 癸生人; NOT independently locked original ink",
        "year_stem_hypothesis":"癸",
        "observed_bureau":"金四局",
        "predicted_ming_branch_set":fixed_year_bureau_branches("癸","金四局"),
        "month_11_compatible_hours":compatible_hours("癸",11,"金四局"),
        "month_12_compatible_hours":compatible_hours("癸",12,"金四局"),
        "image_absolute_ming_branch_observed":None,
        "s1_main_star_and_absolute_branch_observed":False,
        "old_photo_as_blind_test":False,
        "independent_real_birth_record":False,
        "audit":"PASS local conditional mathematics; original image has no verified absolute branch transcript"
    }

if __name__=="__main__":
    print(json.dumps(checks(),ensure_ascii=False,indent=2))
