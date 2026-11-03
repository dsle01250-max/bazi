#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理62：同一天文输入下，两个不可逆离散接口的最低限度反证。

Only E1 geometry and a synthetic uniform lunar-cycle thought experiment.
This is NOT a historic ephemeris, not a real person's birth chart, and does
not validate astrology. Chinese lunar civil dates and actual tithi-at-sunrise
require additional calendrical rules, explicitly excluded here.
"""
from __future__ import annotations
from math import asin, atan2, cos, degrees, floor, pi, radians, sin

SYNODIC_MONTH_DAYS = 29.530588
EPSILON_DEG = 23.7
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SIGNS = ("白羊", "金牛", "双子", "巨蟹", "狮子", "处女",
         "天秤", "天蝎", "射手", "摩羯", "水瓶", "双鱼")

def synthetic_elongation(age_days: float) -> float:
    return (360 * age_days / SYNODIC_MONTH_DAYS) % 360

def instantaneous_tithi(age_days: float) -> int:
    return floor(synthetic_elongation(age_days) / 12) + 1

def uniform_lunar_civil_day(age_days: float) -> int:
    """Synthetic new moon at local civil midnight; this is NOT an ephemeris."""
    return floor(age_days) + 1

def ziwei_life_branch(lunar_month: int, hour_branch: str) -> str:
    """《紫微斗数全书》寅起正月；由月宫自子时逆行的命宫索引。
    Excludes intercalary-month convention: ordinary months only.
    """
    assert 1 <= lunar_month <= 12
    return BRANCHES[(2 + lunar_month - 1 - BRANCHES.index(hour_branch)) % 12]

def solar_ra_deg(tropical_longitude_deg: float, obliquity_deg: float) -> float:
    L = radians(tropical_longitude_deg)
    E = radians(obliquity_deg)
    return degrees(atan2(sin(L)*cos(E), cos(L))) % 360

def ascendant_longitude_deg(
    latitude_deg: float,
    solar_longitude_deg: float,
    local_apparent_solar_hour: float,
    obliquity_deg: float=EPSILON_DEG,
) -> float:
    """Eastern intersection of ecliptic and observer's true horizon.
    Solar RA gives local sidereal angle via apparent solar hour angle.
    Observer and Sun are in equatorial geocentric coordinates.
    """
    phi = radians(latitude_deg)
    epsilon = radians(obliquity_deg)
    theta = radians(
        solar_ra_deg(solar_longitude_deg, obliquity_deg)
        + 15.0 * (local_apparent_solar_hour - 12.0)
    )
    # Horizon equation A cos(lambda)+B sin(lambda)=0.
    A = cos(phi) * cos(theta)
    B = cos(phi) * cos(epsilon) * sin(theta) + sin(phi) * sin(epsilon)
    lam = atan2(-A, B)
    east_component = -sin(theta) * cos(lam) + cos(theta) * cos(epsilon) * sin(lam)
    if east_component < 0:
        lam += pi
    return degrees(lam) % 360

def main() -> None:
    print("EXPERIMENT A — mean synodic month, new moon at civil midnight")
    boundary=15*SYNODIC_MONTH_DAYS/30
    print("tithi15→16 boundary: lunar day 15 at local hour",
          round((boundary-14)*24,6))
    for hour in (18 + 10/60, 18 + 40/60):
        age=14 + hour/24
        lunar_day=uniform_lunar_civil_day(age)
        tithi=instantaneous_tithi(age)
        life=ziwei_life_branch(2, "酉")
        print(f"civil day={lunar_day}, clock={hour:.6f}, 酉时, "
              f"elongation={synthetic_elongation(age):.6f}°, "
              f"instant tithi={tithi}, sample Ziwei life palace={life}")
        assert lunar_day==15 and life=="午"
    assert instantaneous_tithi(14+(18+10/60)/24)==15
    assert instantaneous_tithi(14+(18+40/60)/24)==16
    # Common longitude zero-point change cancels in angular elongation.
    sun,moon,common_shift = 40.0,219.89821266003912,23.5
    delta_before=(moon-sun)%360
    delta_after=((moon-common_shift)-(sun-common_shift))%360
    assert abs(delta_before-delta_after)<1e-10

    print("\nEXPERIMENT B — tropical Sun 0°, apparent solar time 09:30")
    values=[]
    for lat in (0, 20, 35, 50, 60):
        value=ascendant_longitude_deg(lat,0,9.5)
        label=SIGNS[int(value//30)]
        print(f"latitude={lat:>2}°: ASC={value:9.5f}°, sign={label}")
        values.append(value)
    targets=(54.90764,62.60639,70.81943,84.35648,99.92184)
    assert all(abs(x-y)<0.0001 for x,y in zip(values,targets))
    assert [int(x//30) for x in values] == [1,2,2,2,3]
    assert ziwei_life_branch(2, "巳") == "戌"  # no latitude input
    print("\nPASS: E1 counterexamples only. E3/E4 historical attribution NOT established.")

if __name__=="__main__":
    main()
