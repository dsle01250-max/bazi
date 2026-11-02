#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
657 Jiuzhi / 660 Futian independent Moshier diagnostic.

This is NOT a DE431/DE441 run. It uses Swiss Ephemeris' built-in Moshier
analytical ephemeris (based on JPL DE404), with explicit Espenak-Meeus
Delta-T conversion. All event roots are solved in TT/JDE first; UT1 and
local solar clock readings are derived afterward.

Locations are working longitude assumptions:
  Alexandria: 29°55'E
  Chang'an/Xi'an: 108°56'E

Local mean solar time = UT1 + longitude.
Local apparent solar time = local mean solar time + equation of time.
"""
from __future__ import annotations
import json
import math
import swisseph as swe

FLAGS = swe.FLG_MOSEPH | swe.FLG_SPEED
ALEXANDRIA_LON = 29 + 55/60
CHANGAN_LON = 108 + 56/60

def wrap180(x: float) -> float:
    return (x + 180.0) % 360.0 - 180.0

def bisect_root(fn, lo: float, hi: float, iterations: int = 100) -> float:
    flo, fhi = fn(lo), fn(hi)
    if flo * fhi >= 0:
        raise ValueError(f"root not bracketed: {flo}, {fhi}")
    for _ in range(iterations):
        mid = (lo + hi) / 2
        fm = fn(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2

def lon_tt(jd_tt: float, body: int) -> float:
    xx, _ = swe.calc(jd_tt, body, FLAGS)
    return xx[0]

def meeus_sun_mean_longitude(jd: float) -> float:
    T = (jd - 2451545.0) / 36525.0
    return (280.46645 + 36000.76983*T + 0.0003032*T*T) % 360.0

def meeus_moon_mean_longitude(jd: float) -> float:
    T = (jd - 2451545.0) / 36525.0
    return (218.3164477 + 481267.88123421*T - 0.0015786*T*T
            + T**3/538841 - T**4/65194000) % 360.0

def meeus_mean_conjunction_657() -> float:
    start = 1961105.5
    return bisect_root(
        lambda jd: wrap180(meeus_moon_mean_longitude(jd) -
                          meeus_sun_mean_longitude(jd)),
        start, start + 1.0
    )

def delta_t_em_500_1600(year: int, month: int) -> tuple[float, float]:
    y = year + (month - 0.5) / 12.0
    u = (y - 1000.0) / 100.0
    dt = (1574.2 - 556.01*u + 71.23472*u**2 + 0.319781*u**3
          - 0.8503463*u**4 - 0.005050998*u**5 + 0.0083572073*u**6)
    sigma = 0.8 * ((y - 1820.0) / 100.0)**2
    return dt, sigma

def equation_of_time_seconds(jd_tt: float) -> float:
    T = (jd_tt - 2451545.0) / 36525.0
    L0 = (280.46646 + 36000.76983*T + 0.0003032*T*T) % 360.0
    sun_eq, _ = swe.calc(jd_tt, swe.SUN, FLAGS | swe.FLG_EQUATORIAL)
    nut, _ = swe.calc(jd_tt, swe.ECL_NUT, FLAGS)
    alpha = sun_eq[0]
    eps_true = nut[1]
    dpsi = nut[2]
    eot_deg = L0 - 0.0057183 - alpha + dpsi*math.cos(math.radians(eps_true))
    eot_deg = wrap180(eot_deg)
    return eot_deg * 240.0

def fmt_clock(seconds: float) -> str:
    day = math.floor(seconds / 86400.0)
    rem = seconds - day*86400.0
    h = int(rem // 3600)
    m = int((rem % 3600) // 60)
    s = rem - h*3600 - m*60
    prefix = "D+1 " if day == 1 else ("D-1 " if day == -1 else "")
    return f"{prefix}{h:02d}:{m:02d}:{s:05.2f}"

def event_record(name: str, jd_tt: float, jd_midnight: float,
                 year: int, month: int, longitude: float | None = None) -> dict:
    dt, sigma = delta_t_em_500_1600(year, month)
    tt_sec = (jd_tt - jd_midnight) * 86400.0
    ut1_sec = tt_sec - dt
    out = {
        "name": name, "JD_TT": jd_tt, "TT": fmt_clock(tt_sec),
        "DeltaT_s": dt, "DeltaT_sigma_s": sigma, "UT1": fmt_clock(ut1_sec),
    }
    if longitude is not None:
        lmt = ut1_sec + longitude*240.0
        eot = equation_of_time_seconds(jd_tt)
        out.update({
            "longitude_deg_E": longitude, "LMT": fmt_clock(lmt),
            "equation_of_time_s": eot,
            "local_apparent_solar_time": fmt_clock(lmt + eot),
        })
    return out

def run() -> dict:
    jz_midnight = 1961105.5
    mean_jde = meeus_mean_conjunction_657()
    true_jde = bisect_root(
        lambda jd: wrap180(lon_tt(jd, swe.MOON) - lon_tt(jd, swe.SUN)),
        jz_midnight + 0.85, jz_midnight + 1.0
    )
    jz_mean = event_record("657 Meeus mean-longitude conjunction (JDE/TT assumption)",
                           mean_jde, jz_midnight, 657, 3, ALEXANDRIA_LON)
    jz_true_alex = event_record("657 Moshier true geocentric conjunction",
                                true_jde, jz_midnight, 657, 3, ALEXANDRIA_LON)
    jz_true_changan = event_record("657 Moshier true conjunction at Chang'an",
                                   true_jde, jz_midnight, 657, 3, CHANGAN_LON)

    ft_midnight = 1962168.5
    rain_jde = bisect_root(
        lambda jd: wrap180(lon_tt(jd, swe.SUN) - 330.0),
        ft_midnight + 0.2, ft_midnight + 0.4
    )
    conj_jde = bisect_root(
        lambda jd: wrap180(lon_tt(jd, swe.MOON) - lon_tt(jd, swe.SUN)),
        ft_midnight + 0.4, ft_midnight + 0.8
    )
    rain = event_record("660 Yushui: geocentric apparent Sun longitude 330 deg",
                        rain_jde, ft_midnight, 660, 2, CHANGAN_LON)
    conjunction = event_record("660 true geocentric apparent conjunction",
                               conj_jde, ft_midnight, 660, 2, CHANGAN_LON)
    gap_660 = (conj_jde - rain_jde)*86400.0
    gap_657 = (true_jde - mean_jde)*86400.0
    result = {
        "engine": {
            "name": "Swiss Ephemeris built-in Moshier", "version": swe.version,
            "flags": "FLG_MOSEPH | FLG_SPEED",
            "ephemeris_basis": "analytical approximation to JPL DE404, not DE431/DE441",
            "coordinates": "geocentric apparent ecliptic longitude of date, tropical",
            "time_solution": "root in TT/JDE; UT1 derived with Espenak-Meeus Delta-T polynomial",
        },
        "locations": {
            "Alexandria": "29 deg 55 min E (working longitude)",
            "Chang'an": "108 deg 56 min E (working longitude, Xi'an proxy)",
        },
        "657": {
            "Meeus_mean_conjunction": jz_mean,
            "Moshier_true_conjunction_Alexandria": jz_true_alex,
            "Moshier_true_conjunction_ChangAn": jz_true_changan,
            "true_minus_mean_seconds": gap_657,
        },
        "660": {
            "Yushui_330deg": rain, "true_conjunction": conjunction,
            "conjunction_minus_yushui_seconds": gap_660,
        },
        "caveats": [
            "No DE431/DE441 kernel was available in this runtime; this is a Moshier diagnostic only.",
            "The 2026 paper's footnote 4 gives 14:33:28 from Meeus ch.25/47 but does not explicitly print a time-scale label in the accessible metadata; this script applies the standard Meeus JDE/TT convention.",
            "Delta-T uncertainty is about 108 s for both 657 and 660 using the published Morrison-Stephenson estimate.",
            "Local apparent solar time depends on assumed historical longitudes and equation-of-time model; it is not civil time-zone time.",
        ],
    }
    assert abs(mean_jde - 1961106.106572995) < 1e-9
    assert abs(gap_657 - 26708.5) < 1.0
    assert abs(rain_jde - 1962168.8014539275) < 1e-8
    assert abs(conj_jde - 1962169.1016620272) < 1e-8
    assert abs(gap_660 - 25938.0) < 1.0
    assert abs(delta_t_em_500_1600(660,2)[0] - 4175.96) < 0.1
    return result

if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
