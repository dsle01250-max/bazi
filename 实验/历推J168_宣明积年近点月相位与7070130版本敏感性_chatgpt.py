#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J168: exact audit of Xuanming accumulated-year anomalistic phase.

Primary algorithm witness: Goryeosa 50, 推天正经朔入历.
Constants: Xin Tang Shu 30A / Xuanming.
Fujii (2000) reconstructs residues a,b,c,d but explicitly notes c,d
are not printed in the Xin Tang Shu text and first computes them assuming
N=7,070,138. This is an exact arithmetic audit, not an independent
historical observation of the apogee epoch.
"""
from fractions import Fraction as F
import json

T = 8400
A = 3068055
S = 248057
R = 91371
P_UNITS = F(23145819, 100)
P = P_UNITS / T
M = F(S, T)
HALF = P / 2

def audit_origin(N):
    a = (N * A) % 504000
    b = (N * A) % S
    c = (N * A * 100) % 23145819
    d = (N * A * 10000) % 2285826512
    run = ((N % S) * R) % S
    assert run == b
    phase822 = ((F(N * A - run) % P_UNITS) / T) % P
    phase_from_c = (F(c, 100) - b) / T
    assert phase822 == phase_from_c

    n1018 = N + (1018 - 822)
    run1018 = ((n1018 % S) * R) % S
    phase1018 = (
        (F(n1018 * A - run1018) % P_UNITS) / T
        + 12 * (M - P)
    ) % P
    elapsed_after_midpoint = phase1018 - HALF
    branch = "退" if phase1018 > HALF else "进"
    table_day_1based = int(elapsed_after_midpoint) + 1
    return {
        "N": N, "a_mod_504000": a, "b_mod_248057": b,
        "c_mod_23145819_x100": c, "d_mod_2285826512_x10000": d,
        "run822_equals_b": run == b,
        "phase822_days_after_apogee": float(phase822),
        "phase822_exact": str(phase822),
        "phase822_from_c_minus_b_exact": str(phase_from_c),
        "phase1018_k12_days_after_apogee": float(phase1018),
        "phase1018_exact": str(phase1018),
        "half_period_days": float(HALF),
        "phase1018_days_after_midpoint": float(elapsed_after_midpoint),
        "phase1018_branch": branch,
        "phase1018_lunar_table_day_1based": table_day_1based,
    }

N_TANG = 7070138
N_KORYO_TEXT = 7070130
tang = audit_origin(N_TANG)
koryo = audit_origin(N_KORYO_TEXT)
phase_delta = F(tang["phase822_exact"]) - F(koryo["phase822_exact"])
phase_delta_deg = phase_delta / P * 360

assert tang["a_mod_504000"] == 409590
assert tang["b_mod_248057"] == 160264
assert tang["c_mod_23145819_x100"] == 18873801
assert tang["d_mod_2285826512_x10000"] == 593769872
assert tang["phase822_exact"] == "2847401/840000"
assert abs(tang["phase822_days_after_apogee"] - 3.389763095238095) < 1e-12
assert abs(tang["phase1018_k12_days_after_apogee"] - 22.553584523809523) < 1e-12
assert abs(tang["phase1018_days_after_midpoint"] - 8.776311309523809) < 1e-12
assert tang["phase1018_lunar_table_day_1based"] == 9

assert koryo["a_mod_504000"] == 57150
assert koryo["b_mod_248057"] == 173467
assert koryo["c_mod_23145819_x100"] == 17886615
assert koryo["d_mod_2285826512_x10000"] == 2018633168
assert abs(koryo["phase822_days_after_apogee"] - 0.6427559523809524) < 1e-12
assert abs(koryo["phase1018_k12_days_after_apogee"] - 19.80657738095238) < 1e-12
assert abs(koryo["phase1018_days_after_midpoint"] - 6.029304166666667) < 1e-12
assert koryo["phase1018_lunar_table_day_1based"] == 7

assert abs(float(phase_delta) - 2.747007142857143) < 1e-12
assert abs(float(phase_delta_deg) - 35.88963345820686) < 1e-10
assert tang["phase1018_branch"] == koryo["phase1018_branch"] == "退"

out = {
    "test": "J168_XUANMING_ORIGIN_822_ANOMALISTIC_PHASE_AUDIT",
    "period_days": float(P),
    "mean_lunation_days": float(M),
    "N_7070138_Tang_reading": tang,
    "N_7070130_Goryeosa_main_text_reading": koryo,
    "phase_difference_days_7070138_minus_7070130": float(phase_delta),
    "phase_difference_degrees": float(phase_delta_deg),
    "phase_bias_parameter": 0,
    "Goryeosa_formula_matches_shared_accumulator": True,
    "phase_zero_is_at_ideal_upper_epoch_not_year_822": True,
    "Fujii_c_d_not_independent_XinTang_primary_values": True,
    "independent_observed_822_apogee_confirmed": False,
    "independent_ephemeris_validation_run": False,
    "historical_meridian_and_day_boundary_resolved": False,
    "full_53_day_lunar_algorithm_reproduced": False,
    "J167_1018_residuals_are_conditional_on_N_7070138": True,
    "remote_CI": "NOT_RUN",
}
if __name__ == "__main__":
    print(json.dumps(out, ensure_ascii=False, indent=2))
