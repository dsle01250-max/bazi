#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J166: replace ONLY J126's equal-time linear solar interpolation with
Soma's published actual-term timeline + quadratic loss/gain formula.
J126 source stays frozen and is imported read-only. No historical attribution
or free-fit parameter is introduced. Values in Soma table are rounded.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location(
    "j166_frozen_j126",
    BASE/"历推J126_1942小余双样与四大反事实固定模型_chatgpt.py")
if not spec or not spec.loader:
    raise RuntimeError("J126 frozen module not found")
X=importlib.util.module_from_spec(spec)
spec.loader.exec_module(X)

T=Q(8400)
Y=X.Y
OGAWA=Q(743,1000)
LIMIT=Q(3,4)

# Sôma table 1: intervals FROM the named qi TO the following qi.
# 1 minute = 8 seconds, so each printed 5 seconds is 5/8 minute.
# The 21 intervals from winter solstice through Frost Descent end at Li Dong.
TO_LIDONG=(
 ("冬至",14,4235),("小寒",14,5235),("大寒",14,6235),
 ("立春",14,7235),("雨水",15,35),("惊蛰",15,1235),
 ("春分",15,2435),("清明",15,3635),("谷雨",15,4835),
 ("立夏",15,5835),("小满",15,6835),("芒种",15,7835),
 ("夏至",15,7835),("小暑",15,6835),("大暑",15,5835),
 ("立秋",15,4835),("处暑",15,3635),("白露",15,2435),
 ("秋分",15,1235),("寒露",15,35),("霜降",14,7235),
)
offset_units=sum((d*T+m+Q(5,8) for _,d,m in TO_LIDONG),Q(0))
lidong_offset=offset_units/T
# Sôma table 1: Li Dong -> Xiao Xue is 14d 6235m 5s.
lidong_to_xiaoxue=(14*T+6235+Q(5,8))/T

# Freeze J126's exact 1018, month index 12.
raw=X.raw_moon(1018,12)
n=X.N_822+1018-822
winter=X.winter(1018)
leap=((n%248057)*91371)%248057
mean=winter-Q(leap,T)+12*X.M
phase=((Q(n*3068055-leap)%(X.P*T))/T+12*(X.M-X.P))%X.P
first_half=phase<=X.P/2
assert not first_half
elapsed_lunar=phase-X.P/2
assert Q(8)<elapsed_lunar<Q(9)

# J126's current equal-interval interpolation.
uniform_position=((mean-winter)%Y)/(Y/24)
j126_solar_units=X.interp(X.SOLAR,uniform_position)
assert int(uniform_position)==21
assert X.SOLAR[21:23]==(-1122,-823)

# Use actual Sôma Table 1 term time, then Table 2 Li Dong polynomial.
days_after_lidong=(mean-winter)-lidong_offset
assert Q(8)<days_after_lidong<Q(9)
actual_term_fraction=days_after_lidong/lidong_to_xiaoxue
solar_start=Q(-1122)
solar_next=Q(-823)
linear_actual=solar_start+(solar_next-solar_start)*actual_term_fraction
# Table 2 Li Dong: 損益率 +0.3606, 初日損益 +17.8043, 朓朒数 -1122.
initial_gain=Q(178043,10000)
gain_rate=Q(3606,10000)
whole_days=int(days_after_lidong)
fractional_day=days_after_lidong-whole_days
solar_quadratic=(solar_start+initial_gain*whole_days+
                 gain_rate*whole_days*(whole_days-1)/2+
                 fractional_day*(initial_gain+gain_rate*whole_days))

# Convert the replacement correction to a change in J126's true fraction.
new_fraction=(raw["fraction"]+(solar_quadratic-j126_solar_units)/T)%1
time_axis_delta=(linear_actual-j126_solar_units)/T*1440
quadratic_delta=(solar_quadratic-linear_actual)/T*1440
total_solar_delta=(solar_quadratic-j126_solar_units)/T*1440
initial_gap=(raw["fraction"]-OGAWA)*1440
residual=(new_fraction-OGAWA)*1440

# J126 RET table local interval vs Sôma Table 4, lower half after near point.
SOMA_RET=(0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
ret_local=(X.RET[8],X.RET[9])
soma_ret_local=(SOMA_RET[8],SOMA_RET[9])
assert ret_local==soma_ret_local==(3106,2881)
# There is a separate day-2 discrepancy (J126 820 vs Sôma 830),
# but the 1018 phase uses days 9->10, so that entry is not sampled.
assert X.RET[1]==820 and SOMA_RET[1]==830

assert abs(float(initial_gap)-13.4074268542)<1e-8
assert abs(float(time_axis_delta)-(-5.1303587343))<1e-8
assert abs(float(quadratic_delta)-(-1.657918836972917))<1e-8
assert abs(float(total_solar_delta)-(-6.788277571289566))<1e-8
assert abs(float(new_fraction)-0.747596631446)<1e-10
assert new_fraction<LIMIT
assert abs(float(residual)-6.619149282908163)<1e-8

out={
 "check":"J166_J126_SOLAR_TERM_AXIS_AND_QUADRATIC_REPLACEMENT",
 "frozen_j126_fraction":float(raw["fraction"]),
 "ogawa_1942_p94_fraction":float(OGAWA),
 "initial_difference_minutes":float(initial_gap),
 "winter_to_mean_days":float(mean-winter),
 "winter_to_lidong_days":float(lidong_offset),
 "mean_after_lidong_days":float(days_after_lidong),
 "actual_lidong_to_xiaoxue_days":float(lidong_to_xiaoxue),
 "actual_term_fraction":float(actual_term_fraction),
 "j126_uniform_term_position":float(uniform_position),
 "j126_solar_units":float(j126_solar_units),
 "actual_term_linear_units":float(linear_actual),
 "actual_term_quadratic_units":float(solar_quadratic),
 "whole_days_for_table2":whole_days,
 "fractional_day_interpolated_by_daily_rate":float(fractional_day),
 "time_axis_delta_minutes":float(time_axis_delta),
 "quadratic_formula_delta_minutes":float(quadratic_delta),
 "total_solar_delta_minutes":float(total_solar_delta),
 "solar_corrected_fraction":float(new_fraction),
 "corrected_margin_to_0_75_minutes":float((new_fraction-LIMIT)*1440),
 "remaining_difference_to_ogawa_minutes":float(residual),
 "lunar_phase_days":float(phase),
 "days_after_near_point":float(elapsed_lunar),
 "j126_ret_day9_day10":ret_local,
 "soma_ret_day9_day10":soma_ret_local,
 "j126_ret_day2_vs_soma":dict(j126=X.RET[1],soma=SOMA_RET[1],
                               affects_1018_segment=False),
 "original_53_day_lunar_method_implemented":False,
 "ogawa_1942_part_I_fully_read":False,
 "historical_1018_adoption_mechanism_proven":False,
 "j126_or_j127_source_modified":False,
 "remote_ci":"NOT_RUN"
}
if __name__=="__main__":
    print(json.dumps(out,ensure_ascii=False,indent=2))
