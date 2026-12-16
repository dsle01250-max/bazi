#!/usr/bin/env python3
import math
import unittest

from xval011_a29_ext3_time_window_engine import (
    Constraint, CoordinateContract, Interval, ObserverSite, StateRequest,
    TimeAxis, WindowSet, aspect_margin, bisect_root, circular_delta,
    circular_distance, feasible_windows, intersect_intervals,
    intersect_window_sets, merge_intervals, pairwise_window_metrics,
    scan_root_events, scan_roots, subtract_intervals, subtract_window_sets,
    unwrap_angles,
)

AXIS = TimeAxis("UT1", "day", "JD")


class TestRoots(unittest.TestCase):
    def test_bisection(self):
        self.assertAlmostEqual(bisect_root(lambda x: x*x-4, 0, 3), 2, places=8)

    def test_crossing_roots(self):
        events = scan_root_events(lambda x: (x-2)*(x-5), 0, 7, 0.25)
        self.assertEqual([e.kind for e in events], ["CROSSING", "CROSSING"])
        self.assertAlmostEqual(events[0].time, 2, places=7)
        self.assertAlmostEqual(events[1].time, 5, places=7)

    def test_non_grid_tangency(self):
        events = scan_root_events(lambda x: (x-2.37)**2, 0, 5, 1.0)
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].kind, "TANGENCY")
        self.assertAlmostEqual(events[0].time, 2.37, places=6)
        self.assertLess(events[0].residual, 1e-10)

    def test_negative_tangency(self):
        events = scan_root_events(lambda x: -(x-1.63)**4, 0, 4, 1.0)
        self.assertEqual(len(events), 1)
        self.assertAlmostEqual(events[0].time, 1.63, places=5)

    def test_constant_zero_requires_explicit_identity_handling(self):
        with self.assertRaisesRegex(ValueError, "identity and sampling aliasing"):
            scan_roots(lambda x: 0.0, 0, 2, 0.25)

    def test_coarse_sampling_aliasing_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "sampling aliasing"):
            scan_roots(lambda x: math.sin(2*math.pi*x), 0, 3, 1.0)

    def test_invalid_scan(self):
        with self.assertRaises(ValueError):
            scan_roots(lambda x: x, 1, 0, 0.1)

    def test_nonfinite_sample_rejected(self):
        with self.assertRaises(ValueError):
            scan_roots(lambda x: float("nan") if x == 0 else x, 0, 1, 0.5)


class TestIntervals(unittest.TestCase):
    def test_merge_touching_with_included_point(self):
        got = merge_intervals([
            Interval(0, 1, True, False),
            Interval(1, 2, True, True),
        ])
        self.assertEqual(got, [Interval(0, 2, True, True)])

    def test_do_not_merge_gap_at_open_touch(self):
        got = merge_intervals([
            Interval(0, 1, True, False),
            Interval(1, 2, False, True),
        ])
        self.assertEqual(got, [
            Interval(0, 1, True, False),
            Interval(1, 2, False, True),
        ])

    def test_intersection_closure(self):
        got = intersect_intervals(
            [Interval(0, 2, True, True)],
            [Interval(1, 3, False, True)],
        )
        self.assertEqual(got, [Interval(1, 2, False, True)])

    def test_closed_interval_difference(self):
        got = subtract_intervals([Interval(0, 6)], [Interval(2, 4)])
        self.assertEqual(got, [
            Interval(0, 2, True, False),
            Interval(4, 6, False, True),
        ])

    def test_open_veto_preserves_endpoints(self):
        got = subtract_intervals(
            [Interval(0, 6)], [Interval(0, 6, False, False)]
        )
        self.assertEqual(got, [Interval(0, 0), Interval(6, 6)])

    def test_point_veto_splits_interval(self):
        got = subtract_intervals([Interval(0, 6)], [Interval(3, 3)])
        self.assertEqual(got, [
            Interval(0, 3, True, False),
            Interval(3, 6, False, True),
        ])

    def test_exhaustive_small_grid_set_algebra(self):
        atoms = []
        for a in range(5):
            for b in range(a, 5):
                for lc in (False, True):
                    for rc in (False, True):
                        if a == b and not (lc and rc):
                            continue
                        atoms.append(Interval(a, b, lc, rc))
        probes = [x / 2 for x in range(9)]
        for left in atoms:
            for right in atoms:
                union = merge_intervals([left, right])
                inter = intersect_intervals([left], [right])
                diff = subtract_intervals([left], [right])
                for x in probes:
                    self.assertEqual(
                        any(i.contains(x) for i in union),
                        left.contains(x) or right.contains(x),
                    )
                    self.assertEqual(
                        any(i.contains(x) for i in inter),
                        left.contains(x) and right.contains(x),
                    )
                    self.assertEqual(
                        any(i.contains(x) for i in diff),
                        left.contains(x) and not right.contains(x),
                    )


