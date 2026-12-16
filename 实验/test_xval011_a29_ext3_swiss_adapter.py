#!/usr/bin/env python3
import math
import unittest
import swisseph as swe

from xval011_a29_ext3_time_window_engine import (
    Constraint, CoordinateContract, Interval, TimeAxis, feasible_windows,
    scan_root_events, circular_delta,
)
from xval011_a29_ext3_swiss_adapter import (
    SwissMoshierProvider, UT1_JD, longitude_request, moon_sun_elongation,
    unwrapped_moon_sun_elongation, lunar_half_phase_margin,
    moon_planet_aspect_margin, tithi_margin_function,
)

TROPICAL = CoordinateContract(
    "GEOCENTRIC", "TRUE_ECLIPTIC_OF_DATE", "TROPICAL", "Swiss Ephemeris Moshier"
)
SIDEREAL = CoordinateContract(
    "GEOCENTRIC", "TRUE_ECLIPTIC_OF_DATE", "SIDEREAL",
    "Swiss Ephemeris Moshier", ayanamsa="Lahiri"
)
START = swe.julday(2026, 12, 16, 0.0, swe.GREG_CAL)
END = START + 2.0
PROVIDER = SwissMoshierProvider()


def legacy_periodic_crossings(fn, start, end, width=12.0, offset=0.0,
                              step_days=0.25, tol_seconds=0.5):
    """Independent copy of the earlier sampled-unwrapping/bisection path."""
    n = max(1, math.ceil((end-start)/step_days))
    ts = [start+(end-start)*i/n for i in range(n+1)]
    raw = [fn(t) % 360.0 for t in ts]
    unwrapped = [raw[0]]
    for i in range(1, len(raw)):
        unwrapped.append(unwrapped[-1] + circular_delta(raw[i], raw[i-1]))
    roots = []
    tol = tol_seconds / 86400.0
    for i in range(n):
        a, b = unwrapped[i], unwrapped[i+1]
        if abs(b-a) < 1e-12:
            continue
        if b > a:
            ks = range(math.floor((a-offset)/width)+1,
                       math.floor((b-offset+1e-10)/width)+1)
        else:
            ks = range(math.ceil((a-offset)/width)-1,
                       math.ceil((b-offset-1e-10)/width)-1, -1)
        for k in ks:
            target = offset+k*width
            if not min(a,b)-1e-10 <= target <= max(a,b)+1e-10:
                continue
            lo, hi, anchor_raw, anchor_u, increasing = ts[i], ts[i+1], raw[i], a, b>a
            for _ in range(80):
                if hi-lo <= tol:
                    break
                mid = (lo+hi)/2
                value = anchor_u + circular_delta(fn(mid) % 360.0, anchor_raw)
                if (value < target) == increasing:
                    lo = mid
                else:
                    hi = mid
            roots.append((target, (lo+hi)/2))
    return roots


