#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J167: audit BOTH Xuanming solar and lunar table interpolation on 1018-10.
Imports frozen J126 read-only. No free-fit constants. It does not claim to
reproduce Ogawa's inaccessible 1942 Part I or the full ancient 53-day method.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location(
    "j167_frozen_j126",
    BASE/"历推J126_1942小余双样与四大反事实固定模型_chatgpt.py")
if not spec or not spec.loader:
    raise RuntimeError("J126 frozen module not found")
X=importlib.util.module_from_spec(spec)
spec.loader.exec_module(X)

T=Q(8400)
Y=X.Y
OGAWA=Q(743,1000)
LIMIT=Q(3,4)

# Soma table 1: 21 actual term intervals from winter solstice to Li Dong.
# Each row: (days, day-minutes, seconds); one day=8400 minutes, one minute=8s.
TO_LIDONG=(
 ("冬至",14,4235,5),("小寒",14,5235,5),("大寒",14,6235,5),
 ("立春",14,7235,5),("雨水",15,35,5),("惊蛰",15,1235,5),
 ("春分",15,2435,5),("清明",15,3635,5),("谷雨",15,4835,5),
 ("立夏",15,5835,5),("小满",15,6835,5),("芒种",15,7835,5),
 ("夏至",15,7835,5),("小暑",15,6835,5),("大暑",15,5835,5),
 ("立秋",15,4835,5),("处暑",15,3635,5),("白露",15,2435,5),
 ("秋分",15,1235,5),("寒露",15,35,5),("霜降",14,7235,5),
)
def interval_days(row):
    _,d,m,s=row
    return (d*T+m+Q(s,8))/T

winter_to_lidong=sum((interval_days(r) for r in TO_LIDONG),Q(0))
lidong_to_xiaoxue=(14*T+6235+Q(5,8))/T
xiaoxue_to_daxue=(14*T+5235+Q(5,8))/T

# Frozen J126 target: 1018, model month k=12.
raw=X.raw_moon(1018,12)
n=X.N_822+1018-822
winter=X.winter(1018)
leap=((n%248057)*91371)%248057
mean=winter-Q(leap,T)+12*X.M
# Inherited J114/J125 phase: ORIGIN_822=7070138. J124 validates the
# winter-solstice modulo/day bridge, but not an independently dated lunar
# apogee. Treat absolute anomalistic phase and segment selection as conditional.
phase=((Q(n*3068055-leap)%(X.P*T))/T+12*(X.M-X.P))%X.P
assert phase>X.P/2
lunar_elapsed=phase-X.P/2
lunar_whole=int(lunar_elapsed)
lunar_fraction=lunar_elapsed-lunar_whole
assert lunar_whole==8 and Q(0)<lunar_fraction<Q(1)

# Solar correction: J126 equal-spaced 24-node linear interpolation.
uniform_position=((mean-winter)%Y)/(Y/24)
j126_solar=X.interp(X.SOLAR,uniform_position)
assert int(uniform_position)==21
assert X.SOLAR[21:23]==(-1122,-823)

# Sôma table 1 actual term time + table 2 discrete-day quadratic formula.
days_after_lidong=(mean-winter)-winter_to_lidong
assert Q(8)<days_after_lidong<Q(9)
term_fraction=days_after_lidong/lidong_to_xiaoxue
solar_start=Q(-1122)
solar_next=Q(-823)
solar_linear_actual=solar_start+(solar_next-solar_start)*term_fraction
initial_gain=Q(178043,10000)
gain_rate=Q(3606,10000)
solar_whole=int(days_after_lidong)
solar_remainder=days_after_lidong-solar_whole
solar_quadratic=(solar_start+initial_gain*solar_whole+
                 gain_rate*solar_whole*(solar_whole-1)/2+
                 solar_remainder*(initial_gain+gain_rate*solar_whole))

# Independent cross-check: Li & Zhang 1996 eq. (3), adjacent term intervals.
delta1=solar_next-solar_start
delta2=Q(-449)-solar_next
solar_eq3=(solar_start+days_after_lidong*delta1/lidong_to_xiaoxue+
           days_after_lidong*(delta1/lidong_to_xiaoxue-
                              delta2/xiaoxue_to_daxue)*
           (lidong_to_xiaoxue-days_after_lidong)/
           (lidong_to_xiaoxue+xiaoxue_to_daxue))
