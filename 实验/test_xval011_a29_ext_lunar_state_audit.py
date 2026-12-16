#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fast regression tests for XVAL-011-A29-EXT.

The full 7,200-class origin/orientation sweep and 11 exact M-D-U support tables
are executed by the research build command; these tests verify core identities
and representative full-domain results without rerunning the entire audit.
"""
import unittest
from xval011_a29_ext_lunar_state_audit import (
    GRID, LEVELS, same_angle_joint, cyclic_affine_homomorphisms,
    exact_mdu_joint, mdu_metrics, pair_period_counts, best_affine_map,
    expand_period_pair_counts
)

class TestA29Extension(unittest.TestCase):
    def test_grid_and_partition_dependencies(self):
        self.assertEqual(GRID, 7560)
        self.assertEqual(LEVELS, (2, 8, 12, 27, 28, 30, 60))
        self.assertEqual(same_angle_joint((12, 27, 28))["support"], 60)
        self.assertEqual(same_angle_joint((2, 8, 30, 60))["support"], 64)
        self.assertEqual(same_angle_joint((30, 60))["support"], 60)

    def test_27_and_28_have_no_nontrivial_cyclic_homomorphism(self):
        self.assertEqual(cyclic_affine_homomorphisms(27, 28)["nonconstant_affine_homomorphisms"], 0)
        self.assertEqual(cyclic_affine_homomorphisms(28, 27)["nonconstant_affine_homomorphisms"], 0)

    def test_exact_mdu_interval_count_matches_a29_baseline(self):
        counts = exact_mdu_joint(27, 30, 27)
        metrics = mdu_metrics(counts, (27, 30, 27))
        self.assertEqual(metrics["support"], 3078)
        self.assertEqual(metrics["support_fraction"], "19/135")
        self.assertEqual(sum(counts), GRID * GRID)

    def test_relative_offset_pair_and_affine_search(self):
        counts, repeat, period = pair_period_counts(27, 28, 1, 0)
        self.assertEqual(period, GRID)
        self.assertEqual(repeat, 1)
        self.assertEqual(len(counts), 54)
        best = best_affine_map(counts, 27, 28)
        self.assertAlmostEqual(best["accuracy"], 0.5, places=12)

    def test_karana_tithi_factor(self):
        for x in range(GRID):
            k = x // (GRID // 60)
            t = x // (GRID // 30)
            self.assertEqual(t, k // 2)

    def test_affine_fit_expands_all_period_translates(self):
        counts, repeat, _ = pair_period_counts(30, 60, 1, 0)
        full = expand_period_pair_counts(counts, 30, 60, 1, repeat)
        reverse = {(b, a): v for (a, b), v in full.items()}
        best = best_affine_map(reverse, 60, 30)
        self.assertAlmostEqual(best["accuracy"], 0.25, places=12)

if __name__ == "__main__":
    unittest.main()
