import unittest
from decimal import Decimal

from xval011_a29_ext4_2_mansion_geometry import (
    TOTAL_ARCSEC,
    OR5591_ALSHARTAYN_LEGACY_ARCSEC,
    OR5591_ALSHARTAYN_WORKING_ARCSEC,
    albiruni_28_heliacal_intervals_days,
    albiruni_mod13_moon_gate,
    alshartayn_pair_midpoint_longitude,
    brahma_siddhanta_28_widths_arcsec,
    equal_sector_width_arcsec,
    equal_sector_label_index,
    garga_27_widths_arcsec,
)


class TestA29Ext42MansionGeometry(unittest.TestCase):
    def test_28_equal_ecliptic_sectors_close_the_circle(self):
        width = equal_sector_width_arcsec(28)
        self.assertEqual(width * 28, Decimal(TOTAL_ARCSEC))

    def test_27_equal_nakshatra_width_is_13_degrees_20_minutes(self):
        self.assertEqual(equal_sector_width_arcsec(27), Decimal(13 * 3600 + 20 * 60))

    def test_equal28_phase_and_label_rotation_are_isomorphic(self):
        samples = (0.0, 1.0, 12.0, 87.3, 180.0, 359.9)
        width = 360.0 / 28
        for longitude in samples:
            baseline = equal_sector_label_index(longitude, 28, 0.0, 0)
            rotated = equal_sector_label_index(longitude, 28, width, 1)
            self.assertEqual(baseline, rotated)

    def test_garga_27_unequal_widths_close_the_circle(self):
        widths = garga_27_widths_arcsec()
        self.assertEqual(len(widths), 27)
        self.assertEqual(sum(widths), TOTAL_ARCSEC)
        self.assertEqual(widths.count(13 * 3600 + 20 * 60), 15)
        self.assertEqual(widths.count(20 * 3600), 6)
        self.assertEqual(widths.count(6 * 3600 + 40 * 60), 6)

    def test_brahma_siddhanta_28_with_abhijit_closes_the_circle(self):
        widths = brahma_siddhanta_28_widths_arcsec()
        self.assertEqual(len(widths), 28)
        self.assertEqual(sum(widths), TOTAL_ARCSEC)
        self.assertEqual(widths[-1], 4 * 3600 + 14 * 60 + 15)

    def test_or5591_working_coordinate_is_inside_not_at_equal28_boundary(self):
        width = equal_sector_width_arcsec(28)
        candidate = Decimal(OR5591_ALSHARTAYN_WORKING_ARCSEC)
        self.assertGreater(candidate, Decimal(0))
        self.assertLess(candidate, width)
        self.assertNotEqual(candidate, width)
        gap = width - candidate
        self.assertAlmostEqual(float(gap), 40 / 7, places=6)

    def test_albiruni_mod13_rule_requires_opposition_or_quadrature(self):
        self.assertTrue(albiruni_mod13_moon_gate(130, "opposition"))
        self.assertTrue(albiruni_mod13_moon_gate(130, "quadrature"))
        self.assertFalse(albiruni_mod13_moon_gate(130, "conjunction"))
        self.assertFalse(albiruni_mod13_moon_gate(131, "opposition"))

    def test_albiruni_heliacal_cycle_has_one_14_day_exception(self):
        intervals = albiruni_28_heliacal_intervals_days()
        self.assertEqual(len(intervals), 28)
        self.assertEqual(intervals.count(13), 27)
        self.assertEqual(intervals.count(14), 1)
        self.assertEqual(sum(intervals), 365)
        self.assertEqual(intervals[9], 14)

    def test_f3v_catalogue_abjad_and_retired_09(self):
        working = OR5591_ALSHARTAYN_WORKING_ARCSEC
        legacy = OR5591_ALSHARTAYN_LEGACY_ARCSEC
        self.assertEqual(working, 46280)
        self.assertEqual(working - legacy, 42 * 60)
        self.assertEqual(TOTAL_ARCSEC - 28 * working, 160)
        self.assertAlmostEqual(float(equal_sector_width_arcsec(28) - legacy), 2525.714285714286)

    def test_f3v_single_anchor_cannot_select_an_epoch(self):
        for method, new_year in (("arithmetic", 511.579495), ("vector", 511.624182)):
            target = OR5591_ALSHARTAYN_WORKING_ARCSEC
            old = alshartayn_pair_midpoint_longitude(461.0, method) * 3600
            self.assertGreater(abs(old - target), 2500)
            new = alshartayn_pair_midpoint_longitude(new_year, method) * 3600
            self.assertLess(abs(new - target), 0.001)

    def test_retired_09_still_reproduces_the_old_fit_at_461(self):
        candidate = OR5591_ALSHARTAYN_LEGACY_ARCSEC / 3600
        arithmetic = alshartayn_pair_midpoint_longitude(461.0, "arithmetic")
        vector = alshartayn_pair_midpoint_longitude(461.0, "vector")
        self.assertLess(abs(arithmetic - candidate) * 3600, 10.0)
        self.assertLess(abs(vector - candidate) * 3600, 10.0)


if __name__ == "__main__":
    unittest.main()
