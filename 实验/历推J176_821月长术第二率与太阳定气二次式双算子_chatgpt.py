#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J176: 821 Xuanming conditional long lunar second stage + solar Eq(3).
Reproducible E1/E2 diagnostic. NOT a full authenticated historical algorithm.
Uses exact rational math, explicitly distinguishes ordinary simplified rule,
literal long-method candidate, and modern Li/Zhang 1996 solar Eq(3).
"""
from fractions import Fraction as F
from itertools import product
from math import floor

U=8400
N=7070138
A=3068055
M=248057
R=91371
W=F(23145819,100)
leap=(N%M)*R%M
phase=((F(N*A)-leap)%W)/U
r=(phase-3)*U
assert phase==F(2847401,840000) and r==F(327401,100)

base=F(2162)
rate0=F(471)
rate1=F(337)
through=(rate0+rate1)/2
diff=rate0-rate1
assert (through,diff)==(404,134)
initial_rate=through+(diff*(U-r)/U+diff)/2
q=initial_rate*r/U
r2=r+q/2                    # conditional 朒 / 应益 sign interpretation
second_rate=through+diff*(U-r2)/U
second_delta=q*second_rate/U
moon_long=base+q+second_delta
moon_simple=base+rate0*r/U
assert abs(float(q)-199.51422212065336)<1e-9
assert abs(float(second_delta)-11.500103838197434)<1e-9
assert abs(float(moon_long)-2373.014325958851)<1e-9

def interval(d,m,s):
    return F(d)+F(m,8400)+F(s,8*8400)
# 21 winter-solstice-to-Li-Dong intervals plus Li-Dong-to-Xiao-Xue.
intervals=[
(14,4235,5),(14,5235,5),(14,6235,5),(14,7235,5),
(15,35,5),(15,1235,5),(15,2435,5),(15,3635,5),
(15,4835,5),(15,5835,5),(15,6835,5),(15,7835,5),
(15,7835,5),(15,6835,5),(15,5835,5),(15,4835,5),
(15,3635,5),(15,2435,5),(15,1235,5),(15,35,5),
(14,7235,5),(14,6235,5)]
xiaoxue=sum((interval(*item) for item in intervals),F(0))
l1=interval(14,5235,5)
l2=interval(14,4235,5)
t_year=F(A,U)-(F(19)+(F(6390)-F(5726))/U)
t=t_year-xiaoxue
assert 0<t<l1
delta1=F(374)
delta2=F(449)
solar=F(-823)+t*delta1/l1+t*(delta1/l1-delta2/l2)*(l1-t)/(l1+l2)
solar_linear=F(-823)+t*delta1/l1
assert abs(float(solar)+574.4957734513143)<1e-10

mean=F(5726)
limit=F(3,4)
f_simple=(mean+solar+moon_simple)/U
f_long=(mean+solar+moon_long)/U
assert limit<f_simple<f_long<1
assert abs(float(f_simple)-0.8925098386197415)<1e-12
assert abs(float(f_long)-0.8957760181556591)<1e-12

# Sensitivity test only: 32 binary floor/no-floor switches at five spots.
# Not a historical proof of exact truncation sequence.
def quantized_long(mask):
    a=through+(diff*(U-r)/U+diff)/2
    if mask[0]:a=floor(a)
    q0=a*r/U
    if mask[1]:q0=floor(q0)
    h=q0/2
    if mask[2]:h=floor(h)
    rr=r+h
    b=through+diff*(U-rr)/U
    if mask[3]:b=floor(b)
    c=q0*b/U
    if mask[4]:c=floor(c)
    return base+q0+c
values=[quantized_long(mask) for mask in product((False,True),repeat=5)]
fmin=(mean+solar+min(values))/U
fmax=(mean+solar+max(values))/U
assert fmin>limit and fmax<1

for name,moon,f in [("simple",moon_simple,f_simple),
                    ("long_textual_candidate",moon_long,f_long)]:
    print(name,"moon_day_units",float(moon),
          "solar_day_units",float(solar),
          "fraction",float(f),
          "clock_hours",float(24*f),
          "minutes_above_18h",float(1440*(f-limit)),
          "predicted_civil_first_day_Julian","821-11-29 甲午",
          "assuming_no_ancient_eclipse_exception")
print("phase_days",float(phase),"r_units",float(r),"Q",float(q))
print("second_rate",float(second_rate),"second_delta",float(second_delta))
print("solar_xiaoxue_elapsed_days",float(t),"solar_linear",float(solar_linear))
print("quantization_stress_f_range",float(fmin),float(fmax))
print("ANCIENT_LONG_RULE_TEXT_AND_REAL_DAILY_SOLAR_DISCRETE_ECLIPSE: OPEN")
