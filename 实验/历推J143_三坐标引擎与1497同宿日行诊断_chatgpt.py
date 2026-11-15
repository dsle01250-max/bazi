#!/usr/bin/env python3
"""J143: compare three coordinate engines against same-mansion increments.

The observed values are transcribed from Takesako 2020, table 2 (Meio 6,
month 1). Only pairs staying within one mansion are used, so the mansion
zero point cancels and the reconstructed p.19 mansion-start table is not
needed for this first diagnostic.

Dependency: pyswisseph. The script uses geocentric Moshier positions,
TRUEPOS|NONUT, Julian dates, and tests both UT0 and an approximate Kyoto
local-midnight mapping (00:00 local ~= 15:00 UT). Neither is asserted as the
historical time scale. This is a diagnostic, not a blind validation.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import atan2, cos, degrees, radians, sin, sqrt

CHINESE_CIRCLE = 365.25
SWE_FLAGS_DESCRIPTION = "FLG_MOSEPH | FLG_TRUEPOS | FLG_NONUT"

@dataclass(frozen=True)
class Pair:
    label: str
    start_day: int
    observed: float

PAIRS = (
    Pair("室: old 1/2 -> 1/3", 2, 13.3314),
    Pair("奎: old 1/4 -> 1/5", 4, 12.8686),
    Pair("井: old 1/11 -> 1/12", 11, 12.3028),
)

def wrap_signed_deg(delta: float) -> float:
    return (delta + 180.0) % 360.0 - 180.0

def projected_ecliptic_longitude(ra_deg: float, obliquity_deg: float) -> float:
    a = radians(ra_deg)
    e = radians(obliquity_deg)
    return degrees(atan2(sin(a), cos(e) * cos(a))) % 360.0

def chinese_delta(delta_deg: float) -> float:
    return wrap_signed_deg(delta_deg) * CHINESE_CIRCLE / 360.0

def rmse(values: list[float]) -> float:
    return sqrt(sum(v * v for v in values) / len(values))

def compute_with_swe(ut_hour: float = 15.0) -> list[dict[str, float | str]]:
    import swisseph as swe

    flags = swe.FLG_MOSEPH | swe.FLG_TRUEPOS | swe.FLG_NONUT

    def moon_coords(lunar_day: int) -> tuple[float, float, float]:
        # Meiyo 6 first day = Julian 1497-02-03; row n = February (n+2).
        date_day = lunar_day + 2
        jd = swe.julday(1497, 2, date_day, ut_hour, swe.JUL_CAL)
        eq = swe.calc_ut(jd, swe.MOON, flags | swe.FLG_EQUATORIAL)[0]
        ec = swe.calc_ut(jd, swe.MOON, flags)[0]
        eps_mean = swe.calc_ut(jd, swe.ECL_NUT, swe.FLG_MOSEPH)[0][1]
        return eq[0], projected_ecliptic_longitude(eq[0], eps_mean), ec[0]

    output: list[dict[str, float | str]] = []
    for pair in PAIRS:
        start = moon_coords(pair.start_day)
        end = moon_coords(pair.start_day + 1)
        models = {
            "equatorial_RA": chinese_delta(end[0] - start[0]),
            "old_projected_ecliptic": chinese_delta(end[1] - start[1]),
            "modern_true_ecliptic": chinese_delta(end[2] - start[2]),
        }
        row: dict[str, float | str] = {"pair": pair.label, "observed": pair.observed}
        for name, value in models.items():
            row[name] = value
            row[f"{name}_residual"] = pair.observed - value
        output.append(row)
    return output

def summarize(rows: list[dict[str, float | str]]) -> dict[str, float]:
    scores = {}
    for name in ("equatorial_RA", "old_projected_ecliptic", "modern_true_ecliptic"):
        residuals = [float(row[f"{name}_residual"]) for row in rows]
        scores[name] = rmse(residuals)
    return scores

def main() -> None:
    assert abs(PAIRS[0].observed - (15.2043 - 1.8729)) < 1e-12
    assert abs(PAIRS[1].observed - (14.1729 - 1.3043)) < 1e-12
    assert abs(PAIRS[2].observed - (17.5585 - 5.2557)) < 1e-12

    for label, ut_hour in (
        ("UT0 sensitivity", 0.0),
        ("Kyoto midnight approximation (UT−9)", 15.0),
    ):
        rows = compute_with_swe(ut_hour)
        scores = summarize(rows)
        print(f"\\n{label}; {SWE_FLAGS_DESCRIPTION}; Z={CHINESE_CIRCLE}")
        for row in rows:
            print(
                f"{row['pair']}: obs={float(row['observed']):.4f}; "
                f"RA={float(row['equatorial_RA']):.6f}; "
                f"projected={float(row['old_projected_ecliptic']):.6f}; "
                f"true-ecliptic={float(row['modern_true_ecliptic']):.6f}"
            )
        print("RMSE:", {k: round(v, 6) for k, v in scores.items()})
        assert scores["old_projected_ecliptic"] < scores["modern_true_ecliptic"]
        assert scores["modern_true_ecliptic"] < scores["equatorial_RA"]

if __name__ == "__main__":
    main()
