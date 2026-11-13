#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J100: rigorous integer and dimensional controls, no historical
source-code claim. Pure stdlib; manuscript attestation is documented in
J100 evidence ledger. E1 result is arithmetical, not an independent
ancient astronomical forward prediction or a verified diffusion route.
"""
from fractions import Fraction
from math import isclose
import json
DAY_A, DAY_B = 22073, 15873
LIMITS, LIMITS_PER_DAY = 248, 9
ANOMALISTIC_REAL = 27.554551
ANOMALISTIC_QITAI_PRECISE = 27.5546
OLD_CIRCLE = Fraction(1461, 4)  # 365.25 ancient degrees

def base_parabola(n):
    n %= LIMITS
    return n*(124-n) if n < 124 else -(n-124)*(248-n)

def run():
    assert DAY_A-DAY_B == 6200
    assert divmod(DAY_A, LIMITS)==(89,1)
    assert divmod(DAY_B, LIMITS)==(64,1)
    assert (DAY_A-DAY_B)==25*LIMITS==225*Fraction(LIMITS,LIMITS_PER_DAY)
    phase_a=(LIMITS_PER_DAY*DAY_A)%LIMITS
    phase_b=(LIMITS_PER_DAY*DAY_B)%LIMITS
    assert phase_a==phase_b==9  # only if both inputs measured from same zero
    raw=base_parabola(phase_a)
    assert raw==1035
    conditional_japan_angle=Fraction(raw,700)
    assert conditional_japan_angle==Fraction(207,140)
    assert base_parabola(62)==3844
    assert base_parabola(186)==-3844
    raw_max=3844
    qitai_max_days=Fraction(raw_max,10000)
    japan_max_old_degrees=Fraction(raw_max,700)
    assert qitai_max_days==Fraction(961,2500)
    assert japan_max_old_degrees==Fraction(961,175)
    # Same integer polynomial, NON-identical output dimensions.
    assert qitai_max_days!=japan_max_old_degrees
    # A shared anomalistic argument does not give identical mean longitude.
    mean_moon_old_deg_per_day=Fraction(1337,100)  # illustrative, 1497 rounded
    mean_longitude_shift=((DAY_A-DAY_B)*mean_moon_old_deg_per_day)%OLD_CIRCLE
    assert mean_longitude_shift==Fraction(695,2)  # 347.5, not zero
    # Alternative nearby arbitrary moduli should not be silently optimized.
    controls={m:(DAY_A%m,DAY_B%m) for m in (200,247,248,249,310)}
    assert controls=={200:(73,73),247:(90,65),248:(1,1),249:(161,186),310:(63,63)}
    eligible=[m for m in range(200,321) if (DAY_A-DAY_B)%m==0]
    assert eligible==[200,248,310]
    physical_drift_days=6200-225*ANOMALISTIC_REAL
    qitai_drift_days=6200-225*ANOMALISTIC_QITAI_PRECISE
    assert isclose(physical_drift_days,0.226025,abs_tol=1e-9)
    assert isclose(qitai_drift_days,0.215,abs_tol=1e-9)
    phase_drift_degrees=360*physical_drift_days/float(Fraction(LIMITS,LIMITS_PER_DAY))
    assert 2.9 < phase_drift_degrees < 3.0
    return {
        "E1_arithmetic":"PASS",
        "original_counts":[DAY_A,DAY_B],
        "divmod_248":[list(divmod(DAY_A,248)),list(divmod(DAY_B,248))],
        "difference_days":DAY_A-DAY_B,
        "equals_25_times_248":True,
        "equals_225_times_248_over_9":True,
        "conditional_day_to_argument_residue":[phase_a,phase_b],
        "conditional_Japanese_E9_old_degrees":float(conditional_japan_angle),
        "max_raw_parabolic_integer":raw_max,
        "Qitai_max_correction_days_if_10000_funks_per_day":float(qitai_max_days),
        "Japan_max_correction_old_degrees":float(japan_max_old_degrees),
        "dimension_match":False,
        "other_equal_modulus_controls":controls,
        "candidate_moduli_200_to_320":eligible,
        "illustrative_mean_lunar_longitude_delta_old_deg":float(mean_longitude_shift),
        "225_cycles_modern_physical_drift_days":round(physical_drift_days,9),
        "225_cycles_precise_Qitai_drift_days":round(qitai_drift_days,9),
        "anomalistic_drift_deg_approx":round(phase_drift_degrees,6),
        "unverified_P4071_248_operator":True,
        "unverified_absolute_lunar_longitude":True,
        "not_seven_independent_witnesses":True
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
