#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reconstruct the Shuihudi Qin slip 日夕 table as a horizon-azimuth arc model.

No stellar coordinates are used. Solar ecliptic longitude is measured from
the equinox of date; hence no separate stellar-precession correction is added.
Obliquity is an explicit epoch parameter. This is a geometric reconstruction,
not proof that Qin compilers used this exact formula.
"""
from __future__ import annotations

import math

# The twelve monthly centers are anchored by the table's equinox/solstice
# pattern: month 2/8 at equinoxes, month 5/11 at solstices, then 30° steps.
SOLAR_LONGITUDE_CENTERS = (
    330.0, 0.0, 30.0, 60.0, 90.0, 120.0,
    150.0, 180.0, 210.0, 240.0, 270.0, 300.0,
)
OBSERVED_DAY_SIXTEENTHS = (7, 8, 9, 10, 11, 10, 9, 8, 7, 6, 5, 6)

def solar_declination(lambda_deg: float, obliquity_deg: float) -> float:
    """Geocentric Sun declination from ecliptic longitude of date."""
    lam = math.radians(lambda_deg)
    eps = math.radians(obliquity_deg)
    return math.degrees(math.asin(math.sin(eps) * math.sin(lam)))

def sunrise_azimuth(latitude_deg: float, declination_deg: float) -> float:
    """Geometric sunrise azimuth, degrees clockwise from north, 0..180."""
    phi = math.radians(latitude_deg)
    dec = math.radians(declination_deg)
    x = math.sin(dec) / math.cos(phi)
    if not -1.0 <= x <= 1.0:
        raise ValueError("Sun does not cross the geometric horizon at this latitude")
    return math.degrees(math.acos(x))

def horizon_day_arc(latitude_deg: float, declination_deg: float) -> float:
    """Azimuth sweep from sunrise to sunset along the visible southern horizon."""
    a = sunrise_azimuth(latitude_deg, declination_deg)
    return 360.0 - 2.0 * a

def horizon_arc_units(latitude_deg: float, obliquity_deg: float) -> list[float]:
    """Daylight horizon-azimuth sweep measured in 1/16 of a full 360° circle."""
    out = []
    for lam in SOLAR_LONGITUDE_CENTERS:
        dec = solar_declination(lam, obliquity_deg)
        out.append(horizon_day_arc(latitude_deg, dec) / 22.5)
    return out

def daylight_hours(latitude_deg: float, declination_deg: float) -> float:
    """Geometric daylight duration from hour angle; comparator, not horizon arc."""
    phi = math.radians(latitude_deg)
    dec = math.radians(declination_deg)
    x = -math.tan(phi) * math.tan(dec)
    x = max(-1.0, min(1.0, x))
    h0_deg = math.degrees(math.acos(x))
    return 2.0 * h0_deg / 15.0

def round_half_up(x: float) -> int:
    return math.floor(x + 0.5)

def main() -> None:
    latitude = 34.3  # approximate Qin central-region latitude; sensitivity is tested below
    obliquities = {
        "modern control": 23.4392911,
        "late-Warring-States approximation": 23.72,
    }
    for label, eps in obliquities.items():
        values = horizon_arc_units(latitude, eps)
        rounded = tuple(round_half_up(x) for x in values)
        print(label, "epsilon=", eps)
        print("month | lambda | day/16 raw | rounded | observed")
        for i, (lam, raw, obs) in enumerate(
            zip(SOLAR_LONGITUDE_CENTERS, values, OBSERVED_DAY_SIXTEENTHS), start=1
        ):
            print(f"{i:>2} | {lam:>6.1f} | {raw:>8.3f} | {round_half_up(raw):>2} | {obs:>2}")
        assert rounded == OBSERVED_DAY_SIXTEENTHS

    # Test the competing interpretation that 日/夕 are equal-duration time
    # portions of 24 hours. At the summer solstice this predicts ~9.54/16,
    # not the observed 11/16.
    eps = obliquities["late-Warring-States approximation"]
    summer_dec = solar_declination(90.0, eps)
    winter_dec = solar_declination(270.0, eps)
    summer_hours = daylight_hours(latitude, summer_dec)
    winter_hours = daylight_hours(latitude, winter_dec)
    print("temporal comparator: summer daylight / 24h * 16 =",
          round(summer_hours / 24.0 * 16.0, 3), "observed=11")
    print("temporal comparator: winter daylight / 24h * 16 =",
          round(winter_hours / 24.0 * 16.0, 3), "observed=5")

    # Parameter sensitivity: latitude interval in which all twelve rounded
    # horizon-arc values reproduce the published Qin sequence.
    valid = []
    for i in range(0, 6001):
        lat = i / 100.0
        try:
            values = horizon_arc_units(lat, eps)
        except ValueError:
            continue
        if tuple(round_half_up(x) for x in values) == OBSERVED_DAY_SIXTEENTHS:
            valid.append(lat)
    print("latitude interval for exact 12/12 rounded match:",
          min(valid), "to", max(valid), "degrees")

if __name__ == "__main__":
    main()
