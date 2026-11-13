#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J82 codicology and target-coverage gates. Python stdlib, no external deps.
E2: 1992 BL S.3724v contents p150; Guan 2019 group catalogue;
Zhang 2025 P.3175/S.3724Va parallel 庚午辛未; Chen 2009 S.5553/P.2482v.
NO ancient glyph E3 was inspected; these are catalogue/readability gates.
"""
import json
GROUPS={
  "I":["P.3175","S.3287e","P.2255Vc","P.4711","P.2572b",
       "P.3277Ve","P.3416a","S.1815Va","S.5739Vc"],
  "II":["S.3724Va","S.3724Vc","S.11415V"],
  "III":["S.6258c"],
}
BRANCHES=("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")
STEMS="甲乙丙丁戊己庚辛壬癸"
def pair_at(number):  # 1..30, two successive stems/branches
    assert 1 <= number <= 30
    i=(number-1)*2
    return (STEMS[i%10]+BRANCHES[i%12],
            STEMS[(i+1)%10]+BRANCHES[(i+1)%12])
def mark(segment):
    prefix,rest=segment.split(".")
    digits=""
    for char in rest:
        if char.isdigit(): digits+=char
        else:break
    return prefix+"."+digits
def audit():
    assert pair_at(4)==("庚午","辛未"),pair_at(4)
    assert pair_at(11)==("甲申","乙酉"),pair_at(11)
    assert 11-4==7
    sections=sum(len(x) for x in GROUPS.values())
    marks={mark(x) for grp in GROUPS.values() for x in grp}
    assert sections==13 and len(marks)==12
    assert mark("S.3724Va")==mark("S.3724Vc")
    assert {"S.3724","S.11415"}<=marks
    # One independently attested conjoin between two different shelfmarks.
    known_reconstructed_upper_bound=len(marks)-1
    assert known_reconstructed_upper_bound==11
    texts_on_S3724v=[
      {"item":"六十甲子纳音","basis":"1992 published table-of-contents p150"},
      {"item":"六十甲子纳音性行法","basis":"1992 published table-of-contents p150"},
    ]
    assert len(texts_on_S3724v)==2
    target={"P.3175":{"row4":"土","row11":"水","row11_basis":"E2 transcript"},
            "S.3724Va":{"row4":"土","row11":None,"row11_basis":"UNVERIFIED_COVERAGE"},
            "S.6258c":{"row4":None,"row11":None,"row11_basis":"UNVERIFIED_COVERAGE"},
            "S.612":{"row4":None,"row11":"木","row11_basis":"E2 transcript"}}
    assert target["S.3724Va"]["row11"] is None
    assert target["S.6258c"]["row11"] is None
    evidence=[(k,v["row11"]) for k,v in target.items() if v["row11"] is not None]
    assert sorted(evidence)==[("P.3175","水"),("S.612","木")]
    next_sources={"S.5553":{"topic":"三元九宫行年","Chen_2009_appendix_pages":"178-182",
                            "original_formula":"NOT_EXTRACTED"},
                  "P.2482v":{"topic":"推男女生宫法","Chen_2009_appendix_pages":"182-184",
                             "original_formula":"NOT_EXTRACTED"}}
    assert all(s["original_formula"]=="NOT_EXTRACTED" for s in next_sources.values())
    return {"status":"PASS local catalogue normalization and missing-data gates",
      "section_labels":sections,"pressmarks":len(marks),
      "upper_bound_physical_units_after_known_S3724_S11415_join":known_reconstructed_upper_bound,
      "1992_S3724v_distinct_text_contents":texts_on_S3724v,
      "parallel_gengwu_xinwei_pair_index":4,
      "target_jiashen_yiyou_pair_index":11,
      "target_rows_verified_by_E2_transcription":evidence,
      "target_rows_not_yet_read":["S.3724Va","S.6258c"],
      "target_absent_proven":False,
      "877_S_P6_gender_palace_field":"UNKNOWN",
      "J83_direct_nine_palace_algorithm_candidates":next_sources,
      "E3_original_glyphs_autopsied":0,
      "E4_E5_historical_attribution":"OPEN"}
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
