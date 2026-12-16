#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import unittest
import xval011_a29_ext3_ephemeris_window_engine as e
class TestA29Ext3Engine(unittest.TestCase):
 def setUp(self):
  self.start=e.swe.julday(2026,12,16,0,e.swe.GREG_CAL); self.end=self.start+2
  self.lat,self.lon,self.tz=39.9042,116.4074,8
 def test_periodic_root_crosses_zero_wrap(self):
  f=lambda t:(350+20*(t-self.start))%360
  r=e.find_periodic_crossings(f,self.start,self.start+1,10)
  self.assertGreaterEqual(len(r),1); self.assertAlmostEqual(r[0]["jd_ut1"],self.start+.5,delta=1/86400)
 def test_tithi_root_residual(self):
  f=lambda t:(e.calc_body(t,e.swe.MOON)["longitude"]-e.calc_body(t,e.swe.SUN)["longitude"])%360
  for r in e.find_periodic_crossings(f,self.start,self.end,12):
   self.assertLess(abs(e.signed_angle_delta(f(r["jd_ut1"]),r["boundary_deg"])),.001)
 def test_ephemeris_flags_and_karana(self):
  s=e.state_at(self.start); self.assertEqual(s["ephemeris"],"Moshier")
  self.assertTrue(s["return_flags"]["sun"]&e.swe.FLG_MOSEPH); self.assertTrue(s["return_flags"]["moon"]&e.swe.FLG_MOSEPH)
  self.assertEqual(s["karana_half_tithi_slot"],(s["tithi"]-1)*2+int(s["elongation"]%12>=6))
 def test_panchanga_sunrise_day(self):
  d=e.panchanga_day(self.start,self.lat,self.lon,self.tz)
  self.assertEqual(d["local_date"],"2026-12-16"); self.assertEqual(d["weekday_sunday0"],3); self.assertLess(d["sunrise_jd_ut1"],self.start)
 def test_gbt33661_jiazi_anchor(self):
  a=e.swe.julday(1949,10,1,4,e.swe.GREG_CAL); b=e.swe.julday(2000,1,7,4,e.swe.GREG_CAL)
  self.assertEqual(e.chinese_day_state(a)["sexagenary_day_index0"],0); self.assertEqual(e.chinese_day_state(b)["sexagenary_day_index0"],0)
 def test_chinese_jianchu(self):
  s=e.chinese_day_state(self.start); self.assertEqual(s["jianchu"],"建"); self.assertEqual(s["status"],"PARTIAL_POSITIVE"); self.assertFalse(s["known_vetoes"])
 def test_beijing_and_observer_midnights(self):
  a=e.swe.julday(2026,12,16,12,e.swe.GREG_CAL)
  names={x["name"] for x in e.local_day_boundary_roots(a,a+2,34.0522,-118.2437,-8,8)}
  self.assertIn("LOCAL_CIVIL_MIDNIGHT",names); self.assertIn("CHINESE_BEIJING_MIDNIGHT",names)
 def test_indian_direction_rules(self):
  self.assertEqual(e.indian_tithi_direction(16),"east"); self.assertEqual(e.indian_tithi_direction(30),"northeast")
  self.assertTrue(e.indian_disha_shula("east",1,"Ashwini")); self.assertTrue(e.indian_disha_shula("south",0,"Purva Bhadrapada"))
  self.assertFalse(e.indian_disha_shula("north",0,"Ashwini")); self.assertTrue(e.indian_tithi_direction_conflict(1,"east"))
  self.assertFalse(e.indian_tithi_direction_conflict(5,"east"))
 def test_indian_daypart_matrix(self):
  self.assertFalse(e.indian_v54_daypart_allowed("east","dawn")); self.assertFalse(e.indian_v54_daypart_allowed("west","twilight"))
  self.assertFalse(e.indian_v54_daypart_allowed("north","midnight")); self.assertFalse(e.indian_v54_daypart_allowed("south","abhijit"))
  self.assertTrue(e.indian_v54_daypart_allowed("east","midnight"))
 def test_indian_composite_residues(self):
  x=e.indian_v24_residues(7,23,3); self.assertEqual(x["sum_1based"],35)
  self.assertEqual((x["mod7"],x["mod8"],x["mod3"]),(0,3,2))
  self.assertEqual(e.indian_v25_sun_moon_star_residue(0,0),1); self.assertEqual(e.indian_v26_himvara_remainder(0,0,7,3),3)
 def test_greek_partial(self):
  x=e.greek_travel_partial_state(self.start,self.lat,self.lon)
  self.assertTrue(x["unambiguous_v21_checks"]["moon_not_6th_or_12th"]); self.assertTrue(x["unambiguous_v21_checks"]["moon_increasing"])
 def test_solar_term_boundary_offset(self):
  f=lambda t:(314+2*(t-self.start))%360
  r=e.find_periodic_crossings(f,self.start,self.start+1,30,offset=315)
  self.assertEqual(len(r),1); self.assertAlmostEqual(r[0]["jd_ut1"],self.start+.5,delta=1/86400)
 def test_full_window_partition(self):
  roots=e.build_event_boundaries(self.start,self.end,self.lat,self.lon,self.tz)
  seg=e.partition_interval(self.start,self.end,roots,self.lat,self.lon,self.tz)
  self.assertGreater(len(roots),30); self.assertGreater(len(seg),20)
  self.assertTrue(all(x["end_jd_ut1"]>x["start_jd_ut1"] for x in seg))
  self.assertEqual(seg[0]["start_jd_ut1"],self.start); self.assertEqual(seg[-1]["end_jd_ut1"],self.end)
  names={x["name"] for x in roots}
  for n in ("TITHI_12","KARANA_6","NAKSHATRA_27","SUN_NAKSHATRA_27","YOGA_27","PICATRIX_EQUAL_Q28","ASC_WHOLE_SIGN","LOCAL_SUNRISE","CHINESE_BEIJING_MIDNIGHT"):
   self.assertIn(n,names)
if __name__=="__main__": unittest.main()