solar_shift_days=(solar_quadratic-j126_solar)/T
solar_shift_minutes=solar_shift_days*1440
solar_axis_only_minutes=(solar_linear_actual-j126_solar)/T*1440
solar_quadratic_increment_minutes=(solar_quadratic-solar_linear_actual)/T*1440

# Lunar correction: Soma table 4 lower half after near-point passage.
# Day 9/10/11 values: 3106/2881/2515; losses: 225/366.
SOMA_RET=(0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
S_n=Q(SOMA_RET[lunar_whole])
S_n1=Q(SOMA_RET[lunar_whole+1])
S_n2=Q(SOMA_RET[lunar_whole+2])
delta_n=S_n1-S_n
delta_next=S_n2-S_n1
assert (S_n,S_n1,S_n2)==(3106,2881,2515)
assert (delta_n,delta_next)==(-225,-366)

# Li & Zhang 1996 eq. (6): quadratic interpolation of the lunar table.
# J126 uses linear interpolation; this sample is after near-point, so the
# actual lunar correction is the negative of the positive lower-half table.
j126_lunar=X.interp(X.RET,lunar_elapsed)
lunar_quadratic=(S_n+lunar_fraction*(3*delta_n-delta_next)/2-
                 lunar_fraction*lunar_fraction*(delta_n-delta_next)/2)
lunar_shift_minutes=-(lunar_quadratic-j126_lunar)/T*1440

# Separate Sôma-corrected-rate sensitivity branch. This is NOT the printed
# 1644/1654 table. Sôma's equation (#2) recomputes the daily loss rates from
# the lower-half "历分" values; rebuild S_day9 by summing corrected days 1-8.
# Keep this branch distinct from the historical printed-table reconstruction.
lower_half_li_fen=(1234,1220,1203,1185,1167,1149,1131,1112,
                   1093,1074,1056,1039,1024,1012)
mean_lunar_motion=Q(112312503,100000)       # 1123.12503
time_per_arcminute=Q(74791316,10000000)    # 7.4791316
soma_corrected_rates=tuple(
    -(mean_lunar_motion-Q(value))*time_per_arcminute
    for value in lower_half_li_fen
)
soma_corrected_S_day9=sum(soma_corrected_rates[:8],Q(0))
soma_corrected_delta9=soma_corrected_rates[8]
soma_corrected_delta10=soma_corrected_rates[9]
soma_corrected_lunar_quadratic=(
    soma_corrected_S_day9+
    lunar_fraction*(3*soma_corrected_delta9-soma_corrected_delta10)/2-
    lunar_fraction*lunar_fraction*
    (soma_corrected_delta9-soma_corrected_delta10)/2
)
soma_corrected_lunar_shift_minutes=(
    -(soma_corrected_lunar_quadratic-j126_lunar)/T*1440
)

fraction_after_solar=(raw["fraction"]+solar_shift_days)%1
fraction_after_solar_and_lunar=(
    fraction_after_solar-(lunar_quadratic-j126_lunar)/T
)%1
initial_gap=(raw["fraction"]-OGAWA)*1440
solar_only_residual=(fraction_after_solar-OGAWA)*1440
final_residual=(fraction_after_solar_and_lunar-OGAWA)*1440
threshold_margin=(fraction_after_solar_and_lunar-LIMIT)*1440
total_shift_minutes=(fraction_after_solar_and_lunar-raw["fraction"])*1440
fraction_after_soma_corrected_rates=(
    fraction_after_solar-(soma_corrected_lunar_quadratic-j126_lunar)/T
)%1
soma_corrected_residual=(fraction_after_soma_corrected_rates-OGAWA)*1440
soma_corrected_threshold_margin=(
    fraction_after_soma_corrected_rates-LIMIT
)*1440

assert abs(float(initial_gap)-13.407426854197729)<1e-9
assert abs(float(solar_axis_only_minutes)-(-5.130358734316649))<1e-9
assert abs(float(solar_quadratic_increment_minutes)-(-1.657918836972917))<1e-9
assert abs(float(solar_shift_minutes)-(-6.788277571289566))<1e-9
assert abs(float(lunar_shift_minutes)-(-2.098709185056213))<1e-9
assert abs(float(fraction_after_solar)-0.747596631446464)<1e-10
assert abs(float(fraction_after_solar_and_lunar)-0.7461391945123972)<1e-10
assert abs(float(final_residual)-4.520440097851949)<1e-8
assert abs(float(soma_corrected_S_day9)-3111.316950608416)<1e-9
assert abs(float(soma_corrected_delta9)-(-225.309063823948))<1e-9
assert abs(float(soma_corrected_delta10)-(-367.412564223948))<1e-9
assert abs(float(soma_corrected_lunar_quadratic)-2948.7452590287867)<1e-9
assert abs(float(soma_corrected_lunar_shift_minutes)-(-2.9854806294246226))<1e-9
assert abs(float(fraction_after_soma_corrected_rates)-0.7455233810093636)<1e-10
assert abs(float(soma_corrected_residual)-3.6336686534835407)<1e-8
assert abs(float((solar_eq3-solar_quadratic)/T*1440))<0.01
assert final_residual>Q(72,100)
assert fraction_after_solar_and_lunar<LIMIT

out={
 "check":"J167_1018_XUANMING_SOLAR_AND_LUNAR_QUADRATIC_INTERPOLATION",
 "frozen_j126_fraction":float(raw["fraction"]),
 "ogawa_1942_part_II_p94_fraction_rounded":float(OGAWA),
 "initial_difference_minutes":float(initial_gap),
 "winter_to_mean_days":float(mean-winter),
 "winter_to_lidong_days":float(winter_to_lidong),
 "mean_after_lidong_days":float(days_after_lidong),
 "lunar_anomaly_phase_days":float(phase),
 "lunar_elapsed_after_near_point_days":float(lunar_elapsed),
 "solar_j126_equal_grid_units":float(j126_solar),
 "solar_actual_term_linear_units":float(solar_linear_actual),
 "solar_soma_discrete_quadratic_units":float(solar_quadratic),
 "solar_li_zhang_eq3_units":float(solar_eq3),
 "solar_axis_only_shift_minutes":float(solar_axis_only_minutes),
 "solar_quadratic_increment_minutes":float(solar_quadratic_increment_minutes),
 "solar_total_shift_minutes":float(solar_shift_minutes),
 "lunar_j126_linear_table_value":float(j126_lunar),
 "lunar_soma_table_day9_10_11":(int(S_n),int(S_n1),int(S_n2)),
 "lunar_daily_loss_rates":(int(delta_n),int(delta_next)),
 "lunar_quadratic_table_value":float(lunar_quadratic),
 "lunar_quadratic_shift_minutes_printed_table":float(lunar_shift_minutes),
 "soma_corrected_lower_half_rates_days1_to10":tuple(float(x) for x in soma_corrected_rates[:10]),
 "soma_corrected_S_day9":float(soma_corrected_S_day9),
 "soma_corrected_delta_day9_day10":(float(soma_corrected_delta9),float(soma_corrected_delta10)),
 "soma_corrected_lunar_quadratic_table_value":float(soma_corrected_lunar_quadratic),
 "soma_corrected_lunar_shift_minutes":float(soma_corrected_lunar_shift_minutes),
 "fraction_after_soma_corrected_rates":float(fraction_after_soma_corrected_rates),
 "remaining_difference_soma_corrected_rates_minutes":float(soma_corrected_residual),
 "margin_to_0_75_soma_corrected_rates_minutes":float(soma_corrected_threshold_margin),
 "soma_corrected_rates_are_not_historical_printed_table":True,
 "fraction_after_solar_only":float(fraction_after_solar),
 "fraction_after_solar_and_lunar":float(fraction_after_solar_and_lunar),
 "total_shift_minutes":float(total_shift_minutes),
 "remaining_difference_to_ogawa_minutes":float(final_residual),
 "margin_to_0_75_minutes":float(threshold_margin),
 "ogawa_three_decimal_rounding_uncertainty_minutes":0.72,
 "phase_origin_inherited_from_J114_ORIGIN_822_7070138":True,
 "phase_origin_independently_anchored_to_historical_apogee":False,
 "lunar_segment_selection_conditional_on_phase_origin":True,
 "xuanming_anomalistic_month_starts_at_apogee_per_Li_Zhang_1996":True,
 "ogawa_1942_part_I_read":False,
 "full_ancient_53_day_lunar_algorithm_reproduced":False,
 "historical_1018_algorithm_attribution_proven":False,
 "j126_or_j127_modified":False,
 "remote_ci":"NOT_RUN"
}
if __name__=="__main__":
    print(json.dumps(out,ensure_ascii=False,indent=2))
