#!/usr/bin/env python3
# coding: utf-8
"""J175: exact 821 Xuanming table interpolation; NOT a completed '53' long method.
Standard-library Fraction for historical arithmetic; Swiss Ephemeris optional
for astronomical eclipse geometry independent of the historical corrections.
"""
from fractions import Fraction as F
import math

U, A, M, R = 8400, 3068055, 248057, 91371
N = 7070138
W = F(23145819, 100)
leap = (N % M) * R % M
phase = ((N*A - leap) % W) / U
x = phase - 3
assert leap == 160264 and phase == F(2847401,840000)
assert 0 < x < 1

S3,S4,S5,S6 = map(F, [1556,2162,2633,2970])
rate_prev,rate_curr,rate_next = S4-S3,S5-S4,S6-S5
assert (rate_prev,rate_curr,rate_next) == (606,471,337)

linear = S4 + rate_curr*x
through_rate = (rate_curr + rate_next)/2
rate_gap = rate_curr - rate_next
assert through_rate == 404 and rate_gap == 134
# Source's "前多" first-stage: [rate_gap*(1-x)+rate_gap]/2 added to through_rate.
effective_first_rate = through_rate + (rate_gap*(1-x)+rate_gap)/2
first_hour_rate = x*effective_first_rate
stage1 = S4 + first_hour_rate

forward_quadratic = S4 + x*(3*rate_curr-rate_next)/2 - x*x*(rate_curr-rate_next)/2
backward_quadratic = S4 + (rate_prev+rate_curr)/2*x + (rate_curr-rate_prev)/2*x*x
local_rate_integral = S4 + rate_curr*x +(rate_next-rate_curr)/2*x*x
assert stage1 == forward_quadratic
assert abs(float(stage1)-2361.5142221206534) < 1e-10

mean_fraction_units = F(5726)
threshold_units = F(6300)
solar_bound = F(1526)  # CONDITIONAL: printed solar table amplitude, not full proof of daily correction bound
models = {
  "normal_simple_historical":linear,
  "long_method_first_stage_NOT_final":stage1,
  "backward_quadratic_diagnostic":backward_quadratic,
  "local_rate_integral_stress_test_NOT_historical":local_rate_integral
}
for name, corrected_lunar in models.items():
    worst = mean_fraction_units + corrected_lunar - solar_bound
    assert worst > threshold_units
    assert mean_fraction_units + corrected_lunar + solar_bound < 2*U
    margin_minutes = (worst-threshold_units)/U*1440
    print(name, "moon_units",round(float(corrected_lunar),9),
          "mean_plus_moon",round(float((mean_fraction_units+corrected_lunar)/U),9),
          "conditional_worst_margin_min",round(float(margin_minutes),6))
print("anomalistic_period_days",float(W/U))
print("first_stage_extra_units_over_simple",float(stage1-linear))
print("full_second_stage/old_cutoff/ancient_eclipse_prediction: OPEN")

try:
    import swisseph as swe
except ImportError:
    print("Optional eclipse geometry: pyswisseph not installed")
else:
    flags=swe.FLG_MOSEPH
    def delta(jd):
        sl=swe.calc(jd,swe.SUN,flags)[0][0]
        ml=swe.calc(jd,swe.MOON,flags)[0][0]
        return (ml-sl+180)%360-180
    a=swe.julday(821,11,27,0,swe.JUL_CAL)
    b=swe.julday(821,12,2,0,swe.JUL_CAL)
    assert delta(a)<0<delta(b), (delta(a),delta(b))
    for _ in range(58):
        mid=(a+b)/2
        if delta(mid)<0: a=mid
        else: b=mid
    tt=(a+b)/2
    sun=swe.calc(tt,swe.SUN,flags)[0]
    moon=swe.calc(tt,swe.MOON,flags)[0]
    AU_KM=149597870.7
    sun_rad=math.degrees(math.asin(696000/(sun[2]*AU_KM)))
    moon_rad=math.degrees(math.asin(1737.4/(moon[2]*AU_KM)))
    beta=abs(moon[1])
    assert beta>sun_rad+moon_rad+1.0
    print("syzygy_TT_Julian",swe.revjul(tt,swe.JUL_CAL))
    print("moon_ecliptic_latitude_deg",round(beta,9),
          "disc_radii_sum_deg",round(sun_rad+moon_rad,9),
          "latitude_gap_deg",round(beta-sun_rad-moon_rad,9))
