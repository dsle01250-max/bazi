#!/usr/bin/env python3
# coding: utf-8
"""P109. Conditional dual-epoch, triple-anchor and local two-edge anomaly audit.
Not a verified 1672/1684 facsimile collation or natal chart reconstruction.
"""
import json
import unittest

ARC_MIN_PER_HOUSE = 1800
ARC_SECONDS_PER_MINUTE = 60
PRECESSION_SECONDS_YEAR = 51
YEARS = 1684 - 1672
SOURCE_1672 = {'尾': (11, 10, 44), '箕': (11, 26, 20), '斗': (0, 5, 40)}
QUOTED_1684 = {'尾': (11, 10, 54), '箕': (11, 26, 50), '斗': (0, 5, 50)}
# SOURCE_1672: Shidian public e-transcription 《新製靈臺儀象志》卷十一.
# 1684 尾/箕: 《日下舊聞考》卷001 / 《盛京通志》卷22,
# both quote 《歷象考成》, shared lineage, not independent astronomy.
# 1684 斗: 《歷象考成》表卷十四 explicit example.
# Nothing here is a full-resolution original-plate transcription.

def angle_minutes(entry):
    h,d,m = entry
    if h not in range(12) or d not in range(30) or m not in range(60):
        raise ValueError('invalid zodiac house entry')
    return h*ARC_MIN_PER_HOUSE + d*60 + m

def ring(a, b):
    return (b-a)%(360*60)

def width_at(year, from_name, to_name):
    table = SOURCE_1672 if year == 1672 else QUOTED_1684 if year == 1684 else None
    if table is None: raise ValueError('year must be 1672 or 1684')
    return ring(angle_minutes(table[from_name]), angle_minutes(table[to_name]))

def transcribed_year_shift(name):
    return ring(angle_minutes(SOURCE_1672[name]),angle_minutes(QUOTED_1684[name]))

def precession_seconds():
    return YEARS * PRECESSION_SECONDS_YEAR

