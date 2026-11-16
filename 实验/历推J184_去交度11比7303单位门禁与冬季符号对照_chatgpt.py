#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J184 source-typed regression: never add 去交度 to 去交分.
Replays frozen J181 *without modifying it*. Standard library for arithmetic;
the existing J181 optionally invokes pyswisseph for a separate modern check.
E1 conditional regression, not an 822 original-official reconstruction.
"""
from pathlib import Path
from fractions import Fraction as F
import contextlib
import io
import runpy

source = Path(__file__).with_name("历推J181_822宣明气差刻差与阳城食分初算_chatgpt.py")
if not source.is_file():
    raise SystemExit(f"Missing J181 original: {source}")
with contextlib.redirect_stdout(io.StringIO()):
    old = runpy.run_path(str(source))
d_fraction = old["D_without_11"]
node_fraction = old["node_distance"]
# '去交度乘数十一，除数七千三百三' in New Tang Annals; the
# resultant is a *degree* conversion, NOT a unit-preserving additive term.
node_angle_degrees = node_fraction * F(11, 7303)
final_angle_degrees = d_fraction * F(11, 7303)  # illustrative call site, OPEN
assert node_angle_degrees == old["node_correction"]
assert old["D_with_11"] == d_fraction + node_angle_degrees
mag_corrected = old["yin_magnitude"](d_fraction) / 15
mag_old_unit_error = old["yin_magnitude"](old["D_with_11"]) / 15
assert mag_corrected == old["mag0"] / 15
assert mag_old_unit_error == old["mag1"] / 15
assert mag_corrected - mag_old_unit_error == node_angle_degrees / (404 * 15)
assert abs(float(mag_corrected) - 0.910021286) < 1e-7
assert abs(float(mag_old_unit_error) - 0.909460476) < 1e-7

# Independent ke-rate transcribed 49.5 vs 94.5 sensitivity.
ke94 = old["ke_fixed"]
ke49 = ke94 * F(99, 189)
d49 = d_fraction - ke94 + ke49
mag49_corrected = old["yin_magnitude"](d49) / 15
assert abs(float(mag49_corrected) - 0.910250645) < 1e-7

# Synthetic only: one ancient ke after noon at Xiaohan, literal A=34/ke.
# For winter post-noon Yin branch: Tang ke+ / add-, Koryo ke+ / add+.
seasonal_grid = {"立冬":0, "小雪":17, "大雪":34, "冬至":51,
                 "小寒":34, "大寒":17, "立春":0}
assert seasonal_grid["冬至"] == 3*17
assert seasonal_grid["立春"] == 0
A = F(seasonal_grid["小寒"])*1
K = F(10)
base = F(3100)
tang_signed = base + K - A
koryo_signed = base + K + A
assert koryo_signed - tang_signed == 68
synthetic_magnitude_gap = (koryo_signed-tang_signed)/(404*15)
assert synthetic_magnitude_gap == F(68,6060)
# Source wording of Koryo 'ends at Daxue' follows winter solstice although
# Daxue precedes winter solstice: literal temporal direction contradicts.
solar_terms = ["立冬","小雪","大雪","冬至","小寒","大寒","立春"]
assert solar_terms.index("大雪") < solar_terms.index("冬至")

print("J181_old_wrong_magnitude", float(mag_old_unit_error))
print("J184_corrected_conditional_magnitude", float(mag_corrected))
print("node_fraction",float(node_fraction))
print("node_degree_conversion_only",float(node_angle_degrees))
print("candidate_final_degree_conversion_only",float(final_angle_degrees))
print("J184_corrected_49_5_branch",float(mag49_corrected))
print("synthetic_Tang_Yin_winter_D",float(tang_signed))
print("synthetic_Koryo_Yin_winter_D",float(koryo_signed))
print("synthetic_magnitude_gap_NOT_historical_eclipse",float(synthetic_magnitude_gap))
print("Source_edition_leaf_not_verified")
