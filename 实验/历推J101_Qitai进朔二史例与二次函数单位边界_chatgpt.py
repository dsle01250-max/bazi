#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J101 arithmetic checks. Stdlib only; historical table transcription
Suga & Isahaya 2019 p15–16, math Isahaya 2013 p205,
Takesako 2020 p8. NOT a full re-computation of 7 source manuscripts.
"""
from fractions import Fraction as Q
from math import floor
import json

def F(n):
    n %= 248
    return n*(124-n) if n<124 else -(n-124)*(248-n)

def dayfrac_tenth_funk(n):
    return Q(n,100000)

def check(true_new_moon_tenths, principal_term_tenths):
    t=dayfrac_tenth_funk(true_new_moon_tenths)
    q=dayfrac_tenth_funk(principal_term_tenths)
    # Formula B: the calendar month's civil midnight.
    civil_start=floor(t+Q(1,4))
    return {"new_moon_fraction":float(t),
            "principal_term_fraction":float(q),
            "civil_start_day":civil_start,
            "instant_event_term_in_new_month":q>=t,
            "civil_month_term_in_new_month":q>=civil_start,
            "term_minus_conjunction_hours":float((q-t)*24)}
def run():
    assert all(F((n+124)%248)==-F(n) for n in range(248))
    assert [F(n) for n in (9,133,62,186)]==[1035,-1035,3844,-3844]
    qitai_time=Q(3844,10000)
    japan_angle=Q(3844,700)
    mean_speed=Q(1337,100)
    naive=qitai_time*mean_speed
    difference=japan_angle-naive
    assert (qitai_time, naive, difference)==(
        Q(961,2500),Q(1284857,250000),Q(616001,1750000))
    assert japan_angle/qitai_time==Q(100,7)
    # Source data: 4045.8,907.5,8510.8,9617.8 funks.
    c1208=check(40458,9075)
    c1238=check(85108,96178)
    assert (c1208["civil_start_day"],
            c1208["instant_event_term_in_new_month"],
            c1208["civil_month_term_in_new_month"])==(0,False,True)
    assert (c1238["civil_start_day"],
            c1238["instant_event_term_in_new_month"],
            c1238["civil_month_term_in_new_month"])==(1,True,False)
    return {"status":"E1_ARITHMETIC_PASS",
            "Qitai_lunar_time_max_days":float(qitai_time),
            "Japan_lunar_angular_max_old_deg":float(japan_angle),
            "naive_time_times_mean_moon_speed_old_deg":float(naive),
            "naive_conversion_residual_old_deg":float(difference),
            "relative_residual":float(difference/naive),
            "speed_needed_for_identity_old_deg_per_day":float(japan_angle/qitai_time),
            "reference_mean_moon_speed_old_deg_per_day":float(mean_speed),
            "apogee_perigee_half_cycle_sign_reversal_248_of_248":True,
            "P4071_conditional_n9_vs_n133":[F(9),F(133)],
            "1208_Hijri604":c1208,
            "1238_Hijri635":c1238,
            "paper_transcribed_manuscript_leap_months":{"1208_Hijri604":11,"1238_Hijri635":10},
            "paper_transcribed_instant_model_leap_months":{"1208_Hijri604":12,"1238_Hijri635":9},
            "full_historical_year_not_independently_recomputed":True,
            "P4071_fan_day_operator_unproven":True}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
