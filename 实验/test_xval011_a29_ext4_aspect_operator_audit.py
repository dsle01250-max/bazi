#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import unittest
import xval011_a29_ext4_aspect_operator_audit as a

class TestA29Ext4AspectOperator(unittest.TestCase):
 def test_five_classes_eight_oriented_roots(self):
  m=a.audit_aspect_circle()
  self.assertEqual(m['circle_grid_tenths'],3600)
  self.assertEqual(m['exact_oriented_roots'],8)
  self.assertEqual(m['exact_roots_by_class'],{'conjunction':1,'sextile':2,'square':2,'trine':2,'opposition':1})
 def test_oriented_arc_pairs(self):
  self.assertEqual(a.exact_aspects(600),['sextile'])
  self.assertEqual(a.exact_aspects(3000),['sextile'])
  self.assertEqual(a.exact_aspects(900),['square'])
  self.assertEqual(a.exact_aspects(2700),['square'])
  self.assertEqual(a.exact_aspects(1200),['trine'])
  self.assertEqual(a.exact_aspects(2400),['trine'])
  self.assertEqual(a.exact_aspects(1800),['opposition'])
  self.assertEqual(a.exact_aspects(0),['conjunction'])
 def test_orb_sensitivity_no_overlap_below_15_degrees(self):
  m=a.audit_aspect_circle()['orb_sensitivity']
  self.assertEqual(m['5']['multi_aspect_positions'],0)
  self.assertEqual(m['14.9']['multi_aspect_positions'],0)
  self.assertEqual(m['15']['multi_aspect_positions'],4)
 def test_orb_is_not_inferred_from_source(self):
  m=a.audit_aspect_circle()
  self.assertEqual(m['orb_source_value'],'NOT_SPECIFIED')
  self.assertEqual(m['applying_separating_source_value'],'NOT_SPECIFIED')

if __name__=='__main__': unittest.main()
