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


class TestYatraExtendedOperators(unittest.TestCase):
 def test_ghata_profile_is_12_state_lookup(self):
  self.assertEqual(len(e.GHATA_MOON_HOUSE_BY_BIRTH_RASHI),12)
  p=e.ghata_profile(0)
  self.assertEqual(p["ghata_moon_house_from_birth"],1)
  self.assertEqual(p["ghata_nakshatra_primary"],"Krittika")
  self.assertEqual(p["ghata_nakshatra_alternative"],"Magha")
  self.assertEqual(p["ghata_nakshatra_pada"],1)
  self.assertEqual(e.ghata_profile(11)["ghata_lagna_sign0"],4)
 def test_rahu_13_13_living_dead_partition(self):
  self.assertEqual(e.rahu_star_side(10,10),"KARTARI")
  self.assertEqual(e.rahu_star_side(10,11),"LIVING")
  self.assertEqual(e.rahu_star_side(10,23),"LIVING")
  self.assertEqual(e.rahu_star_side(10,24),"GRASTA")
  self.assertEqual(e.rahu_star_side(10,25),"DEAD")
  self.assertEqual(e.rahu_sun_moon_outcome(10,25,11)["outcome"],"FAVOURABLE_SUN_DEAD_MOON_LIVING")
  self.assertEqual(e.rahu_sun_moon_outcome(10,11,25)["outcome"],"UNFAVOURABLE_REVERSED")
 def test_four_purushartha_path_relation(self):
  self.assertEqual(e.nakshatra_path("Ashwini"),"DHARMA")
  self.assertEqual(e.nakshatra_path("Bharani"),"ARTHA")
  self.assertTrue(e.yatra_path_compatibility("Ashwini","Bharani")["allowed"])
  self.assertFalse(e.yatra_path_compatibility("Rohini","Bharani")["allowed"])
 def test_kula_akula_battle_partition(self):
  a=e.kula_akula_profile("Swati",1,0)
  self.assertEqual(a["resolved_class"],"AKULA"); self.assertEqual(a["battle_result"],"ATTACKER_FAVOURED")
  k=e.kula_akula_profile("Ashwini",12,5)
  self.assertEqual(k["resolved_class"],"KULA"); self.assertEqual(k["battle_result"],"DEFENDER_FAVOURED")
  m=e.kula_akula_profile("Mula",10,3)
  self.assertEqual(m["resolved_class"],"KULAKULA"); self.assertEqual(m["battle_result"],"PEACE_OR_COMPACT")
 def test_omen_polarity_reverses_by_context(self):
  self.assertTrue(e.omen_effective_polarity(True,"departure"))
  self.assertFalse(e.omen_effective_polarity(True,"river_crossing"))
  self.assertTrue(e.omen_effective_polarity(False,"battle"))
  self.assertTrue(e.omen_effective_polarity(True,"meeting_king"))
 def test_omen_sequence_finite_state_machine(self):
  self.assertEqual(e.omen_sequence_action(0),{"action":"PROCEED","wait_breaths":0})
  self.assertEqual(e.omen_sequence_action(1)["wait_breaths"],11)
  self.assertEqual(e.omen_sequence_action(2)["wait_breaths"],16)
  self.assertEqual(e.omen_sequence_action(3)["action"],"ABORT_DEPARTURE")
 def test_departure_trigger_authority_variants(self):
  self.assertEqual(e.yatra_trigger_contract("Garga")["trigger"],"HOUSE_TO_HOUSE")
  self.assertEqual(e.yatra_trigger_contract("Bhrigu")["trigger"],"PROPERTY_BOUNDARY_TO_BOUNDARY")
  self.assertEqual(e.yatra_trigger_contract("Vasistha")["trigger"],"EXIT_CITY")
  self.assertEqual(e.yatra_trigger_contract("SHORT_DISTANCE_10")["distance_bow_lengths"],10)
 def test_stay_limit_and_vehicle_direction(self):
  self.assertEqual(e.max_stay_contract("king")["limit"],10)
  self.assertEqual(e.max_stay_contract("vassal")["limit"],7)
  self.assertEqual(e.max_stay_contract("other")["limit"],5)
  self.assertEqual(e.vehicle_by_direction("east"),"elephant")
  self.assertEqual(e.vehicle_by_direction("west"),"horse")
 def test_navamsa_and_vargottama(self):
  self.assertEqual(e.navamsa_sign(0.0),0); self.assertTrue(e.is_vargottama(0.0))
  self.assertEqual(e.navamsa_sign(3.34),1); self.assertFalse(e.is_vargottama(3.34))
  self.assertEqual(e.navamsa_sign(30.0),9)
 def test_voyage_rule_and_chart_rule_return_typed_states(self):
  start=e.swe.julday(2026,12,16,0,e.swe.GREG_CAL)
  v=e.indian_voyage_partial_state(start,39.9042,116.4074)
  self.assertIn("boat_rule_partial_candidate",v)
  c=e.indian_yatra_chart_v56(start,39.9042,116.4074)
  self.assertEqual(set(c["planet_houses"]),{"Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn"})
  self.assertTrue(all(1<=h<=12 for h in c["planet_houses"].values()))
  self.assertIn("partial_pass",c)

 def test_v11_9_tithi_filter_covers_both_pakshas(self):
  self.assertEqual(sorted(e.TITHI_EXCLUDED_TRAVEL),[1,4,6,8,9,12,14,15,19,21,23,24,27,29,30])
  self.assertNotIn(16,e.TITHI_EXCLUDED_TRAVEL)
  self.assertEqual(e.audit_yatra_discrete_rules()["v11_9_tithi_filter"]["allowed_count"],15)
 def test_v11_8_birth_tara_full_27_by_27(self):
  m=e.audit_yatra_discrete_rules()["v11_8_birth_tara"]
  self.assertEqual(m["domain_states"],729)
  self.assertEqual((m["forbidden_states"],m["allowed_states"]),(324,405))
  self.assertEqual(m["travel_candidate_stars_per_birth_chart"],{"4":6,"5":15,"6":6})
 def test_v11_11_daypart_full_162_state_table(self):
  m=e.audit_yatra_discrete_rules()["v11_11_daypart"]
  self.assertEqual((m["domain_states"],m["forbidden_states"],m["allowed_states"]),(162,23,139))
  self.assertEqual(m["forbidden_by_daypart"],{"forenoon":6,"midday":4,"afternoon":1,"first_night":3,"midnight":5,"end_night":4})
  self.assertTrue(all(e.indian_yatra_daypart_allowed(n,"midday") for n in e.YATRA_ALL_TIME_GOOD))
 def test_v11_13_pada_authority_variants(self):
  m=e.audit_yatra_discrete_rules()["v11_13_pada"]
  self.assertEqual((m["main_authority_forbidden"],m["ushanas_authority_forbidden"]),(12,16))
  self.assertFalse(e.indian_yatra_pada_allowed("Swati",4,"ushanas"))
  self.assertTrue(e.indian_yatra_pada_allowed("Swati",4,"main"))
  self.assertFalse(e.indian_yatra_pada_allowed("Chitra",3,"main"))
 def test_v11_24_full_5670_residue_domain(self):
  m=e.audit_yatra_discrete_rules()["v11_24_residue"]
  self.assertEqual(m["domain_states"],5670)
  self.assertEqual(m["pattern_counts"],{"all_nonzero":2789,"mod7_only":513,"mod8_only":436,"mod3_only":1404,"mod7_and_mod8":42,"mod7_and_mod3":255,"mod8_and_mod3":231,"all_three_zero":0})
 def test_v11_25_and_v11_26_full_residue_domains(self):
  m=e.audit_yatra_discrete_rules()
  self.assertEqual(m["v11_25_mod7"]["remainder_counts_1_to_7"],{"1":108,"2":108,"3":108,"4":108,"5":108,"6":108,"7":81})
  self.assertEqual(m["v11_25_mod7"]["mahādala_unfavourable"],189)
  self.assertEqual(m["v11_25_mod7"]["wandering"],216)
  self.assertEqual(m["v11_26_himvara_mod9"]["domain_states"],76545)
  self.assertEqual(set(m["v11_26_himvara_mod9"]["remainder_counts_euclidean_0_to_8"].values()),{8505})
  self.assertEqual(m["v11_26_himvara_mod9"]["euclidean_remainder_7_favourable"],8505)
  self.assertEqual(m["v11_26_himvara_mod9"]["one_based_remainder_7_favourable"],8505)
  self.assertTrue(m["v11_26_himvara_mod9"]["remainder_7_mask_invariant"])
if __name__=="__main__": unittest.main()
