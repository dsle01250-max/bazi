#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D01-EQ01: audit P20 equatorial grid and timing-boundary robustness.
E1 synthetic computation only; no historical source or inheritance claim.
Requires: Python3 and pyswisseph 2.10.03. Run: python this_file.py
"""
import json
import math
import swisseph as swe

EPOCHS = (-1000, 0, 500, 1000, 1500, 2000, 2027, 2500)
QUADRANTS = (("q1", 1.0, 79.0), ("q2", 91.0, 172.0),
             ("q3", 181.0, 265.0), ("q4", 271.0, 355.0))
P20_A = 24.237324865858

def wrap180(x):
    return (x + 180) % 360 - 180

def solar(jd):
    return swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0] % 360

def root(year, target, approx):
    center = swe.julday(year, 1, 1, 0, swe.GREG_CAL) + approx
    grid = [center - 10 + i * 0.5 for i in range(41)]
    for lo, hi in zip(grid[:-1], grid[1:]):
        flo, fhi = wrap180(solar(lo)-target), wrap180(solar(hi)-target)
        if flo * fhi < 0:
            for _ in range(50):
                mid = (lo + hi) / 2
                fm = wrap180(solar(mid)-target)
                if flo * fm <= 0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            return (lo + hi) / 2
    raise RuntimeError(("root_not_bracketed", year, target))

def month_ordinal(sun_longitude):
    # Exactly the P20 jie-month convention.
    return int(((sun_longitude - 315) % 360) // 30) + 1

def target_sign(month, hour):
    # Equivalent to P20's 14-month-hour branch rule and Aries=戌
    # dictionary, including proper two-hour boundaries at odd hours.
    j = int(math.floor(((hour + 1) % 24) / 2))
    return (month + j - 6) % 12

def collect():
    centers, dense = [], []
    for year in EPOCHS:
        for q, target, approx in QUADRANTS:
            midnight = math.floor(root(year, target, approx) + 0.5) + 0.5
            for k in range(96):
                hour = k / 4.0
                jd = midnight + hour / 24.0
                lon = solar(jd)
                month = month_ordinal(lon)
                asc = swe.houses_ex(jd, 0.0, 0.0, hsys=b'P')[1][0] % 360
                row = (year, q, hour, month, lon, asc, target_sign(month, hour))
                dense.append(row)
                if k % 8 == 0:
                    centers.append(row)
    return centers, dense

def hits(rows, offset):
    return sum(int(((r[5]-offset) % 360) // 30) == r[6] for r in rows)

def run():
    centers, dense = collect()
    assert (len(centers), len(dense)) == (384, 3072)
    counts = {str(a): {"centers": hits(centers,a), "quarter_hour": hits(dense,a)}
              for a in (0,5,7,10,15,20,P20_A,26.9,27,30)}
    assert counts[str(P20_A)] == {"centers":384,"quarter_hour":2137}
    assert counts["15"] == {"centers":384,"quarter_hour":2907}
    phases = [((r[5]-P20_A)%360) -30*r[6] for r in centers]
    assert all(0 <= x < 30 for x in phases)
    # offset interval is (P20_A+max(phase)-30, P20_A+min(phase)]
    interval = [P20_A+max(phases)-30, P20_A+min(phases)]
    assert abs(interval[0]-6.9681796624)<0.001
    assert abs(interval[1]-26.9777356337)<0.001
    counterexample = [r for r in dense if r[0]==2027 and r[1]=="q1"
                      and r[2]==1.25][0]
    assert (counterexample[6],
            int(((counterexample[5]-P20_A)%360)//30)) == (9,8)
    report = {
        "experiment":"WBS-D01-EQ01",
        "evidence":"E1 synthetic computational falsification",
        "swisseph_version":swe.version,
        "ephemeris":"Moshier",
        "baseline":"P20 fixed tropical sample dates and equator / 0E",
        "center_n":384,"dense_quarter_hour_n":3072,
        "center_hits_by_offset":counts,
        "all_center_hit_offset_interval_open_left_closed_right_deg":interval,
        "equator_example_2027_03_22_0115":{
            "expected_sign_index":counterexample[6],
            "observed_fixed_offset_sign_index":int(((counterexample[5]-P20_A)%360)//30),
            "solar_tropical_deg":counterexample[4],
            "tropical_asc_deg":counterexample[5]},
        "limitations":[
            "Quarter-hour points are correlated within 32 synthetic dates.",
            "A 100-percent twelve-state hit is not a continuous geometric identity.",
            "Offset is a circular phase control, not historic ayanamsa evidence.",
            "Dates are proleptic Gregorian computational labels; model has mean-solar time, not guaranteed true-solar time.",
            "No E3 blind historical chart or E4/E5 historical transmission evidence."
        ]
    }
    return report

if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
