#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P297 type-aware historical Zhang widths and 171309→28 mansion operators.
The ancient '13' has UNKNOWN measurement/ruler/initial-degree semantics.
All calculations are conditional. Do not interpret as independent historical births.
"""
from fractions import Fraction as Q
import json

TARGET=Q(8)+Q(15,2)  # si-right 8 + wu-left 7.5
SHARED_MARKER_OFFSET=Q(4)-Q(1)  # Wing4 to Zhang1 in reverse host order
REQUIRED_ZHANG=TARGET-SHARED_MARKER_OFFSET
assert TARGET==Q(31,2) and REQUIRED_ZHANG==Q(25,2)

WIDTHS=[
 {"id":"KAIYUAN_OLD13","era":"古注(年代未定)","frame":"UNKNOWN",
  "source":"唐開元占經卷063","width":Q(13),"degree_type":"OLD_ANNOTATION"},
 {"id":"KAIYUAN_OLD13_PLUS_INITIAL_SYNTHETIC","era":"人工反事实","frame":"MIXED_NOT_HISTORIC",
  "source":"占经古十三+六壬初度(不许史实合并)","width":Q(14),"degree_type":"SYNTHETIC_NEG_CONTROL"},
 {"id":"DAYAN_TANG_RED","era":"唐大衍","frame":"EQUATORIAL",
  "source":"新唐書卷028上","width":Q(18),"degree_type":"ATTESTED_E2"},
 {"id":"DAYAN_724_YELLOW","era":"开元十二年","frame":"ECLIPTIC",
  "source":"新唐書卷028上","width":Q(75,4),"degree_type":"ATTESTED_E2"},
 {"id":"SONG_JIYUAN_RED","era":"宋纪元历","frame":"EQUATORIAL",
  "source":"宋史卷079","width":Q(69,4),"degree_type":"ATTESTED_E2"},
 {"id":"SONG_JIYUAN_YELLOW","era":"宋纪元历","frame":"ECLIPTIC",
  "source":"宋史卷079","width":Q(71,4),"degree_type":"ATTESTED_E2"},
 {"id":"YUAN_SHOUSHI_RED","era":"元授时历","frame":"EQUATORIAL",
  "source":"元史卷054","width":Q(69,4),"degree_type":"ATTESTED_E2"},
 {"id":"YUAN_SHOUSHI_YELLOW","era":"元授时历","frame":"ECLIPTIC",
  "source":"元史卷054","width":Q(1779,100),"degree_type":"ATTESTED_E2"},
 {"id":"XINGXUE_VERSE_APPROX","era":"明代文献约歌","frame":"UNKNOWN",
  "source":"星學大成卷01","width":Q(19),"degree_type":"RECONSTRUCTED_APPROX"},
]
R=171309
MANSIONS=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
assert len(MANSIONS)==28 and len(set(MANSIONS))==28
assert MANSIONS.index("亢")==1 and MANSIONS.index("奎")==14
assert R%28==5
def by_day(D):
    """Three competing source readings, not asserted historical operations."""
    assert isinstance(D,int) and D>=0
    a=(D-R)%28                  # epoch subtraction
    b=(D%R)%28                  # nested division/remainder
    c=D%28                      # intentional omit-epoch negative control
    return {"D":D,"A_epoch_subtract":MANSIONS[a],"B_nested_remainder":MANSIONS[b],
            "C_ignore_171309":MANSIONS[c],"idx":[a,b,c]}
def audit():
    candidates=[]
    for it in WIDTHS:
        w=it["width"]
        d=w+SHARED_MARKER_OFFSET
        row={k:v for k,v in it.items() if k!="width"}
        row.update({"width":str(w),"cross_gap":str(d),"residual":str(d-TARGET),
                    "matches_exact_conditional_edge":d==TARGET})
        candidates.append(row)
    attested=[row for row in WIDTHS if row["degree_type"]=="ATTESTED_E2"]
    assert len(attested)==6
    assert min(row["width"] for row in attested)==Q(69,4)
    assert min(row["width"]-REQUIRED_ZHANG for row in attested)==Q(19,4)
    assert candidates[0]["residual"]=="1/2"
    assert candidates[1]["residual"]=="3/2"
    assert not any(t["matches_exact_conditional_edge"] for t in candidates)
    # Adjacent '古十三' figures in Kaiyuan Zhanjing j.63: 七星 / 张 / 翼.
    three={"星":{"current":Q(7),"old":Q(13)},
           "张":{"current":Q(18),"old":Q(13)},
           "翼":{"current":Q(18),"old":Q(13)}}
    assert sum(v["current"] for v in three.values())==43
    assert sum(v["old"] for v in three.values())==39
    tests=[by_day(n) for n in [R+1,R+14,2*R+1,2*R+14]]
    want=[
       ("亢","亢","箕"),("奎","奎","觜"),
       ("箕","亢","危"),("觜","奎","星")]
    assert [tuple(t[k] for k in
             ("A_epoch_subtract","B_nested_remainder","C_ignore_171309"))
             for t in tests]==want
    # A & B coincide over R..2R-1 but not in the next cycle.
    for d in [R,R+1,R+14,2*R-1]:
        assert (d-R)%28==(d%R)%28
    assert (2*R-R)%28 != (2*R%R)%28
    # A and C are identical up to a *fixed phase shift* of R % 28 = 5.
    # Without an independently anchored day-count origin this is unidentifiable.
    for d in [0,1,R-1,R,R+1,2*R,2*R+14]:
        assert (d%28-(d-R)%28)%28==5
    # B's nested remainder resets at each multiple of R. Since R mod 28=5,
    # the day-to-day step at the reset is 24 (not 1) modulo 28.
    boundaries=[]
    for k in [1,2,3]:
        n=k*R
        advance_A=((n-R)%28-(n-1-R)%28)%28
        advance_B=((n%R)%28-((n-1)%R)%28)%28
        advance_C=((n%28)-((n-1)%28))%28
        assert (advance_A,advance_B,advance_C)==(1,24,1)
        boundaries.append({"boundary_D":n,"advance_A":advance_A,
                           "advance_B":advance_B,"advance_C":advance_C})
    return {
      "status":"E1_CONDITIONAL_TESTS_PASS",
      "source_quality":"E2 e-text, S1 manuscript original dual-read 0",
      "shared_cusp_target":str(TARGET),"required_Zhang_width":str(REQUIRED_ZHANG),
      "historical_type_matched_widths_count":len(attested),
      "historical_min_width":str(min(r["width"] for r in attested)),
      "historical_min_gap_residual":str(min(r["width"]-REQUIRED_ZHANG for r in attested)),
      "Zhang_candidates":candidates,
      "kaiyuan_three_adjacent_old13":{
         "star_7_current_vs_13_old":"7→13",
         "zhang_18_current_vs_13_old":"18→13",
         "yi_18_current_vs_13_old":"18→13",
         "three_current_sum":"43","three_old_sum":"39",
         "caution":"three local textual numbers cannot reconstruct an ancient full 28-host circle"},
      "Guanchen_constant":R,"Guanchen_mod28":R%28,
      "mansion_zero":"角","mansion_one":"亢","mansion_fourteen":"奎",
      "D_input":"UNDEFINED_HISTORIC_DAY_COUNT",
      "operators":{
         "A":"(D-171309)%28","B":"(D%171309)%28","C":"D%28"},
      "negative_control_days":tests,
      "cycle_boundary_jumps":boundaries,
      "A_C_fixed_phase_difference":R%28,
      "A_C_identifiability":"requires independent absolute day-count epoch",
      "B_nested_mod_defect":"advances by 24 not 1 across each R boundary; rejected if unbroken daily one-step rotation is required",
      "first_day_Kang_fourteenth_day_Kui":"RELATIVE_EXAMPLE_ONLY",
      "new_S1_fine_verifications":0,"historical_E3_birth":0,
      "historical_E4_full_chart":0,"E5_transmission":"OPEN",
      "remote_GitHub_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,sort_keys=True,indent=2))
