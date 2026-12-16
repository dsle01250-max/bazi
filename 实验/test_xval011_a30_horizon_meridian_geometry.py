#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regression tests for XVAL-011-A30."""
import math
import unittest
from xval011_a30_horizon_meridian_geometry import (
    era00_deg,gmst06_deg,ascendant_longitude,mc_longitude,
    month_branch,hour_branch,mingong_forms,anchor_grid,continuous_grid,
    oblique_ascension_hours,whole_sign_cusps,equal_cusps,vehlow_cusps,
    equal_mc_cusps,porphyry_cusps,build_metrics,assert_a30
)

class TestA30(unittest.TestCase):
    def test_sofa_reference_values(self):
        era=math.radians(era00_deg(2400000.5+54388.0))
        gmst=math.radians(gmst06_deg(2400000.5+53736.0,2400000.5+53736.0))
        self.assertAlmostEqual(era,0.40228372400281165,places=10)
        self.assertAlmostEqual(gmst,1.7541749718700859,places=10)

    def test_mc_and_asc_geometry(self):
        self.assertAlmostEqual(mc_longitude(0),0.0,places=10)
        self.assertAlmostEqual(ascendant_longitude(0,0),90.0,places=10)
        self.assertAlmostEqual(ascendant_longitude(0,40),108.45770359038778,places=9)
        self.assertAlmostEqual(ascendant_longitude(90,40),180.0,places=9)

    def test_latitude_changes_asc_not_mc(self):
        mc=[mc_longitude(0) for _ in (0,20,40,60)]
        asc=[ascendant_longitude(0,lat) for lat in (0,20,40,60)]
        self.assertEqual(len(set(round(x,8) for x in mc)),1)
        self.assertEqual(len(set(round(x,6) for x in asc)),4)

    def test_branch_boundaries_and_operator_identities(self):
        self.assertEqual(month_branch(255),0)
        self.assertEqual(month_branch(315),2)
        self.assertEqual(hour_branch(0),0)
        self.assertEqual(hour_branch(12),6)
        for M in range(12):
            for H in range(12):
                f=mingong_forms(M,H)
                self.assertEqual(f["G_bazi"],(M+H+2)%12)
                self.assertEqual(f["S_ziwei_shengong"],(f["G_bazi"]-1)%12)

    def test_144_anchor_grid(self):
        summary,rows=anchor_grid()
        self.assertEqual(len(rows),144)
        self.assertEqual(summary["G_to_MC_exact"],144)
        self.assertAlmostEqual(summary["MC_linear_proxy_error"]["max_abs_deg"],4.910221568770567,places=8)
        self.assertEqual(summary["latitude_summary"]["0"]["G_plus_3_to_ASC_accuracy"],1.0)
        self.assertAlmostEqual(summary["latitude_summary"]["40"]["G_plus_3_to_ASC_accuracy"],84/144,places=12)
        self.assertAlmostEqual(summary["latitude_summary"]["60"]["G_plus_3_to_ASC_accuracy"],24/144,places=12)

    def test_continuous_grid_control(self):
        result=continuous_grid(latitudes=(40,),lambda_step=0.5,time_step=0.5)
        self.assertEqual(result["40"]["samples"],34560)
        self.assertGreater(result["40"]["MC"]["G_MI_bits"],2.4)
        self.assertLess(result["40"]["MC"]["A_MI_bits"],0.1)

    def test_oblique_ascension(self):
        for lat in (0,20,40,60):
            h=oblique_ascension_hours(lat)
            self.assertAlmostEqual(sum(h),24.0,places=9)
        h40=oblique_ascension_hours(40)
        self.assertAlmostEqual(min(h40),1.2070604417282775,places=8)
        self.assertAlmostEqual(max(h40),2.5357655358683586,places=8)

    def test_house_cusps(self):
        asc,mc=ascendant_longitude(0,40),mc_longitude(0)
        self.assertEqual(len(whole_sign_cusps(asc)),12)
        self.assertAlmostEqual(equal_cusps(asc)[0],asc)
        self.assertAlmostEqual(vehlow_cusps(asc)[0],asc-15)
        self.assertAlmostEqual(equal_mc_cusps(mc)[9],mc)
        p=porphyry_cusps(asc,mc)
        self.assertEqual(len(p),12)
        self.assertAlmostEqual(p[0],asc)
        self.assertAlmostEqual(p[3],(mc+180)%360)
        self.assertAlmostEqual(p[6],(asc+180)%360)
        self.assertAlmostEqual(p[9],mc)

    def test_full_gate(self):
        metrics,rows=build_metrics()
        self.assertEqual(assert_a30(metrics,rows)["status"],"PASS")

if __name__=="__main__":
    unittest.main()
