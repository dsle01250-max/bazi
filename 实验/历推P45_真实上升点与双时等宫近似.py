#!/usr/bin/env python3
"""P45: geometric ascendant vs equal 30-degree-per-double-hour proxy.

Model:
- Sun's ecliptic longitude at geometric sunrise: 0/90/180/270 degrees.
- obliquity: 23.4393 degrees.
- ideal geometric horizon; no refraction, solar radius, terrain or parallax.
- local sidereal angle advances 15.041067 degrees per mean solar hour.
- sample latitudes: 0, 20, 40, 55 degrees.
- calculate eastern ecliptic/horizon intersection at sunrise + 0,2,...,12 hours.

This is a controlled geometry experiment, not a claim that the historical
Yusi Jing used this modern numerical algorithm. It tests whether its
equal-double-hour sign stepping could equal a true astronomical ascendant.
"""
from math import sin, cos, tan, asin, atan2, acos, radians, pi

EPS = radians(23.4393)
SIDEREAL_DEG_PER_HOUR = 15.041067
LATITUDES = (0, 20, 40, 55)
SEASONS = (
    ("vernal_equinox", 0),
    ("summer_solstice", 90),
    ("autumnal_equinox", 180),
    ("winter_solstice", 270),
)
HOURS = tuple(range(0, 13, 2))


def equatorial(lam_deg):
    lam = radians(lam_deg % 360)
    ra = atan2(sin(lam) * cos(EPS), cos(lam)) % (2*pi)
    dec = asin(sin(EPS) * sin(lam))
    return ra, dec


def rising_hour_angle(lam_deg, latitude):
    _, dec = equatorial(lam_deg)
    x = -tan(radians(latitude)) * tan(dec)
    if abs(x) > 1:
        raise ValueError("No geometric rise at this latitude/season")
    return -acos(max(-1.0, min(1.0, x)))


def signed_hour_angle(lst, ra):
    return (lst - ra + pi) % (2*pi) - pi


def altitude_sine(lam_deg, latitude, lst):
    ra, dec = equatorial(lam_deg)
    h = signed_hour_angle(lst, ra)
    p = radians(latitude)
    return sin(p)*sin(dec) + cos(p)*cos(dec)*cos(h)


def bisect(fn, lo, hi):
    flo, fhi = fn(lo), fn(hi)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo*fhi > 0:
        raise ValueError("Unbracketed root")
    for _ in range(60):
        mid = (lo+hi)/2
        fm = fn(mid)
        if abs(fm) < 1e-13:
            return mid
        if flo*fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo+hi)/2


def ascendant(sun_lon, latitude, elapsed_hours):
    """Eastern ecliptic/horizon intersection, degrees in [0,360)."""
    sun_ra, _ = equatorial(sun_lon)
    lst0 = sun_ra + rising_hour_angle(sun_lon, latitude)
    lst = lst0 + radians(SIDEREAL_DEG_PER_HOUR * elapsed_hours)
    step = 0.05
    roots = []
    x0 = 0.0
    f0 = altitude_sine(x0, latitude, lst)
    x = step
    while x <= 360.0 + 1e-9:
        xx = min(x, 360.0)
        f1 = altitude_sine(xx, latitude, lst)
        if f0 == 0 or f0*f1 < 0:
            root = x0 if f0 == 0 else bisect(
                lambda z: altitude_sine(z, latitude, lst), x0, xx
            )
            ra, _ = equatorial(root)
            if signed_hour_angle(lst, ra) < -1e-7:
                roots.append(root % 360)
        x0, f0 = xx, f1
        x += step
    if not roots:
        raise ValueError("No eastern ecliptic/horizon intersection")
    return roots[0]


def forward_arc(a, b):
    return (b-a) % 360


def calculate():
    rows = []
    for lat in LATITUDES:
        for season, sun_lon in SEASONS:
            vals = [ascendant(sun_lon, lat, h) for h in HOURS]
            arcs = [forward_arc(vals[i], vals[i+1]) for i in range(6)]
            max_error = max(abs(a-30.0) for a in arcs)
            rows.append((lat, season, vals, arcs, max_error))
    return rows


def self_test():
    # At geometric sunrise, the ecliptic ascendant equals the Sun's longitude.
    for lat in LATITUDES:
        for _, sun_lon in SEASONS:
            assert abs(forward_arc(sun_lon, ascendant(sun_lon, lat, 0))) < 1e-5
    rows = calculate()
    assert len(rows) == 16
    # The first 2-hour arc at 55N vernal equinox is strongly non-uniform.
    row = next(r for r in rows if r[0] == 55 and r[1] == "vernal_equinox")
    assert abs(row[3][0] - 65.7) < 0.2
    return rows


if __name__ == "__main__":
    rows = self_test()
    print("latitude,season,asc_sunrise,asc_plus_2h,2h_arcs_deg,max_abs_error_vs_30")
    for lat, season, vals, arcs, err in rows:
        v = ";".join(f"{x:.1f}" for x in vals)
        a = ";".join(f"{x:.1f}" for x in arcs)
        print(f'{lat},{season},"{v}","{a}",{err:.1f}')
