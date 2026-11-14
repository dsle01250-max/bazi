#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J134. Recompute 1497 lunar positions from Takesako 2020 TABLE 2.
Sources: https://www.kotenmon.com/dld/papers/237.pdf (printed pp3,8,9,19,20)
and https://www.wagoyomi.info/futenreki/futenreki_moon.html
Only transcribed mansion/degree-minute-second values are ancient-copy data.
Mansion origins are researcher's reconstructed 1497 値, NOT independently
observed manuscript data. The day1/day2 "疾初50"/"疾初59" are original
copy labels; following E indices are inferred +9/day (not read from text).
Do not treat self-sample reconstruction as independent blind validation.
"""
from fractions import Fraction as Q
from math import sqrt
import json
from statistics import mean

# day, mansion, host-initial coordinate in Chinese degrees (researcher's
# reconstructed values), within-host degree, centesimal min/sec,
# inferred continuous 9-limit-day index.
ROWS=(
 (1,"危","325.69",6,34,68,50),
 (2,"室","343.69",1,87,29,59),
 (3,"室","343.69",15,20,43,68),
 (4,"奎","5.44",1,30,43,77),
 (5,"奎","5.44",14,17,29,86),
 (6,"婁","22.94",9,31,0,95),
 (7,"胃","35.94",8,71,57,104),
 (8,"昴","50.44",6,39,0,113),
 (9,"畢","61.44",7,33,29,122),
 (10,"参","78.44",2,18,43,131),
 (11,"井","87.44",5,25,57,140),
 (12,"井","87.44",17,55,85,149),
 (13,"鬼","117.44",0,9,27,158),
 (14,"柳","120.44",9,85,81,167),
 (15,"張","141.44",1,85,57,176),
)
CIRCLE=Q("365.25")
MEAN=Q("13.37")
ORIGINAL_LIMIT_LABELS={1:50,2:59}
def move_angle(x):
    """Signed shortest difference with one complete Chinese-degree revolution."""
    return (x+CIRCLE/2)%CIRCLE-CIRCLE/2
def correction(E):
    """Four-quadrant parity: + fast-first/last; - slow-first/last."""
    M=E%248
    if M<=62: return Q(M*(124-M),700)
    if M<=124: return Q((124-M)*M,700)
    if M<=186:
        m=M-124; return -Q(m*(124-m),700)
    m=248-M
    return -Q(m*(124-m),700)
def run():
    assert len(ROWS)==15
    a={d:(Q(host)+deg+Q(minute,100)+Q(second,10000))
       for d,name,host,deg,minute,second,E in ROWS}
    hosts={d:name for d,name,host,deg,minute,second,E in ROWS}
    e={d:E for d,name,host,deg,minute,second,E in ROWS}
    assert e[1]==50 and e[2]==59
    assert all(e[d]-e[d-1]==9 for d in range(2,16))
    D={d:correction(e[d]) for d in a}
    assert a[1]==Q("332.0368") and a[4]==Q("6.7443")
    assert a[15]==Q("143.2957")
    vel={d:((a[d]-a[d-1])%CIRCLE) for d in range(2,16)}
    accel={d:vel[d]-vel[d-1] for d in range(3,16)}
    assert vel[4]==Q("13.1000")
    assert [float(accel[d]) for d in range(4,9)]==[-.2314,-.2314,-.2315,-.2314,-.2314]
    # Fix origin and mean motion at day 2: zero free fits after that day.
    # Mean rate 13.37 and E progression were inferred in the same source.
    predict={d:(a[2]+MEAN*(d-2)+D[d]-D[2])%CIRCLE for d in range(2,16)}
    residual={d:move_angle(a[d]-predict[d]) for d in predict}
    assert max(abs(v) for v in residual.values())==Q(9,17500)
    assert abs(residual[14])==Q(9,17500)
    rmse=sqrt(mean(float(x*x) for x in residual.values()))
    assert abs(rmse-0.0001543348372290174)<1e-14
    no_D={d:(a[2]+MEAN*(d-2))%CIRCLE for d in predict}
    no_D_rmse=sqrt(mean(float(move_angle(a[d]-no_D[d])**2) for d in predict))
    assert abs(no_D_rmse-6.333733973505901)<1e-11
    same=[]
    for d in (2,4,11):
        assert hosts[d]==hosts[d+1]
        observed=vel[d+1]
        expected=MEAN+D[d+1]-D[d]
        r=observed-expected
        assert abs(r)<=Q(1,10000)
        same.append({"start_day":d,"mansion":hosts[d],"observed_motion":float(observed),
                     "model_motion":float(expected),"difference_chinese_deg":float(r)})
    # Condition control: day1->day2 does not follow uniform mean 13.37.
    boundary_mean=vel[2]-(D[2]-D[1])
    assert abs(float(boundary_mean)-13.333242857142857)<1e-12
    boundary_bad=boundary_mean-MEAN
    assert abs(float(boundary_bad)+0.03675714285714286)<1e-12
    # Common m(124-m) polynomial shape, but Islamic zij table is in
    # day ten-thousandths, while Japanese D is in Chinese degrees.
    m=62
    jp_peak=Q(m*(124-m),700)
    zij_peak=Q(m*(124-m),10000)*MEAN
    assert jp_peak>zij_peak
    assert Q(248,9)>Q(27,1) and Q(248,9)<Q(28,1)
    out={
      "study":"J134_1497_lunar_daily_mansion_longitude_recomputation",
      "unit":"Chinese degree: full circle = 365.25",
      "source":"Takesako 2020 printed p9 and p19, full 15-row author transcription",
      "source_original_1497_manuscript":"IWASE BUNKO LATER COPY; printed p3 facsimile shows days1-6 only",
      "observed_original_limit_labels":"only days1-2 (50,59), later limits inferred",
      "n_original_position_rows_in_author_transcription":15,
      "no_independent_blind_validation":True,
      "data":[{"day":d,"mansion":hosts[d],"A_chinese_deg":float(a[d]),
               "E_reconstructed":e[d],"D_chinese_deg":float(D[d]),
               "observed_daily_motion":(float(vel[d]) if d in vel else None),
               "second_difference":(float(accel[d]) if d in accel else None),
               "reconstructed_position":(float(predict[d]) if d in predict else None),
               "residual_chinese_deg":(float(residual[d]) if d in residual else None)}
              for d in range(1,16)],
      "model":{"fixed_anchor_day":2,"fixed_mean_motion_chinese_deg_per_day":float(MEAN),
               "quadrants":"D=+/-m(124-m)/700 with fast-first/last and slow-first/last",
               "limits_per_day":9,"full_anomalistic_cycle_days":float(Q(248,9)),
               "constant_acceleration_chinese_deg_per_day_sq":float(Q(162,700))},
      "day2_to_day15_max_abs_error_chinese_deg":float(max(abs(v) for v in residual.values())),
      "day2_to_day15_rmse_chinese_deg":rmse,
      "no_correction_rmse_chinese_deg":no_D_rmse,
      "same_mansion_daily_motion_tests":same,
      "day1_to_day2_mean_motion_implied":float(boundary_mean),
      "day1_boundary_offset_vs_constant_mean_chinese_deg":float(boundary_bad),
      "negative_accel_days_4_to_8":[float(accel[d]) for d in range(4,9)],
      "positive_accel_days_12_to_15":[float(accel[d]) for d in range(12,16)],
      "islamic_zij_comparison_CONDITIONAL":{
         "source":"Takesako 2020 printed p5 citing Kennedy (1964)",
         "zij_moon_time_day_ten_thousandths_formula":"m*(124-m)",
         "convert_using_mean_moon_13_37_chinese_deg_per_day":True,
         "japan_amplitude_deg":float(jp_peak),
         "zij_converted_amplitude_deg":float(zij_peak),
         "japan_over_zij_ratio":float(jp_peak/zij_peak),
         "one_to_one_coefficients_identical":False,
         "historical_adoption_or_transmission":"NOT_DEMONSTRATED"},
      "remaining":"original entire manuscript independent E3 transcription, 1497 days16-30 frozen holdout, 1494/1500 comparisons, raw 794 28 host zero, main/CI unchanged"
    }
    return out
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