def possible_1684_trunc_minutes(name):
    # Both 1672 printed and 1684 printed floor-to-minute; 1672 latent
    # reading is in [M,M+60) seconds, so after +612 seconds, print may
    # be M+10 or M+11 arcmin. These are possibilities, NOT probabilities.
    x=angle_minutes(SOURCE_1672[name])
    start=x*60+precession_seconds()
    end=(x+1)*60+precession_seconds()
    return (start//60, (end-1)//60)

def expected_exact_minute_shift(name):
    # Explicit toy assumption: 1672 e-transcribed minute values are exact.
    return (angle_minutes(SOURCE_1672[name])*60+precession_seconds())//60

def hypothesis_gate():
    return {
        'simple_uniform_precession_quoted_1684':'REJECT_FOR_JI_UNDER_FLOOR_MINUTE_BOUNDS',
        'single_Ji_field_shift':'EXPLAINS_TWO_COMPENSATED_EDGE_RESIDUALS_NOT_CAUSE',
        'original_1684_Ji_glyph':'UNVERIFIED',
        'original_1672_glyphs':'UNVERIFIED',
        'independent_astrometric_E3':'OPEN',
        'ancient_person_natal_degree_E3':'OPEN',
        'remote_CI':'NOT_RUN'
    }

def boundary_case():
    # Synthetic coordinate falls strictly between predicted and cited Ji marks.
    v = 11*ARC_MIN_PER_HOUSE + 26*60 + 40
    baseline_ji = 11*ARC_MIN_PER_HOUSE + 26*60 + 30
    quoted_ji = angle_minutes(QUOTED_1684['箕'])
    return {'synthetic_longitude':'十一宫26°40′',
            'using_simple_transmission':'箕' if v>=baseline_ji else '尾',
            'using_1684_quote':'箕' if v>=quoted_ji else '尾',
            'historical_natal_method_confirmed':False}

class P109Tests(unittest.TestCase):
    def test_years(self):self.assertEqual(YEARS,12)
    def test_precession(self):self.assertEqual(precession_seconds(),612)
    def test_to_minutes_wei(self):self.assertEqual(angle_minutes(SOURCE_1672['尾'])%1800,644)
    def test_to_minutes_ji(self):self.assertEqual(angle_minutes(SOURCE_1672['箕'])%1800,1580)
    def test_to_minutes_dou(self):self.assertEqual(angle_minutes(SOURCE_1672['斗'])%1800,340)
    def test_width_1672_wei_ji(self):self.assertEqual(width_at(1672,'尾','箕'),936)
    def test_width_1684_wei_ji(self):self.assertEqual(width_at(1684,'尾','箕'),956)
    def test_width_1672_ji_dou(self):self.assertEqual(width_at(1672,'箕','斗'),560)
    def test_width_1684_ji_dou(self):self.assertEqual(width_at(1684,'箕','斗'),540)
    def test_width_wei_dou_1672(self):self.assertEqual(width_at(1672,'尾','斗'),1496)
    def test_width_wei_dou_1684(self):self.assertEqual(width_at(1684,'尾','斗'),1496)
    def test_edge_plus20(self):self.assertEqual(width_at(1684,'尾','箕')-width_at(1672,'尾','箕'),20)
    def test_edge_minus20(self):self.assertEqual(width_at(1684,'箕','斗')-width_at(1672,'箕','斗'),-20)
    def test_edge_sum_zero(self):self.assertEqual(sum(width_at(1684,a,b)-width_at(1672,a,b) for a,b in [('尾','箕'),('箕','斗')]),0)
    def test_wei_shift(self):self.assertEqual(transcribed_year_shift('尾'),10)
    def test_ji_shift(self):self.assertEqual(transcribed_year_shift('箕'),30)
    def test_dou_shift(self):self.assertEqual(transcribed_year_shift('斗'),10)
    def test_exact_model_wei(self):self.assertEqual(expected_exact_minute_shift('尾')%1800,654)
    def test_exact_model_ji(self):self.assertEqual(expected_exact_minute_shift('箕')%1800,1590)
    def test_exact_model_dou(self):self.assertEqual(expected_exact_minute_shift('斗')%1800,350)
    def test_ji_quote_diff20(self):self.assertEqual(angle_minutes(QUOTED_1684['箕'])-expected_exact_minute_shift('箕'),20)
    def test_wei_floor_bounds(self):self.assertEqual(possible_1684_trunc_minutes('尾'),(angle_minutes(SOURCE_1672['尾'])+10,angle_minutes(SOURCE_1672['尾'])+11))
    def test_ji_floor_bounds(self):self.assertEqual(possible_1684_trunc_minutes('箕'),(angle_minutes(SOURCE_1672['箕'])+10,angle_minutes(SOURCE_1672['箕'])+11))
    def test_dou_floor_bounds(self):self.assertEqual(possible_1684_trunc_minutes('斗'),(angle_minutes(SOURCE_1672['斗'])+10,angle_minutes(SOURCE_1672['斗'])+11))
    def test_quote_wei_possible(self):self.assertIn(angle_minutes(QUOTED_1684['尾']),possible_1684_trunc_minutes('尾'))
    def test_quote_dou_possible(self):self.assertIn(angle_minutes(QUOTED_1684['斗']),possible_1684_trunc_minutes('斗'))
    def test_quote_ji_impossible(self):self.assertNotIn(angle_minutes(QUOTED_1684['箕']),possible_1684_trunc_minutes('箕'))
    def test_conditional_ji_min_error(self):self.assertEqual(angle_minutes(QUOTED_1684['箕'])-possible_1684_trunc_minutes('箕')[1],19)
    def test_boundary_flip(self):self.assertNotEqual(boundary_case()['using_simple_transmission'],boundary_case()['using_1684_quote'])
    def test_boundary_baseline_ji(self):self.assertEqual(boundary_case()['using_simple_transmission'],'箕')
    def test_boundary_quote_wei(self):self.assertEqual(boundary_case()['using_1684_quote'],'尾')
    def test_no_natal_claim(self):self.assertFalse(boundary_case()['historical_natal_method_confirmed'])
    def test_fail_closed(self):self.assertEqual(hypothesis_gate()['independent_astrometric_E3'],'OPEN')
    def test_invalid_year(self):
        with self.assertRaises(ValueError): width_at(1628,'尾','箕')
    def test_invalid_degree(self):
        with self.assertRaises(ValueError):angle_minutes((0,30,0))
    def test_invalid_minute(self):
        with self.assertRaises(ValueError):angle_minutes((0,29,60))

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:
        print(json.dumps({'widths':{str(y):{a+'->'+b:width_at(y,a,b) for a,b in [('尾','箕'),('箕','斗'),('尾','斗')]} for y in (1672,1684)},'transcribed_shifts':{x:transcribed_year_shift(x) for x in SOURCE_1672},'gate':hypothesis_gate(),'boundary':boundary_case()},ensure_ascii=False,indent=2))