class TestWindowSets(unittest.TestCase):
    def test_tangent_only_feasible_singleton(self):
        c = Constraint("negative_tangent", lambda t: -(t-2.37)**2, "ge")
        got = feasible_windows([c], 0, 5, 1.0, AXIS)
        self.assertEqual(len(got.intervals), 1)
        self.assertAlmostEqual(got.intervals[0].start, 2.37, places=6)
        self.assertAlmostEqual(got.intervals[0].end, 2.37, places=6)
        self.assertEqual(got.duration, 0.0)

    def test_positive_tangent_keeps_whole_window(self):
        c = Constraint("positive_tangent", lambda t: (t-2.37)**2, "ge")
        got = feasible_windows([c], 0, 5, 1.0, AXIS)
        self.assertEqual(got.intervals, (Interval(0, 5),))

    def test_hard_and_soft_are_separated(self):
        hard = Constraint("hard", lambda t: t-1, "ge", True)
        soft = Constraint("soft", lambda t: 2-t, "ge", False)
        got = feasible_windows([hard, soft], 0, 4, 0.25, AXIS)
        self.assertAlmostEqual(got.intervals[0].start, 1, places=7)
        self.assertEqual(got.intervals[0].end, 4)

    def test_no_hard_constraints_is_full_domain(self):
        soft = Constraint("soft", lambda t: -1, "ge", False)
        got = feasible_windows([soft], 0, 4, 0.25, AXIS)
        self.assertEqual(got.intervals, (Interval(0, 4),))

    def test_intersection_requires_same_axis(self):
        a = WindowSet(AXIS, (Interval(0, 4),))
        b = WindowSet(TimeAxis("TT", "day", "JD"), (Interval(2, 6),))
        with self.assertRaises(ValueError):
            intersect_window_sets(a, b)

    def test_intersection_and_pairwise_metrics(self):
        a = WindowSet(AXIS, (Interval(0, 4),))
        b = WindowSet(AXIS, (Interval(2, 6),))
        metrics = pairwise_window_metrics({"A": a, "B": b})["pairs"]["A__B"]
        self.assertEqual(metrics["intersection_duration"], 2)
        self.assertEqual(metrics["left_only_duration"], 2)
        self.assertEqual(metrics["right_only_duration"], 2)

    def test_subtract_window_sets_preserves_boundary_topology(self):
        a = WindowSet(AXIS, (Interval(0, 6),))
        b = WindowSet(AXIS, (Interval(2, 4),))
        got = subtract_window_sets(a, b)
        self.assertEqual(got.intervals, (
            Interval(0, 2, True, False),
            Interval(4, 6, False, True),
        ))


class TestAnglesAndContracts(unittest.TestCase):
    def test_unwrap_crossing_zero(self):
        self.assertEqual(unwrap_angles([359, 1, 3]), [359.0, 361.0, 363.0])

    def test_circular_delta(self):
        self.assertAlmostEqual(circular_delta(1, 359), 2)
        self.assertAlmostEqual(circular_delta(359, 1), -2)
        self.assertAlmostEqual(circular_distance(359, 1), 2)

    def test_aspect_margin(self):
        targets = [0, 60, 300, 90, 270, 120, 240, 180]
        self.assertAlmostEqual(aspect_margin(59, targets, 5), 4)
        self.assertAlmostEqual(aspect_margin(75, targets, 5), -10)

    def test_full_circle_orb_exhaustion(self):
        targets = [0, 60, 300, 90, 270, 120, 240, 180]
        expected = {0: (8, 0), 5: (808, 0), 14.9: (2392, 0),
                    15: (2404, 4), 20: (2804, 404), 30: (3600, 1206)}
        for orb, (expected_covered, expected_multi) in expected.items():
            covered = multi = 0
            for i in range(3600):
                angle = i / 10.0
                matches = sum(
                    circular_distance(angle, target) <= orb + 1e-12
                    for target in targets
                )
                covered += matches > 0
                multi += matches > 1
            self.assertEqual((covered, multi), (expected_covered, expected_multi))

    def test_le_relation(self):
        c = Constraint("upper_bound", lambda t: 3.0-t, "ge")
        got = feasible_windows([c], 0, 5, 0.1, AXIS)
        self.assertEqual(got.intervals, (Interval(0, 3),))

    def test_time_axis_requires_explicit_valid_scale(self):
        with self.assertRaises(ValueError):
            TimeAxis("LOCAL_WALL_CLOCK", "day", "midnight")

    def test_topocentric_requires_site(self):
        with self.assertRaises(ValueError):
            CoordinateContract("TOPOCENTRIC", "TRUE_ECLIPTIC_OF_DATE",
                               "TROPICAL", "Swiss")

    def test_sidereal_requires_ayanamsa(self):
        with self.assertRaises(ValueError):
            CoordinateContract("GEOCENTRIC", "TRUE_ECLIPTIC_OF_DATE",
                               "SIDEREAL", "Swiss")

    def test_valid_sidereal_contract(self):
        c = CoordinateContract(
            "TOPOCENTRIC", "TRUE_ECLIPTIC_OF_DATE", "SIDEREAL", "Swiss",
            ObserverSite(31.2, 121.5, 5), "Lahiri"
        )
        req = StateRequest("Moon", "ecliptic_longitude", AXIS, c)
        self.assertEqual(req.body, "Moon")


if __name__ == "__main__":
    unittest.main()
