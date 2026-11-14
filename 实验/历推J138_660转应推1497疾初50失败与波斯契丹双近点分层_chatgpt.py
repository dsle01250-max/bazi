#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J138: J127 660 Futian epoch -> 1497 limit50: non-fitted phase-bridge test.
Plus independent 1272 Persian Qitai-calendar dual-period example.
The two calendars must NOT be treated as identical. Does NOT alter J127,
J134 sealed model, or Japanese historical date. Read-only import of J127.
Published sources:
Takesako 2016/2020: https://www.kotenmon.com/dld/papers/223.pdf
                     https://www.kotenmon.com/dld/papers/237.pdf
Isahaya 2013 pp200-205:
https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf
Results are exact Fraction arithmetic and secondary-source comparison, NOT
true 1497 old manuscript E3 / E4 diffusion proof.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util,json

FROZEN="历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py"
E1497=F(50)
LIM_CYCLE=F(248)
LOCAL=F(248,9)
QITAI_SOLAR=F("365.2436")
QITAI_DRIFT=F("7.0338")
QITAI_LONG=(QITAI_SOLAR-QITAI_DRIFT)/13
QITAI_LOCAL_PUBLISHED=F("27.5556")
QITAI_PHASE_1264=F("23.2836")
def load():
    path=Path(__file__).resolve().parent/FROZEN
    sp=importlib.util.spec_from_file_location("j138_J127_readonly",path)
    if sp is None or sp.loader is None:
        raise FileNotFoundError(str(path))
    m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m
def lunar_eq_units(k):
    k=int(k)%248
    return k*(124-k) if k<124 else -(k-124)*(248-k)
def minor_angle(a,b,period=LIM_CYCLE):
    return (a-b+period/2)%period-period/2
