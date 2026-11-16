#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J185: type and unit audit of frozen J181, E1 conditional arithmetic only.
Do not alter old J181/J184 scripts; this imports J181 and recomputes just
time->ancient ke and the literal ke-difference multiplication.
"""
from fractions import Fraction as F
from pathlib import Path
import contextlib
import io
import runpy

p = Path(__file__).with_name("历推J181_822宣明气差刻差与阳城食分初算_chatgpt.py")
with contextlib.redirect_stdout(io.StringIO()):
    j = runpy.run_path(str(p))

U, KE = 8400, 84
assert U == 100 * KE
night_half = j["night_half"]
daylight_ke = F(100) - (2*night_half+5)
halfday_ke = daylight_ke/2   # NOT daylight * 84 / 200
assert daylight_ke == j["daylight_100"]
fixed_new_moon = j["fixed_new_moon"]
end_rate = fixed_new_moon - F(U,2)
time_difference = halfday_ke / 147
time_correction = 2*end_rate*time_difference / KE
eclipse_small = fixed_new_moon + time_correction
noon_distance_ke = (eclipse_small-F(U,2))/KE  # NOT /100
assert 0 < noon_distance_ke < halfday_ke
minutes_from_ke = noon_distance_ke * F(144,10)
minutes_from_small = (eclipse_small - F(U,2))*F(1440,U)
assert minutes_from_ke == minutes_from_small

gas_fix = j["gas"]*(1-noon_distance_ke/halfday_ke)
ke_rate = j["ke_rate"]  # 94.5, textual value with small fraction
ke_fix_direct = ke_rate * noon_distance_ke  # textual multiply; NO /84 again
node = j["node_distance"]
d = node + gas_fix + ke_fix_direct
mag = j["yin_magnitude"](d) / 15
assert abs(float(halfday_ke)-28.18980417085506)<1e-11
assert abs(float(noon_distance_ke)-3.09094153643)<1e-9
assert abs(float(gas_fix)-925.9666006047)<1e-8
assert abs(float(ke_fix_direct)-292.0939751929)<1e-8
assert abs(float(d)-3474.3632371167)<1e-8
assert abs(float(mag)-0.862316297505)<1e-10

rate49=F(99,2)
d49=node+gas_fix+rate49*noon_distance_ke
mag49=j["yin_magnitude"](d49)/15
assert abs(float(mag49)-0.885268833667)<1e-10

# Regress: old values do not preserve same time-type when called ancient ke.
old_noon_distance = j["eclipse_delta"]
old_minutes_as_ke = old_noon_distance*F(144,10)
old_minutes_as_small = (j["eclipse_small"]-F(U,2))*F(1440,U)
assert old_minutes_as_ke != old_minutes_as_small

# Historical textual denominators cross-check; no historical transmission claim.
rates={"大衍":F(3040*11,2643),"五纪":F(1340*11,1165),
       "宣明":F(8400*11,7303)}
assert max(rates.values())-min(rates.values()) < F(1,10000)
for name,v in rates.items():
    print("go_cross_angle_normalized",name,float(v))
print("halfday_ke",float(halfday_ke))
print("sunrise_noon_time_difference_rate",float(time_difference))
print("eclipse_small",float(eclipse_small))
print("noon_distance_ke",float(noon_distance_ke))
print("noon_distance_modern_minutes",float(minutes_from_ke))
print("gas_difference_units",float(gas_fix))
print("ke_difference_94_5_literal_units",float(ke_fix_direct))
print("node_fraction_D",float(d))
print("corrected_conditional_magnitude",float(mag))
print("49_5_unverified_branch_magnitude",float(mag49))
print("former_J184_magnitude_INVALID_UNITS",float(j["mag0"]/15))
print("historic_original_leaf_not_read_E3_OPEN")
