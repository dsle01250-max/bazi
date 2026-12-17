"""Geometry-only reconstruction candidates for lunar-mansion systems.

Ecliptic sectors, stellar asterisms, equatorial RA zones and heliacal-rise
calendars remain separate mathematical objects.
"""
from __future__ import annotations

from decimal import Decimal, getcontext
from math import asin, atan2, cos, degrees, radians, sin, tan

getcontext().prec = 40
D = Decimal

TOTAL_ARCSEC = 360 * 60 * 60
# 4.4: Or 5591 f.3v visibly has نا (abjad 50+1). The line-end
# marks and coordinate role remain unresolved. Use 20s conditionally.
OR5591_ALSHARTAYN_LEGACY_ARCSEC = 12 * 3600 + 9 * 60 + 20
OR5591_ALSHARTAYN_WORKING_ARCSEC = 12 * 3600 + 51 * 60 + 20


def equal_sector_width_arcsec(count: int) -> Decimal:
    if count <= 0:
        raise ValueError("count must be positive")
    return D(TOTAL_ARCSEC) / D(count)


def equal_sector_index(longitude_deg: float, count: int = 28, origin_deg: float = 0.0) -> int:
    """Map longitude to a zero-based equal-sector index under a phase origin."""
    if count <= 0:
        raise ValueError("count must be positive")
    width = 360.0 / count
    return int(((longitude_deg - origin_deg) % 360.0) // width)


def equal_sector_label_index(
    longitude_deg: float,
    count: int = 28,
    origin_deg: float = 0.0,
    label_rotation: int = 0,
) -> int:
    """Apply a cyclic label permutation independently of sector geometry."""
    return (equal_sector_index(longitude_deg, count, origin_deg) + label_rotation) % count


def _half_units_27() -> list[int]:
    """Sewell, Indian Chronography, Table XXII, order from the first sector."""
    short = {2, 6, 9, 15, 18, 24}
    long = {4, 7, 12, 16, 21, 26}
    return [2 + (k in long) - (k in short) for k in range(1, 28)]


def garga_27_widths_arcsec() -> list[int]:
    """Ordered starts in Table XXII (not the grouped width histogram)."""
    return [24000 * h for h in _half_units_27()]


def brahma_siddhanta_28_widths_arcsec() -> list[int]:
    """Sewell Table XXII displayed widths, including Abhijit in slot 22.

    This reproduces the table's integer starts. It does not assign its
    particular rounding practice to all witnesses bearing this name.
    """
    mean = 47435
    residual = TOTAL_ARCSEC - 27 * mean
    widths = []
    twice_position = 0
    for i, h in enumerate(_half_units_27(), 1):
        start = twice_position // 2
        twice_position += mean * h
        widths.append(twice_position // 2 - start)
        if i == 21:
            widths.append(residual)
            twice_position += 2 * residual
    return widths


def legacy_flat_28_control_arcsec() -> list[int]:
    """Before 4.4: a closure-only control, not an ordered transcription."""
    return [47435] * 27 + [15255]


def albiruni_mod13_moon_gate(days_since_anchor: int, moon_state: str) -> bool:
    """Candidate reading of day-count/mod-13 plus the Moon-state gate."""
    return days_since_anchor % 13 == 0 and moon_state in {"opposition", "quadrature"}


def albiruni_28_heliacal_intervals_days() -> list[int]:
    """28 cyclic intervals: 27×13 days and one 14-day exception."""
    intervals = [13] * 28
    intervals[9] = 14
    return intervals


def _hms_to_degrees(hours: int, minutes: int, seconds: float) -> float:
    return 15.0 * (hours + minutes / 60.0 + seconds / 3600.0)


def _precess_j2000_to_epoch(ra_deg: float, dec_deg: float, year: float) -> tuple[float, float]:
    """Approximate IAU-1976 precession of a J2000 mean place to a Julian year."""
    t = (year - 2000.0) / 100.0
    zeta = (2306.2181 * t + 0.30188 * t * t + 0.017998 * t**3) / 3600.0
    z = (2306.2181 * t + 1.09468 * t * t + 0.018203 * t**3) / 3600.0
    theta = (2004.3109 * t - 0.42665 * t * t - 0.041833 * t**3) / 3600.0
    a = radians(ra_deg)
    d = radians(dec_deg)
    A = cos(d) * sin(a + radians(zeta))
    B = cos(radians(theta)) * cos(d) * cos(a + radians(zeta)) - sin(radians(theta)) * sin(d)
    C = sin(radians(theta)) * cos(d) * cos(a + radians(zeta)) + cos(radians(theta)) * sin(d)
    ra2 = (degrees(atan2(A, B)) + z) % 360.0
    dec2 = degrees(asin(C))
    return ra2, dec2


def _equatorial_to_ecliptic(ra_deg: float, dec_deg: float, year: float) -> tuple[float, float]:
    """Convert mean equatorial coordinates to the mean ecliptic of date."""
    t = (year - 2000.0) / 100.0
    eps = (23.0 + 26.0 / 60.0 + 21.448 / 3600.0
           + (-46.8150 * t - 0.00059 * t * t + 0.001813 * t**3) / 3600.0)
    a, d, e = map(radians, (ra_deg, dec_deg, eps))
    y = sin(a) * cos(e) + tan(d) * sin(e)
    x = cos(a)
    longitude = degrees(atan2(y, x)) % 360.0
    latitude = degrees(asin(sin(d) * cos(e) - cos(d) * sin(e) * sin(a)))
    return longitude, latitude


# SIMBAD J2000 ICRS positions and proper motions.
# pm_ra is mu_alpha*cos(dec), in mas/year; pm_dec is in mas/year.
# First-order exploratory reduction only; not a high-precision historical catalogue.
STAR_DATA = {
    "beta_ari": {
        "ra_deg": _hms_to_degrees(1, 54, 38.41099),
        "dec_deg": 20 + 48 / 60 + 28.9133 / 3600,
        "pm_ra_mas_y": 98.74,
        "pm_dec_mas_y": -110.41,
    },
    "gamma_ari": {
        "ra_deg": _hms_to_degrees(1, 53, 31.81479),
        "dec_deg": 19 + 17 / 60 + 37.8790 / 3600,
        "pm_ra_mas_y": 79.20,
        "pm_dec_mas_y": -97.63,
    },
}


def alshartayn_star_ecliptic_coordinates(star: str, year: float) -> tuple[float, float]:
    """Approximate ecliptic longitude/latitude of β or γ Ari at an epoch."""
    if star not in STAR_DATA:
        raise KeyError(star)
    item = STAR_DATA[star]
    dt = year - 2000.0
    dec = item["dec_deg"] + item["pm_dec_mas_y"] * dt / (1000.0 * 3600.0)
    ra = item["ra_deg"] + (
        item["pm_ra_mas_y"] * dt
        / (1000.0 * 3600.0 * cos(radians(item["dec_deg"])))
    )
    ra_date, dec_date = _precess_j2000_to_epoch(ra, dec, year)
    return _equatorial_to_ecliptic(ra_date, dec_date, year)


def alshartayn_pair_midpoint_longitude(year: float, method: str = "arithmetic") -> float:
    """Approximate center longitude for β/γ Ari."""
    beta_lon, beta_lat = alshartayn_star_ecliptic_coordinates("beta_ari", year)
    gamma_lon, gamma_lat = alshartayn_star_ecliptic_coordinates("gamma_ari", year)
    if method == "arithmetic":
        return (beta_lon + gamma_lon) / 2.0
    if method == "vector":
        vectors = []
        for lon, lat in ((beta_lon, beta_lat), (gamma_lon, gamma_lat)):
            l, b = radians(lon), radians(lat)
            vectors.append((cos(b) * cos(l), cos(b) * sin(l), sin(b)))
        x = sum(v[0] for v in vectors)
        y = sum(v[1] for v in vectors)
        return degrees(atan2(y, x)) % 360.0
    raise ValueError("method must be 'arithmetic' or 'vector'")