def run():
    F127=load()
    assert F127.run()["selected_cases_matched"]==7
    p=F127.origin_registers(1164)
    q=F127.origin_registers(1497)
    assert p["n"]==504 and q["n"]==837
    assert p["jan_rotation"]==F("4.0946")
    assert q["jan_mean"]==F("39.7990")
    assert q["jan_rotation"]==F("15.5144")
    jan=F127.futian(1497,0)
    assert jan["normal_advance_index"]==40
    assert abs(jan["true"]-F("40.1162"))<F(1,10000)
    # Hypothesis H0: same zero and orientation; full 248 phase from 27.5544.
    hb=q["jan_rotation"]*LIM_CYCLE/F127.ANOM
    hb9=q["jan_rotation"]*9
    assert F("139.63")<hb<F("139.64")
    assert abs(hb-hb9)<F(1,100)
    # A less arbitrary but still NOT independently documented alternative:
    # use 248/9 as LONG period; align to published 1164 rotation, not 1497.
    zero_A=(p["jan_rotation"]-
            ((p["total"]-p["leap"])%LOCAL))%LOCAL
    phase_A=((q["total"]-q["leap"])%LOCAL+zero_A)%LOCAL
    ha=phase_A*9
    assert ha==F("93.724")
    diffB=minor_angle(hb,E1497)
    diffA=minor_angle(ha,E1497)
    assert F(89)<diffB<F(90)
    assert diffA==F("43.724")
    # A conditional 1497 midnight offset if phase at the mean new moon is
    # 39.7990 and observed day starts at sexagenary integer 40.
    # This is NOT a verified historical time conversion, just a range test.
    dt=40-q["jan_mean"]
    assert dt==F("0.201")
    hb_mid=((q["jan_rotation"]+dt)%F127.ANOM)*LIM_CYCLE/F127.ANOM
    ha_mid=((phase_A+dt)%LOCAL)*9
    assert F(91)<minor_angle(hb_mid,E1497)<F(92)
    assert F(45)<minor_angle(ha_mid,E1497)<F(46)
    # Even sign and half-cycle variants do not establish a mapping.
    switch_variants={}
    for name,x in (("J127_direct",hb),("local_period_1164_anchor",ha)):
        switch_variants[name]=[{
          "sign":sgn,"half_cycle":half,
          "error_limits":float(minor_angle(sgn*x+half,E1497))}
          for sgn in (-1,1) for half in (0,124)]
    # Independently published dual design of the Persian Qitai calendar.
    assert QITAI_LONG==F("27.5546")
    assert QITAI_LOCAL_PUBLISHED!=LOCAL
    assert 0<QITAI_LOCAL_PUBLISHED-LOCAL<F(1,10000)
    assert max(lunar_eq_units(i) for i in range(248))==3844
    assert min(lunar_eq_units(i) for i in range(248))==-3844
    def qitai_lunar_start(year_after_1264,annual_drift):
        # Isahaya 2013 p201 equation V; not a Japanese calendrical forecast.
        return (QITAI_PHASE_1264+annual_drift*year_after_1264)%QITAI_LOCAL_PUBLISHED
    T=233  # 1497 minus Qitai calendar historical epoch 1264: purely sensitivity
    correct=qitai_lunar_start(T,QITAI_DRIFT)
    wrong_drift=QITAI_SOLAR-13*LOCAL
    wrong=qitai_lunar_start(T,wrong_drift)
    accumulated_error=(QITAI_DRIFT-wrong_drift)*T
    assert correct==F("8.8230")
    assert F("5.928")<wrong<F("5.929")
    assert F("2.894")<accumulated_error<F("2.895")
    assert correct*9==F("79.407")
    # Source describes short 27.5556 for LOCAL modular reduction and long
    # 7.0338 solar-year drift. It does NOT say 1497 Japan copied Qitai.
    return {
     "case":"J138_1497_LIMIT50_BRIDGE_AND_QITAI_DUAL_ANOMALISTIC_PERIOD",
     "sources":[
       "Takesako 2016 p13 reconstruction of 660 responses from 1164 witness",
       "Takesako 2020 p8 old copy day1 疾初50 and day2 疾初59",
       "Isahaya 2013 SCIAMVS XIV pp200-205 primary Persian Qitai critical edition"],
     "J127_frozen_1497":{
       "rain":float(q["rain"]),"leap":float(q["leap"]),
       "january_mean_sexagenary":float(q["jan_mean"]),
       "january_rotation_days":float(q["jan_rotation"]),
       "january_true_sexagenary":float(jan["true"]),
       "normal_advance_index":jan["normal_advance_index"]},
     "1497_recorded_day1_moon_limit":50,
     "hypothesis_same_zero_orientation_no_1497_fitting":{
       "J127_month_0_E_248":float(hb),"E_by_nine_times_day":float(hb9),
       "discrepancy_limits":float(diffB),"discrepancy_days_at_9_limits_per_day":float(diffB/9),
       "bridge_result":"DIRECT_IDENTITY_FAIL"},
     "alternative_LONG_248_over_9_aligned_only_at_1164":{
       "1164_rotation_response_for_A_days":float(zero_A),
       "1497_rotation_A_days":float(phase_A),
       "1497_E_248":float(ha),
       "difference_from_original_50_limits":float(diffA),
       "difference_days_at_9_limits_per_day":float(diffA/9),
       "bridge_result":"DIRECT_IDENTITY_FAIL"},
     "conditional_civil_day_start_offset":{
       "fractional_day_delta_from_J127_mean_to_integer40":float(dt),
       "direct_E_at_assumed_day_start":float(hb_mid),
       "alternate_A_E_at_assumed_day_start":float(ha_mid),
       "historical_time_standard_asserted":False},
     "orientation_and_half_cycle_sensitivity":switch_variants,
     "Qitai_1272_nonidentical_comparison":{
       "year_length_days":float(QITAI_SOLAR),
       "solar_year_minus_13_anomalistic_months_days":float(QITAI_DRIFT),
       "long_anomalistic_days":float(QITAI_LONG),
       "short_248_over_9":float(LOCAL),
       "short_rounded_in_Persian_calendrical_text":float(QITAI_LOCAL_PUBLISHED),
       "lunar_eq_peak_in_one_ten_thousandth_day_units":3844,
       "phase_for_illustrative_T_233_with_documented_dual_scheme_days":float(correct),
       "phase_if_local_248_over_9_WRONGLY_used_for_long_term_days":float(wrong),
       "unwrapped_accumulated_phase_difference_days":float(accumulated_error),
       "this_is_not_a_1497_Japanese_historical_prediction":True},
     "missing_bridge":"independent zero/units/orientation, mean-new-moon to AM0, actual phase resets",
     "independent_1497_old_mansion_holdout":0,
     "Babylonian_India_Qintian_Futian_attribution":"Isahaya academic cross-cultural argument, not a direct witness of Japanese adoption",
     "657_Jiuzhi_epoch_NOT_660_Futian_epoch":True,
     "J134_locked_forecasts_unchanged":True,
     "remote_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
