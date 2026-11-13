#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J102: 1272 Persian lunar-argument shift vs 1497 Japanese lunar limits
and Suga-Isahaya 2019 p16 15-row table audit, pure stdlib exact rational.
This is a mathematical linkage and an audit of scholar-transcribed outputs,
NOT direct old-manuscript full-year ephemeris/blind verification.
"""
from fractions import Fraction as Q
import json

SYNODIC=Q(295306,10000)
ANOMALISTIC_ROUNDED=Q(275556,10000)
UNITS_PER_DAY=9
CYCLE_LIMITS=248
PERSIAN_RECORDED_SHIFT=Q(177754,10000)
# Gregorian year, Hijri year, Old A, New B, London, Paris, Chinese Jin/Yuan
ROWS=[
 (1208,604,5,4,4,4,4), (1213,610,10,9,9,12,9),
 (1232,630,10,9,9,9,9), (1238,635,3,4,4,4,4),
 (1243,641,9,8,8,8,8), (1246,644,5,4,4,4,4),
 (1259,658,12,11,11,11,11), (1268,666,2,1,1,1,1),
 (1273,672,6,6,6,6,6), (1276,674,4,3,3,3,3),
 (1278,677,12,11,11,11,11), (1281,680,9,8,8,8,8),
 (1287,686,2,1,1,1,2), (1289,688,11,10,10,10,10),
 (1303,702,6,5,5,5,5),
]
# Scholar PDF p16 parentheses signify missing specific Chinese leap marker:
# London 1259,1273 and Paris 1213. Do not count as unequivocal leap-month E3.

def phase_of_japanese_day(days):
    return (50+UNITS_PER_DAY*days)%CYCLE_LIMITS

def japanese_limit_label(phase):
    if phase<62:return ("疾初",phase)
    if phase<124:return ("疾末",124-phase)
    if phase<186:return ("迟初",phase-124)
    return ("迟末",248-phase)

def run():
    raw_advance=UNITS_PER_DAY*SYNODIC
    mean_shift=raw_advance%CYCLE_LIMITS
    assert raw_advance==Q(2657754,10000)
    assert mean_shift==PERSIAN_RECORDED_SHIFT==Q(88877,5000)
    # Ancient convenient 248/9 period is exact in limits; 27.5556 days
    # is only its four-decimal rounding.
    historical_rounding_seam=mean_shift-UNITS_PER_DAY*(SYNODIC-ANOMALISTIC_ROUNDED)
    assert historical_rounding_seam==Q(1,2500)
    assert UNITS_PER_DAY*ANOMALISTIC_ROUNDED==Q(2480004,10000)
    pos29=phase_of_japanese_day(29);pos30=phase_of_japanese_day(30)
    assert (pos29,japanese_limit_label(pos29))==(63,("疾末",61))
    assert (pos30,japanese_limit_label(pos30))==(72,("疾末",52))
    # The source explicitly presents 15 rows (14 differences plus 1273 control).
    assert len(ROWS)==15
    count=lambda index:sum(r[3]==r[index] for r in ROWS)
    assert (count(4),count(5),count(6))==(15,14,14)
    assert sum(r[2]!=r[3] for r in ROWS)==14
    assert [r[0] for r in ROWS if r[3]!=r[5]]==[1213]
    assert [r[0] for r in ROWS if r[3]!=r[6]]==[1287]
    assert [r[0] for r in ROWS if r[2]==r[3]]==[1273]
    assert [r[2:4] for r in ROWS if r[0] in (1208,1238)]==[(5,4),(3,4)]
    # This is a hypothetical bound IF rounding the period were incorrectly
    # repeated once per month; NOT a demonstrated historical real-time error.
    sensitivity_seconds_for_12_cycles=12*historical_rounding_seam*Q(86400,9)
    assert sensitivity_seconds_for_12_cycles==Q(1152,25)
    return {
      "status":"E1_LOCAL_EXACT_PASS",
      "Persian_shift_as_recorded_limit_units":float(PERSIAN_RECORDED_SHIFT),
      "Qitai_mean_synodic_days":float(SYNODIC),
      "9_times_mean_synodic_limits":float(raw_advance),
      "minus_248_limits":float(mean_shift),
      "Qitai_rounded_anomalistic_days":float(ANOMALISTIC_ROUNDED),
      "9_times_rounded_anomalistic_limits":float(9*ANOMALISTIC_ROUNDED),
      "rounding_seam_limit_units":float(historical_rounding_seam),
      "hypothetical_12_repetition_seconds_not_historical_measured_error":float(sensitivity_seconds_for_12_cycles),
      "Japan_old_month_29d":{"argument":pos29,"label":japanese_limit_label(pos29)},
      "Japan_wrong_30d":{"argument":pos30,"label":japanese_limit_label(pos30)},
      "2019_15_rows":len(ROWS),
      "new_B_vs_London_numeric_matches":count(4),
      "new_B_vs_Paris_numeric_matches":count(5),
      "new_B_vs_JinYuan_numeric_matches":count(6),
      "A_vs_B_different":sum(r[2]!=r[3] for r in ROWS),
      "Paris_exception_year":1213,
      "JinYuan_exception_year":1287,
      "London_missing_leap_word_years":[1259,1273],
      "Paris_missing_leap_word_year":[1213],
      "2019_paper_has_not_yet_third_independent_conjunction_term_time_pair":True,
      "this_is_no_new_full_source_manuscript_blind_test":True
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
