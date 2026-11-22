#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P219 E1: conditional geometry vs a proposed uniform zodiac-hour projection.
Not evidence that Xing Yunlu used uniform rotation for every latitude.
Sun λ is sampled at tropical sign midpoints, H at apparent-solar-hour centers.
"""
import math
import json

EPS = math.radians(23.4392911)
LATITUDES = (0, 20, 40, 55)
SIGNS_PER_YEAR = 12
HOURS_PER_DAY = 12
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def mod360(x):
    return x % 360

def solar_right_ascension(sun_lambda):
    lam = math.radians(sun_lambda)
    return mod360(math.degrees(math.atan2(math.cos(EPS)*math.sin(lam),
                                          math.cos(lam))))

def ascendant(phi_deg, theta_deg):
    """Eastern ecliptic/horizon intersection; independent vector crosscheck done."""
    p, t = math.radians(phi_deg), math.radians(theta_deg)
    return mod360(math.degrees(math.atan2(
        math.cos(t),
        -(math.sin(t)*math.cos(EPS)+math.tan(p)*math.sin(EPS)))))

def zodiac_as_branch(lam):
    return (10-math.floor(mod360(lam)/30)) % 12

def proxy_model(general, hour):
    return (3+general-hour) % 12

def grid(latitude, phase_shift=0.0, mid_sign_degree=15.0):
    equal=0
    examples=[]
    for k in range(SIGNS_PER_YEAR):
        sun_lambda=(30*k+mid_sign_degree)%360
        sun_ra=solar_right_ascension(sun_lambda)
        general=zodiac_as_branch(sun_lambda)
        for hour in range(HOURS_PER_DAY):
            hour_angle=(hour-6)*30+phase_shift
            theta=sun_ra+hour_angle
            true_lambda=ascendant(latitude,theta)
            true_branch=zodiac_as_branch(true_lambda)
            model=proxy_model(general,hour)
            equal+=(true_branch==model)
            if model!=true_branch and len(examples)<2:
                examples.append({"sun_lambda":sun_lambda,"hour_index":hour,
                    "ascendant_lambda":round(true_lambda,5),
                    "uniform_branch":BRANCHES[model],
                    "real_branch":BRANCHES[true_branch]})
    return {"equal":equal,"total":144,"misfit":144-equal,"example":examples}

def run():
    base={str(lat):grid(lat) for lat in LATITUDES}
    shifted={str(lat):grid(lat,7.5) for lat in LATITUDES}
    negative={str(lat):grid(lat,-7.5) for lat in LATITUDES}
    assert [base[str(lat)]["equal"] for lat in LATITUDES]==[144,144,84,36]
    assert [shifted[str(lat)]["equal"] for lat in LATITUDES]==[144,116,82,48]
    assert [negative[str(lat)]["equal"] for lat in LATITUDES]==[144,116,82,48]
    # Independent horizon-vector formula cross-check: both roots and rising derivative
    for latitude in LATITUDES:
        p=math.radians(latitude)
        for theta_deg in (0,33,90,175,220,290):
            t=math.radians(theta_deg)
            A=math.cos(p)*math.cos(t)
            B=math.cos(p)*math.cos(EPS)*math.sin(t)+math.sin(p)*math.sin(EPS)
            candidate=mod360(math.degrees(math.atan2(-A,B)))
            cl=math.radians(candidate)
            rising=math.cos(p)*(-math.sin(t)*math.cos(cl)+
                                math.cos(t)*math.cos(EPS)*math.sin(cl))
            if rising < 0: candidate=(candidate+180)%360
            delta=(ascendant(latitude,theta_deg)-candidate+180)%360-180
            assert abs(delta)<1e-10
    return {"status":"PASS_E1_CONDITIONAL",
        "assumed_obliquity":23.4392911,
        "sun_positions":"12 centers: 15+30*k tropical degrees",
        "time_positions":"12 centers, H=午(6) at apparent solar noon",
        "latitudes":LATITUDES,
        "base":base,"phase_plus_7_5_degrees":shifted,
        "phase_minus_7_5_degrees":negative,
        "horizon_vector_crosscheck":"PASS_24_CASES",
        "historical_uniform_rule_attribution":"UNPROVEN",
        "historic_natal_chart":"NOT_OBTAINED",
        "historical_source_lineage_to_xing":"OPEN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