class TestSwissMoshierAdapter(unittest.TestCase):
    def test_provider_returns_moshier_longitude(self):
        value, flags = PROVIDER.evaluate_with_flags(
            START, longitude_request("Moon", TROPICAL)
        )
        self.assertTrue(math.isfinite(value))
        self.assertTrue(flags & swe.FLG_MOSEPH)

    def test_rejects_non_ut1_axis(self):
        bad_axis = TimeAxis("TT", "day", "JD")
        req = type(longitude_request("Moon", TROPICAL))(
            "Moon", "ecliptic_longitude", bad_axis, TROPICAL
        )
        with self.assertRaisesRegex(ValueError, "UT1 Julian Date"):
            PROVIDER.evaluate(START, req)

    def test_rejects_topocentric_contract(self):
        from xval011_a29_ext3_time_window_engine import ObserverSite
        topo = CoordinateContract(
            "TOPOCENTRIC", "TRUE_ECLIPTIC_OF_DATE", "TROPICAL",
            "Swiss Ephemeris Moshier", ObserverSite(39.9, 116.4, 50)
        )
        with self.assertRaisesRegex(ValueError, "geocentric"):
            PROVIDER.evaluate(START, longitude_request("Moon", topo))

    def test_lahiri_does_not_change_moon_sun_elongation(self):
        for i in range(49):
            t = START + 2.0*i/48
            tropical = moon_sun_elongation(PROVIDER, t, TROPICAL)
            sidereal = moon_sun_elongation(PROVIDER, t, SIDEREAL)
            self.assertLess(abs(circular_delta(sidereal, tropical)), 1e-9)

    def test_new_root_solver_matches_legacy_tithi_roots(self):
        lifted = unwrapped_moon_sun_elongation(PROVIDER, START, TROPICAL)
        legacy = legacy_periodic_crossings(
            lambda t: moon_sun_elongation(PROVIDER, t, TROPICAL),
            START, END, width=12.0, offset=0.0, step_days=0.25, tol_seconds=0.5
        )
        self.assertEqual([x[0] for x in legacy], [84.0, 96.0])
        for target, old_root in legacy:
            new = scan_root_events(
                lambda t: lifted(t)-target, START, END, 0.1, time_tol=1e-8
            )
            self.assertEqual(len(new), 1)
            self.assertLess(abs(new[0].time-old_root)*86400.0, 0.5)
            self.assertLess(new[0].residual, 1e-7)

    def test_real_tithi_windows_partition_48_hours(self):
        lifted = unwrapped_moon_sun_elongation(PROVIDER, START, TROPICAL)
        first = int(lifted(START)//12)
        last = int(lifted(END)//12)
        windows = []
        for slot in range(first, last+1):
            margin = tithi_margin_function(lifted, slot)
            w = feasible_windows(
                [Constraint(f"Tithi-{slot+1}", margin, "ge")],
                START, END, 0.1, UT1_JD
            )
            self.assertEqual(len(w.intervals), 1)
            windows.append(w.intervals[0])
        self.assertAlmostEqual(sum(w.end-w.start for w in windows), 2.0, places=6)
        for left, right in zip(windows, windows[1:]):
            self.assertAlmostEqual(left.end, right.start, places=6)

    def test_waxing_half_and_waning_half_are_distinct(self):
        waxing = feasible_windows(
            [Constraint("waxing", lambda t: lunar_half_phase_margin(
                PROVIDER, t, TROPICAL, "waxing"), "ge")],
            START, END, 0.1, UT1_JD
        )
        waning = feasible_windows(
            [Constraint("waning", lambda t: lunar_half_phase_margin(
                PROVIDER, t, TROPICAL, "waning"), "ge")],
            START, END, 0.1, UT1_JD
        )
        self.assertEqual(waxing.intervals, (Interval(START, END),))
        self.assertEqual(waning.intervals, ())

    def test_moon_planet_aspect_margin_is_finite(self):
        margin = moon_planet_aspect_margin(
            PROVIDER, START, TROPICAL, "Mercury",
            (0, 60, 90, 120, 180, 240, 270, 300), 5.0
        )
        self.assertTrue(math.isfinite(margin))


    def test_moon_planet_relative_angles_invariant_under_lahiri(self):
        for planet in ("Mercury", "Venus", "Mars", "Jupiter", "Saturn"):
            for i in range(49):
                t = START + 2.0*i/48
                mt = PROVIDER.evaluate(t, longitude_request("Moon", TROPICAL))
                pt = PROVIDER.evaluate(t, longitude_request(planet, TROPICAL))
                ms = PROVIDER.evaluate(t, longitude_request("Moon", SIDEREAL))
                ps = PROVIDER.evaluate(t, longitude_request(planet, SIDEREAL))
                self.assertLess(abs(circular_delta((ms-ps)%360, (mt-pt)%360)), 1e-9)

    def test_full_planet_orb_sensitivity_matrix(self):
        targets = (0, 60, 90, 120, 180, 240, 270, 300)
        orbs = (0, 1, 3, 5, 8, 10, 15)
        expected = {
            "Mercury": (0.0, 4.4165, 13.2487, 21.9188, 28.4225, 32.7255, 48.0),
            "Venus":   (0.0, 0.0, 3.8289, 7.9988, 14.2188, 18.3414, 28.5590),
            "Mars":    (0.0, 0.0, 0.0, 3.8158, 9.7674, 13.7135, 23.4999),
            "Jupiter": (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.2193),
            "Saturn":  (0.0, 0.0, 0.1833, 3.8883, 9.4815, 13.2337, 22.6940),
        }
        for planet, durations in expected.items():
            for orb, expected_hours in zip(orbs, durations):
                margin = lambda t, p=planet, o=orb: moon_planet_aspect_margin(
                    PROVIDER, t, TROPICAL, p, targets, float(o)
                )
                windows = feasible_windows(
                    [Constraint(f"{planet}-orb-{orb}", margin, "ge")],
                    START, END, 0.005, UT1_JD
                )
                self.assertAlmostEqual(windows.duration*24.0, expected_hours, delta=0.03)


if __name__ == "__main__":
    unittest.main()
