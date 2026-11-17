#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J192 verified locally with Swiss Ephemeris 2.10.03.
Historical time-gate sensitivity, NOT a blind historical eclipse validation.
Requires pyswisseph for geometry; no NASA network calls or fit parameters.
NASA 846 ΔT=2570.3 sec; sigma follows the NASA published model.
"""
from fractions import Fraction as F
import math

NASA_DELTA_T = 2570.3
SIGMA = 0.8 * ((846-1820)/100)**2
assert 75.8 < SIGMA < 76.0
assert F(26,1) + F(34,100) > F(13)+F(5091,8400)+F(3256,8400*10000)
# Last comparison is CONDITIONAL: Ming computed 交日 and Tang 入交定日
# have not yet been independently demonstrated to be the same data type.

try:
    import swisseph as swe
except ImportError:
    print("SKIP geometrical test: install pyswisseph; source check PASS")
    raise SystemExit(0)

LOC=(108.94,34.27,400.0)
START=swe.julday(846,12,1,0,swe.JUL_CAL)
DAY=swe.julday(846,12,22,0,swe.JUL_CAL)
def local_case(delta_t_seconds):
    swe.set_delta_t_userdef(delta_t_seconds/86400)
    try:
        flags, tret, attr = swe.sol_eclipse_when_loc(START,LOC)
        _, transit=swe.rise_trans(DAY-0.5,swe.SUN,swe.CALC_MTRANSIT,LOC)
        y,m,d,h=swe.revjul(tret[0],swe.JUL_CAL)
        assert (y,m,d)==(846,12,22)
        noon_minutes=(tret[0]-transit[0])*1440
        return noon_minutes,attr[0]
    finally:
        swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)

default_delta_t=swe.deltat(DAY)*86400
default_margin,default_mag=local_case(default_delta_t)
minus_margin,minus_mag=local_case(NASA_DELTA_T-SIGMA)
center_margin,center_mag=local_case(NASA_DELTA_T)
plus_margin,plus_mag=local_case(NASA_DELTA_T+SIGMA)
assert minus_margin>0 and center_margin<0 and plus_margin<0
assert abs(minus_margin-0.436)<0.5
assert abs(center_margin+1.568)<0.5
assert abs(plus_margin+3.571)<0.5
assert 0.80<center_mag<0.83
# Critical ΔT at which the event crosses true solar noon.
low,high=NASA_DELTA_T-2*SIGMA,NASA_DELTA_T
for _ in range(10):
    middle=(low+high)/2
    val,_=local_case(middle)
    if val>0:low=middle
    else:high=middle
critical=(low+high)/2
assert 2505<critical<2515
assert (NASA_DELTA_T-critical)/SIGMA<1

# Solar winter solstice near 846 Julian December 17.
solstice=swe.solcross_ut(270,swe.julday(846,12,10,0,swe.JUL_CAL))
assert swe.revjul(solstice,swe.JUL_CAL)[:3]==(846,12,17)
assert 4 < (DAY+F(1,2)-solstice) < 6

print("J192 historical selection and DeltaT sign gate PASS")
print("Swiss_version",swe.version)
print("NASA_sigma_seconds",round(SIGMA,6))
print("Swiss_automatic_DeltaT_seconds",round(default_delta_t,3))
print("at_swiss_default_min",round(default_margin,4))
print("at_NASA_minus_sigma_min",round(minus_margin,4))
print("at_NASA_center_min",round(center_margin,4))
print("at_NASA_plus_sigma_min",round(plus_margin,4))
print("DeltaT_noon_sign_flip_seconds",round(critical,3))
print("threshold_sigma_below_NASA",round((NASA_DELTA_T-critical)/SIGMA,3))
print("NASA_center_local_diameter_magnitude",round(center_mag,5))
print("seasonal_gate_winter_yes")
print("afternoon_gate_robust_no")
print("J185_822_sample_unchanged; Korean_edition_leaf_E3_OPEN")
