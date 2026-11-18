#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P8 regression and anti-fabrication tests; standard-library unittest only.

Run: python 历史排盘引擎P8_测试与反例_chatgpt.py
Includes negative controls and source/status contract checks, not merely
positively matching examples. This is NOT an E3 historical blind test.
"""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

source=Path(__file__).with_name('历史排盘引擎P8_版本化字段契约_chatgpt.py')
spec=importlib.util.spec_from_file_location('p8_hist_engine',source)
p8=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=p8
spec.loader.exec_module(p8)

class P8Core(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chart=p8.p4071_s612()
        cls.fields={f['field_id']:f for f in cls.chart['fields']}

    def test_01_daycount(self):
        self.assertEqual(p8.julian_jdn(930,10,3),2061016)
        self.assertEqual(p8.day_stem_branch(930,10,3),'己巳')
        self.assertEqual(p8.day_stem_branch(1113,1,14),'戊申')
        self.assertEqual(p8.day_stem_branch(1113,1,15),'己酉')
        self.assertEqual(p8.day_stem_branch(1268,8,6),'丙午')

    def test_02_month_stem_978_later_version(self):
        self.assertEqual(p8.month_pillar('庚',9),'丙戌')
        self.assertEqual(p8.month_pillar('戊',6),'己未')
        self.assertEqual(p8.hour_pillar('己','申'),'壬申')
        self.assertEqual(self.fields['birth.hour_pillar_hypothesis']['status'],'unattested')

    def test_03_four_quarters_not_28_equal_lodges(self):
        from collections import Counter
        flat=[s for _,members in p8.T1299_QUARTERS for s,parts in members for _ in range(parts)]
        self.assertEqual(len(flat),108)
        self.assertEqual(set(Counter(flat).values()),{4})
        self.assertEqual(len(set(flat)),27)
        self.assertNotIn('牛',flat)
        self.assertEqual(p8.zodiac_for_lodge('房'),['天蝎'])
        self.assertEqual(p8.zodiac_for_lodge('尾'),['人马'])
        self.assertEqual(p8.zodiac_for_lodge('氐'),['天秤','天蝎'])
        self.assertEqual(p8.zodiac_for_lodge('角'),['室女','天秤'])
        with self.assertRaises(ValueError):p8.zodiac_for_lodge('牛')

    def test_04_zodiac_branch_and_house(self):
        result=p8.natal_whole_sign_houses('天蝎')
        self.assertEqual(len(result),12)
        self.assertEqual((result[0]['zodiac'],result[0]['branch']),('天蝎','卯'))
        self.assertEqual((result[6]['zodiac'],result[6]['branch']),('金牛','酉'))
        self.assertEqual((result[11]['zodiac'],result[11]['branch']),('天秤','辰'))
        self.assertEqual(p8.sign_to_branch('白羊'),'戌')
        self.assertEqual(len(set(row['branch'] for row in result)),12)

    def test_05_yearly_and_distinct_age40_domain(self):
        observed={1:'天蝎',40:'宝瓶',49:'天蝎',50:'人马',54:'白羊',57:'巨蟹',60:'天秤'}
        self.assertEqual({a:p8.year_progression('天蝎',a) for a in observed},observed)
        self.assertEqual(self.fields['annual.age_40.zodiac']['status'],'unattested')
        self.assertEqual(self.fields['annual.age_40.fixed_natal_branch']['status'],'separate_field')
        self.assertNotEqual(p8.year_progression('天蝎',40),'天蝎')

    def test_06_nine_palace_49_male_female_and_anomalies(self):
        self.assertEqual(p8.nine_palace(49,'男'),5)
        self.assertEqual(p8.nine_palace(49,'女'),7)
        self.assertEqual(p8.nine_palace(50,'男'),6)
        self.assertEqual(p8.nine_palace(50,'女'),6)
        self.assertEqual(self.fields['query.nine_palace']['status'],'conditional_match')
        self.assertEqual([x['age'] for x in self.chart['nine_palace_exception_ledger']],[11,20,30])
        self.assertTrue(all(x['status']=='counterexample' for x in self.chart['nine_palace_exception_ledger']))

    def test_07_minor_uses_gender_and_source_warning(self):
        self.assertEqual([p8.minor_luck(a,'男') for a in (1,50,57)],['丙寅','乙卯','壬戌'])
        self.assertEqual(self.fields['minor.age_50.branch']['status'],'conditional_match')
        alt={x['field_id']:x for x in p8.p4071_s612(sex='女')['fields']}
        self.assertEqual(alt['query.nine_palace']['calculated'],7)
        self.assertEqual(alt['minor.age_50.branch']['status'],'not_comparable_other_sex')
        self.assertIsNone(alt['minor.age_50.branch']['attested'])
        self.assertNotEqual(alt['minor.age_50.branch']['calculated'],'卯')

    def test_08_major_negative_control_not_hidden(self):
        self.assertEqual([p8.major_luck(a) for a in (5,50,54,55)],['丁亥','辛卯','辛卯','壬辰'])
        self.assertEqual(self.fields['major.age_54.strict']['status'],'counterexample')
        self.assertEqual(self.fields['major.age_54.strict']['calculated'],'卯')
        self.assertEqual(self.fields['major.age_54.strict']['attested'],'辰')
        self.assertEqual(self.fields['major.age_54.alternative_first_4']['status'],'conditional_match')

    def test_09_978_only_out_of_witness(self):
        x={f['field_id']:f for f in p8.p4071_s612(query_year=979)['fields']}
        self.assertEqual(x['query.nine_palace']['status'],'projection_outside_978_witness')
        self.assertIsNone(x['query.nine_palace']['attested'])
        self.assertEqual(x['query.birthday_year_age']['status'],'not_tested')

    def test_10_lunar_birthday_unknown_and_interval(self):
        self.assertEqual(self.fields['query.birthday_year_age']['status'],'not_tested')
        self.assertEqual(p8.birthday_year(978,8,1),48)
        self.assertEqual(p8.birthday_year(978,9,9),49)
        new={f['field_id']:f for f in p8.p4071_s612(query_lunar_month=8,query_lunar_day=1)['fields']}
        self.assertEqual(new['query.birthday_year_age']['calculated'],48)
        with self.assertRaises(ValueError):p8.p4071_s612(query_lunar_month=8)
        with self.assertRaises(ValueError):p8.birthday_year(978,13,1)

    def test_11_zero_modern_ephemeris_by_default(self):
        self.assertIsNone(self.fields['birth.true_ascendant']['calculated'])
        self.assertEqual(self.fields['birth.true_ascendant']['status'],'not_tested')
        for x in self.chart['fields']:
            self.assertIn('source_ids',x)
            self.assertTrue(x['source_ids'])
            self.assertTrue(set(x['source_ids']).issubset(self.chart['provenance']))
        self.assertFalse(self.chart['house_12_from_historical_Scorpio']['is_original_complete_wheel'])

    def test_12_japan_1113_no_chinese_override(self):
        case=p8.japan_archival_probe('1113')
        self.assertIsNone(case['computed_natal_house'])
        self.assertEqual(case['computed_natal_house_status'],'not_tested')
        self.assertEqual(case['historical_archival_fields']['recorded_natal_sign'],'天蝎')
        self.assertNotIn('S612',case['source_ids'])

    def test_13_japan_1268_original_natal_glyph_unknown(self):
        case=p8.japan_archival_probe('1268')
        self.assertIsNone(case['historical_archival_fields']['recorded_natal_sign'])
        self.assertIsNone(case['computed_natal_house'])
        self.assertEqual(case['computed_natal_house_status'],'not_tested')
        self.assertNotIn('巨蟹',json.dumps(case,ensure_ascii=False))

    def test_14_arabic_degree_operator_is_different_version(self):
        self.assertEqual(p8.arabic_degree_profection('摩羯',17,3),('白羊',17))
        self.assertEqual(p8.arabic_degree_profection('双鱼',15,3),('双子',15))
        with self.assertRaises(ValueError):p8.arabic_degree_profection('摩羯',31,3)
        self.assertEqual(self.chart['cross_tradition_interface']['Greek_Arabic_annual_profection']['historical_930_equivalence'],'NOT ESTABLISHED')

    def test_15_invalid_date_sex_and_transmission_overclaim(self):
        with self.assertRaises(ValueError):p8.julian_jdn(930,13,3)
        with self.assertRaises(ValueError):p8.p4071_s612(sex='未知')
        with self.assertRaises(ValueError):p8.p4071_s612(query_year=929)
        with self.assertRaises(ValueError):p8.index_of_stem_branch('甲丑')
        self.assertIn('NOT achieved',self.chart['evidence'])

    def test_16_deterministic_reconstruction(self):
        one=json.dumps(self.chart,ensure_ascii=False,sort_keys=True)
        two=json.dumps(p8.p4071_s612(),ensure_ascii=False,sort_keys=True)
        self.assertEqual(one,two)

    def test_17_explicit_temporal_register_offset_only(self):
        self.assertEqual(p8.shift_stem_branch('戊申',1),'己酉')
        self.assertEqual(p8.shift_stem_branch('乙卯',1),'丙辰')
        self.assertEqual(p8.sexagenary_from_month_start('乙未',21),'乙卯')
        with self.assertRaises(ValueError):
            p8.temporal_registers('乙卯','寅',2,'bad','bad')

    def test_18_1113_record_and_technical_days_are_separate(self):
        case=p8.japan_archival_probe('1113')
        h=case['historical_archival_fields']
        self.assertEqual(h['recorded_sexagenary_day'],'戊申')
        self.assertEqual(h['technical_sexagenary_day'],'己酉')
        self.assertEqual(h['technical_day_offset_from_record'],1)
        self.assertIn('Moon Sagittarius',h['day_register_resolution'])

    def test_19_ouyang_dawn_candidate_propagates_day_to_hour_stem(self):
        case=p8.song_ouyang_probe()
        self.assertEqual(case['record_layer']['calculated_record_sexagenary_day'],'乙卯')
        self.assertEqual(case['models']['same_day']['technical_hour_pillar'],'戊寅')
        self.assertEqual(case['models']['technical_plus_one_day']['technical_sexagenary_day'],'丙辰')
        self.assertEqual(case['models']['technical_plus_one_day']['technical_hour_pillar'],'庚寅')
        self.assertEqual(case['technical_chart_attested']['pillars'],['丁未','丁未','丙辰','庚寅'])

    def test_20_ouyang_is_not_promoted_to_blind_E3(self):
        case=p8.song_ouyang_probe()
        self.assertEqual(case['decision']['source_independence'],'UNRESOLVED')
        self.assertIn('NOT E3',case['decision']['evidence_grade'])
        self.assertEqual(case['decision']['historical_transmission_to_or_from_Japanese_Sukuyodo'],'NOT ESTABLISHED')
        self.assertIn('宋人阑入',case['boundary_text_candidate']['provenance_warning'])

    def test_21_hanzhen_record_day_is_jiazi(self):
        case=p8.song_hanzhen_probe()
        self.assertEqual(case['record_layer']['calculated_record_sexagenary_day'],'甲子')
        self.assertEqual(case['models']['same_day']['technical_hour_pillar'],'丙寅')

    def test_22_hanzhen_plus_one_is_counter_model(self):
        case=p8.song_hanzhen_probe()
        self.assertEqual(case['models']['technical_plus_one_day']['technical_sexagenary_day'],'乙丑')
        self.assertEqual(case['models']['technical_plus_one_day']['technical_hour_pillar'],'戊寅')
        self.assertIn('NOT_SUPPORTED',case['decision']['universal_plus_one_at_yin'])

    def test_23_hanzhen_identity_must_remain_unresolved(self):
        case=p8.song_hanzhen_probe()
        self.assertEqual(case['technical_chart_witness']['literal_identity_status'],'IMPOSSIBLE_AS_HAN_QI')
        self.assertEqual(case['technical_chart_witness']['Han_Zhen_identification'],'HIGH_CONFIDENCE_RECONSTRUCTION__TEXTUAL_EMENDATION_UNATTESTED')
        self.assertIn('NOT E3',case['decision']['evidence_grade'])

    def test_24_hour_stem_operator_can_be_disabled(self):
        x=p8.temporal_registers('戊申','丑',1,'sukuyodo','historical',hour_stem_operator=None)
        self.assertEqual(x['technical_sexagenary_day'],'己酉')
        self.assertIsNone(x['technical_hour_pillar'])
        self.assertIsNone(x['hour_stem_operator'])

    def test_25_unknown_hour_operator_rejected(self):
        with self.assertRaises(ValueError):
            p8.temporal_registers('甲子','寅',0,'x','x',hour_stem_operator='assume_same_everywhere')

if __name__=='__main__':
    unittest.main(verbosity=2)
