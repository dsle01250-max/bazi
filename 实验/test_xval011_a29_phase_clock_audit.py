#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit tests for XVAL-011-A29."""
import unittest
from xval011_a29_phase_clock_audit import assert_metrics,build_metrics,continuous_triple_area_pattern,hour_pillar_crt_inverse

class TestA29(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.metrics,cls.nt,cls.triple,cls.offsets,cls.clock=build_metrics()
    def test_phase_map(self):
        p=self.metrics["phase"]
        self.assertEqual(p["domain_states"],1080*1080)
        self.assertEqual(p["phase_pair_map"]["image_states"],583200)
        self.assertEqual(p["phase_pair_map"]["kernel_size"],2)
    def test_pairwise_uniformity(self):
        q=self.metrics["phase"]["pairwise_quantizer_audit"]
        for name,count,fiber in [("N_T",810,1440),("N_Y",729,1600),("T_Y",810,1440),("N_K",1620,720),("K_Y",1620,720)]:
            self.assertEqual(q[name]["observed_pairs"],count)
            self.assertEqual(q[name]["fiber_value"],fiber)
            self.assertTrue(q[name]["uniform"])
    def test_joint_support(self):
        n=self.metrics["phase"]["NTY_triple"]
        self.assertEqual(n["cartesian_combinations"],21870)
        self.assertEqual(n["observed_combinations"],3078)
        self.assertEqual(n["support_fraction"],"19/135")
        self.assertEqual(n["NT_pairs_with_3_Y"],162)
        self.assertEqual(n["NT_pairs_with_4_Y"],648)
    def test_exact_area_patterns(self):
        expected={(324,396,720),(4,256,464,716),(16,196,524,704),(36,144,576,684),(64,100,620,656)}
        self.assertEqual({continuous_triple_area_pattern(j) for j in range(30)},expected)
    def test_pairwise_not_joint(self):
        e=self.metrics["phase"]["NTY_triple"]["entropy_bits"]
        self.assertEqual((e["I_N_T"],e["I_N_Y"],e["I_T_Y"]),(0.0,0.0,0.0))
        self.assertAlmostEqual(e["total_correlation"],3.254678025059638,places=10)
    def test_partition_offsets(self):
        self.assertEqual(len(self.offsets),40)
        self.assertEqual((self.offsets[0]["common_refinement_cells"],self.offsets[0]["connected_components"]),(27,27))
        self.assertEqual((self.offsets[1]["common_refinement_cells"],self.offsets[1]["connected_components"]),(54,1))
        self.assertEqual(self.offsets[20]["edge_weight_histogram_units"],{"20":54})
    def test_crt(self):
        self.assertEqual(hour_pillar_crt_inverse(0,0),0)
        self.assertEqual(hour_pillar_crt_inverse(9,11),59)
        c=self.metrics["clock_cycle"]
        self.assertEqual(c["chinese_hour_pillar_CRT"]["valid_pairs"],60)
        self.assertTrue(c["planetary_hour_x_hour_pillar"]["bijection"])
        self.assertEqual(c["planetary_hour_x_hour_pillar"]["observed_joint_states"],420)
    def test_temporal_hours(self):
        r=self.metrics["temporal_hour_geometry"]
        self.assertAlmostEqual(r[0]["day_temporal_hour_minutes"],60.0,places=8)
        self.assertAlmostEqual(r[1]["day_temporal_hour_minutes"],74.22276931416279,places=8)
        self.assertAlmostEqual(r[1]["night_temporal_hour_minutes"],45.77723068583722,places=8)
    def test_complete_gate(self):
        self.assertEqual(assert_metrics(self.metrics,self.nt,self.triple,self.offsets,self.clock)["status"],"PASS")

if __name__=="__main__": unittest.main()
