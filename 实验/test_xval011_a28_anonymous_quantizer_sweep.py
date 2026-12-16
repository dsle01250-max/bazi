#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for the XVAL-011-A28 anonymous quantizer sweep."""
import unittest

from xval011_a28_anonymous_quantizer_sweep import (
    build_metrics,
    phase_sum_difference_audit,
    origin_shift_audit,
    overlap_profile,
)
from fractions import Fraction


class TestA28AnonymousQuantizerSweep(unittest.TestCase):
    def test_declared_pair_sweep_is_complete(self):
        metrics = build_metrics()
        self.assertEqual(metrics["pair_count"], 21)
        self.assertEqual(metrics["relative_offset_orientation_configurations"], 17016)
        self.assertTrue(all(
            p["unique_incidence_signatures"] == 2
            for p in metrics["pair_results"]
        ))

    def test_phase_sum_difference_kernel_and_fibers(self):
        result = phase_sum_difference_audit(360)
        self.assertEqual(result["domain_size"], 129600)
        self.assertEqual(result["image_size"], 64800)
        self.assertEqual(result["kernel"], [(0, 0), (180, 180)])
        self.assertEqual(result["fiber_histogram"], {"2": 64800})

    def test_common_origin_shift(self):
        result = origin_shift_audit(12)
        self.assertTrue(result["difference_invariant"])
        self.assertEqual(result["checks"], 1728)

    def test_tropical_sign_and_jie_are_half_bin_shifted(self):
        signature, _ = overlap_profile(12, 12, Fraction(315, 360), 1)
        self.assertEqual(signature[0], 24)
        self.assertEqual(signature[1], 1)
        self.assertEqual(signature[2], ((2, 12),))
        self.assertEqual(signature[3], ((2, 12),))

    def test_tithi_karana_partition_refinement(self):
        mapping = [i // 2 for i in range(60)]
        self.assertEqual(len(set(mapping)), 30)
        self.assertEqual(set(mapping.count(x) for x in range(30)), {2})


if __name__ == "__main__":
    unittest.main()
