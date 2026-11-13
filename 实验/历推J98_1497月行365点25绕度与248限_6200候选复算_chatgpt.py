#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J98. Independent arithmetic on Takesako (2020), Math History Studies #237
p9 table2's *modern investigator-converted* ancient 1497 lunar daily longitudes.
NOT a fresh transcription of independent manuscript imagery; no historical
propagation chain, place or calendar epoch is inferred from these tests.
All dates labeled by Japanese Meio 6 old-calendar lunar first month.
Use 365.25 ancient degrees/circle, NOT modern 360 degrees/circle.
Pure Python standard library.
"""
import json
from fractions import Fraction

MOON_1497_OLD_MONTH1 = [
    332.0368,345.5629,358.8943,6.7443,19.6129,
    32.2500,44.6557,56.8300,68.7729,80.6243,
    92.6957,104.9985,117.5327,130.2981,143.2957,
]
PERIOD_OLD_DEGREES = 365.25
MONTH_PERIODS = {
    "anomalistic": 27.554551, "synodic": 29.530589,
    "sidereal": 27.321661, "draconic": 27.21222,
}
def unwrap_month(positions, circumference=365.25):
    seen=[];off=0.0
    for raw in positions:
        if seen and raw+off < seen[-1]-100:
            off+=circumference
        seen.append(raw+off)
    return seen

def run():
    l=unwrap_month(MOON_1497_OLD_MONTH1)
    v=[l[i]-l[i-1] for i in range(1,len(l))]
    a=[v[i]-v[i-1] for i in range(1,len(v))]
    assert len(l)==15 and len(v)==14 and len(a)==13
    # Transition: old month day 3 -> day 4. If erroneously 360°, gives 7.85.
    correct=round(v[2],4)
    wrong=round(MOON_1497_OLD_MONTH1[3]+360-MOON_1497_OLD_MONTH1[2],4)
    assert correct==13.1 and wrong==7.85
    assert round(correct-wrong,4)==5.25
    expected=2*9**2/700
    negative={day:round(a[day-3],4) for day in range(4,10)}
    positive={day:round(a[day-3],4) for day in range(12,15)}
    maxneg=max(abs(a[day-3]+expected) for day in range(4,10))
    maxpos=max(abs(a[day-3]-expected) for day in range(12,15))
    assert maxneg<0.00008 and maxpos<0.00025
    # Not a uniform quadratic over quadrant switches.
    assert abs(a[10-3]+expected)>0.01
    assert abs(a[11-3]-expected)>0.01
    max_corr=Fraction(62*(124-62),700)
    assert round(float(max_corr),4)==5.4914
    fen_corr=100*max_corr
    assert fen_corr==Fraction(62*(124-62),7)
    old_period=Fraction(248,9)
    assert float(old_period)>27.55 and float(old_period)<27.56
    assert 225*old_period==6200
    assert 22073-15873==6200
    controls={}
    for kind,p in MONTH_PERIODS.items():
        k=round(6200/p)
        controls[kind]={"nearest_cycles":k,"residual_days":round(6200-k*p,6)}
    assert controls["anomalistic"]["nearest_cycles"]==225
    assert abs(controls["anomalistic"]["residual_days"])<0.227
    assert all(abs(controls[k]["residual_days"])>1.0 for k in ("sidereal","draconic","synodic"))
    return {
        "status":"LOCAL_E1_PASS",
        "historical_data_origin":"Takesako2020 paper p9 table2 (converted longitudes)",
        "old_lunar_days":list(range(1,16)),
        "old_degrees":MOON_1497_OLD_MONTH1,
        "circumference_old_degrees":PERIOD_OLD_DEGREES,
        "unwrapped_old_degrees":[round(t,4) for t in l],
        "day_speeds_old_degrees":[round(t,4) for t in v],
        "day_accelerations_old_degrees":[round(t,4) for t in a],
        "day3_to_day4_correct_old_speed":correct,
        "day3_to_day4_wrong360_speed":wrong,
        "theoretical_quadratic_accel":expected,
        "negative_accel_4th_to_9th":negative,
        "positive_accel_12th_to_14th":positive,
        "max_abs_error_negative":maxneg,
        "max_abs_error_positive":maxpos,
        "max_correction_old_degrees":float(max_corr),
        "max_correction_ancient_fen":float(fen_corr),
        "ancient_anomalistic_days":float(old_period),
        "modern_mean_anomalistic_days":MONTH_PERIODS["anomalistic"],
        "modern_period_delta_minutes":round((float(old_period)-MONTH_PERIODS["anomalistic"])*1440,5),
        "p4071_day_count_difference":6200,
        "p4071_day_count_equals_225_ancient_cycles":True,
        "other_modern_lunar_month_controls":controls,
        "historical_cycle_225_not_proven":True,
        "no_independent_cross_year_blind_test":True,
    }

if __name__=="__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
