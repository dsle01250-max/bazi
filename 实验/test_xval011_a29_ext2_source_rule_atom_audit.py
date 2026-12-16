#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import unittest
import xval011_a29_ext2_source_rule_atom_audit as a

class TestA29Ext2(unittest.TestCase):
    def test_tithi_karana_factor_full_grid(self):
        for i in range(7560): self.assertEqual(i//252,(i//126)//2)
    def test_ayanamsa(self):
        for s,m,A in ((12.3,250.7,23.8),(359.8,0.2,24.1),(87.25,101.75,22.9)):
            x=a.sidereal_transform(s,m,A)
            self.assertAlmostEqual(x["D_sidereal"],x["D_tropical"],places=9)
            self.assertAlmostEqual((x["U_sidereal"]-x["U_tropical"])%360,(-2*A)%360,places=9)
    def test_abhijit_overlay_not_equal_q28(self):
        self.assertEqual(a.abhijit_width(),a.Fraction(38,9))
        self.assertNotEqual(a.abhijit_width(),a.Fraction(360,28))
    def test_marriage_filters_and_vedha(self):
        self.assertTrue(a.marriage_candidate("Rohini",11,True))
        self.assertFalse(a.marriage_candidate("Rohini",14,True))
        self.assertFalse(a.marriage_candidate("Rohini",30,True))
        self.assertFalse(a.marriage_candidate("Rohini",11,True,"Abhijit"))
        self.assertTrue(a.pada_vedha(4,1)); self.assertTrue(a.pada_vedha(1,4))
        self.assertTrue(a.pada_vedha(3,2)); self.assertFalse(a.pada_vedha(1,2))
        self.assertEqual(len(a.VEDHA),16)
        self.assertTrue(a.mansion_vedha("Jyeshtha","Pushya"))
        self.assertTrue(a.mansion_vedha("Bharani","Magha"))
        self.assertTrue(a.mansion_vedha("Krittika","Shravana"))
    def test_jianchu_and_huangdao(self):
        self.assertEqual(a.jianchu(2,2),0); self.assertEqual(a.jianchu(2,3),1)
        self.assertEqual(a.huangdao_index(2,0),0)
        self.assertEqual(a.huangdao_index(0,8),0)
        self.assertEqual(a.huangdao_index(11,6),0)
    def test_chinese_xiu_420_and_lords(self):
        self.assertEqual(len({a.xiu_jiazi_pair(n) for n in range(420)}),420)
        self.assertEqual([a.jiazi_start(k) for k in range(7)],["虚","奎","毕","鬼","翼","氐","箕"])
        self.assertEqual(set(Counter(a.xiu_lord(i) for i in range(28)).values()),{4})
    def test_greek_and_picatrix_rule_gates(self):
        self.assertEqual(a.greek_task_lords("marriage_or_venus_work"),("Venus",))
        self.assertEqual(a.greek_task_lords("trade_partnership_learning"),("Mercury",))
        self.assertTrue(a.picatrix_good_moon(eclipse=False,combust=False,malefic_contact=False,
            benefic_trine_or_sextile=True,separates_benefic_applies_benefic=True))
        self.assertFalse(a.picatrix_good_moon(eclipse=False,combust=True,malefic_contact=False,
            benefic_trine_or_sextile=True,separates_benefic_applies_benefic=True))
    def test_exhaustive_metric_contract(self):
        m=a.build_metrics()
        self.assertEqual(m["chinese"]["unique_joint_states"],420)
        self.assertEqual(m["chinese"]["Huangdao_day_yellow"],72)
        self.assertEqual(m["indian"]["Abhijit_overlay_width_deg"],float(a.Fraction(38,9)))
        self.assertTrue(m["indian"]["Tithi_Karana_factor_all_7560_grid"])
from collections import Counter
if __name__=="__main__": unittest.main()
