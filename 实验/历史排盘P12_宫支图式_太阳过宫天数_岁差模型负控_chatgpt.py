#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P12 falsifiable reconstruction of separate zodiac/station/branch registers.

Sources: Kobayashi 2019, Historia Scientiarum 29(1), pp. 11-13 figs 1-2,
Table 2 p11, pp 13-19 (Huihui lifa stellar precession and solar month lengths);
received T1308 七曜攘災決卷中 colophon dated 長保元年 999 and added
method notes, at https://tripitaka.zensoul.org/T/T1308/2 .

This is an operator/type-level test, NOT an original ancient astrology chart.
Figs 1-2 are published scholarly facsimiles/reprints, not original autograph.
A branch written at the border of a sign is NOT a physically computed 15 deg
sidereal offset: exactly 15 is a conditional graphical midpoint-to-border gap.
The Huihui daily-count table is 365-day base scheme; no historical leap-day
rule or complete solar eccentric ephemeris has been re-created here.
"""
from __future__ import annotations
from fractions import Fraction
from math import atan2, cos, sin, radians, degrees, pi, fmod, isclose
import argparse, json, unittest

SIGNS=('白羊','金牛','双子','巨蟹','狮子','室女','天秤','天蝎','人马','摩羯','宝瓶','双鱼')
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
# Kobayashi 2019 p11 Table 2 (signs at equal ecliptic width 30deg)
HUIHUI_SOLAR_DAYS=(31,31,31,32,31,31,30,30,29,29,30,30)

SOURCE_CLASSES={
    'T1299_new_revised_figure':{'type':'border-labelled branching', 'source':'Xiuyaojing 新修十二宫图 reproduced in Kobayashi 2019 fig.1 p12', 'level':'scholarly reproduction of received Japanese sutra witness'},
    'T1308_figure':{'type':'in-sector branching', 'source':'Qiyao Rangzaijue 七曜攘灾决 reproduced in Kobayashi 2019 fig.2 p13','level':'reproduction of received classical figure, not autographic 8th-century manuscript'},
    'JPN_1113_1268':{'type':'in-sector branching', 'source':'Kobayashi 2019 p12 fn23 citing Yano Mikkyo Senseijutsu 2013 pp193/195','level':'scholar explicit comparison; historic exact 1268 natal sign glyph not seen'},
    'HUIHUI_CHINESE':{'type':'compound sign-branch names','source':'Kobayashi 2019 p11 Table2 / Huihui lifa','level':'Ming source through modern critical history'},
    'T1308_999_NOTE':{'type':'birth-time house operator description', 'source':'T1308 卷中 accepted text post-table dated 長保元年三月五日, 999','level':'dated embedded commentary within received text, not 8th-c autograph'},
}

def branch_for_compound_sign(sign_index:int)->str:
    if not 0<=sign_index<12: raise ValueError('sign index 0..11')
    return BRANCHES[(10-sign_index)%12]

def border_gap_to_sign_center(sign_index:int, edge:str)->float:
    """Geometry only: angular separation from 30deg sign midpoint to its rim."""
    if not 0<=sign_index<12 or edge not in ('leading','trailing'):raise ValueError('bad sign/edge')
    middle=sign_index*30+15
    end=sign_index*30 if edge=='leading' else sign_index*30+30
    return abs(end-middle)

def right_ascension(lam_deg:float, epsilon_deg:float)->float:
    """Simple ecliptic=>equatorial longitude conversion, modulo 360."""
    la,ep=radians(lam_deg),radians(epsilon_deg)
    return degrees(atan2(cos(ep)*sin(la),cos(la)))%360

def forward_angle(a:float,b:float)->float:return (b-a)%360

def ra_interval(start_lambda:float,eps:float)->float:
    return forward_angle(right_ascension(start_lambda,eps),right_ascension(start_lambda+30,eps))

def obliquity_only_opposition_max_error(eps:float)->float:
    # For any obliquity, RA(lambda+180)=RA(lambda)+180; opposite
    # ecliptic arcs thus have exactly equal widths in RA. If uniform
    # right ascension speed were the ONLY source of unequal times,
    # opposed solar-month durations must be the same.
    return max(abs(ra_interval(30*i,eps)-ra_interval(30*(i+6),eps)) for i in range(6))

def huihui_opposition_differences()->tuple[int,...]:
    return tuple(HUIHUI_SOLAR_DAYS[i]-HUIHUI_SOLAR_DAYS[i+6] for i in range(6))

def precession_rate_huihui()->Fraction:
    # Source ancient text: 各像经度，每五年加四分 -- 4' every 5 yr.
    # Minutes are of one 360-degree sign angle, NOT sexagesimal month minutes.
    return Fraction(4,5*60)   # degree/year = 1/75

def precession_change(start_year:int,end_year:int)->Fraction:
    return precession_rate_huihui()*(end_year-start_year)

def layer_agreement(sign_index:int)->dict:
    sign=SIGNS[sign_index]
    branch=branch_for_compound_sign(sign_index)
    return {'sign':sign,'sign_index':sign_index,'Huihui_compound_branch':branch,
            'T1308_in_same_sector':'branch located inside sign sector (historically depicted)',
            'T1299_border_position':'branch located on sign border (historically depicted)',
            'geometric_midpoint_to_border_deg':15,
            'historical_physical_offset_inferred':None}

def report()->dict:
    opposite=huihui_opposition_differences()
    return {'round':'P12','historical_diagram_sources':SOURCE_CLASSES,
       'locked_compound_arcs':[layer_agreement(i) for i in range(12)],
       'geometric_test':{'all_12_branch_midpoint_to_nearest_border_deg':
                            [border_gap_to_sign_center(i,'leading') for i in range(12)],
                          'boundary_vs_sector_is_display_mode_not_proven_ecliptic_zero_change':True},
       'solar_unequal_30deg_signs':{'day_counts_by_zodiac':dict(zip(SIGNS,HUIHUI_SOLAR_DAYS)),
          'year_total_days':sum(HUIHUI_SOLAR_DAYS),'first_6_days':sum(HUIHUI_SOLAR_DAYS[:6]),
          'opposite_6_days':sum(HUIHUI_SOLAR_DAYS[6:]),
          'opposition_day_differences':list(opposite),
          'max_anti_symmetric_difference_days':max(abs(x) for x in opposite),
          'fastest_to_slowest_mean_solar_angular_speed_ratio':'32/29 (approx %.4f)'%(32/29),
          'pure_uniform_RA_with_obliquity_explanation':'REJECTED: opposite 30deg arcs have identical RA widths at any fixed obliquity',
          'not_done':'Reproducing one historical century of full solar ephemeris or leap-year algorithm'},
       'precession':{'historical_rate':'4 arcminutes / 5 years = 1 degree / 75 years',
          '930_to_999_deg':float(precession_change(930,999)),
          '930_to_1569_deg':float(precession_change(930,1569)),
          '999_to_1569_deg':float(precession_change(999,1569)),
          'years_to_move_15deg':int(Fraction(15,1)/precession_rate_huihui()),
          'rate_is_for':'fixed-star images relative to tropical signs, NOT migrating Aries vernal point itself'},
       '999_commentary':{'note':'長保元年三月五日',
         'birth_time_passage':'以所生時所在宮，充後卯時上宮，以則為本命宮',
         'operator_type':'time-dependent house mapping; formula/zero are NOT fully reconstructible from quotation',
         'month_sign_passage':'春分（二月中）奎三度……白羊宮內……有差三度……',
         'uncertain':'three-degree offset unit and object need version/punctuation check, cannot force 15deg'},
       'independent_observation_gates':{'877_SP6_male_female_glyph':None,
          '1268_JPN_original_natal_house_glyph':None,
          '978_S612_small_luck_male_female_seed_original_folio':None,
          'evidence':'E1 math + E2 edited text and paper screenshots, NO NEW E3 or E5'},
       'category_safety':['NEVER treat branch-on-border as branch-in-sector',
          'NEVER convert printed 15deg geometry into proven historical zodiac longitude',
          'NEVER equate ecliptic tropical sign and sidereal star/image when precession matters',
          'NEVER treat 999 commentary as 8th-century original words',
          'NEVER assign a Japanese 1268 personal natal sign without original glyph']}

class P12Tests(unittest.TestCase):
    def test_01_all_12_unique_compound_codes(self):
        self.assertEqual(len({branch_for_compound_sign(i) for i in range(12)}),12)
    def test_02_aries_xu(self):self.assertEqual(branch_for_compound_sign(0),'戌')
    def test_03_scorpio_mao(self):self.assertEqual(branch_for_compound_sign(7),'卯')
    def test_04_libra_chen(self):self.assertEqual(branch_for_compound_sign(6),'辰')
    def test_05_correspondence_inverse_orientation(self):
        self.assertEqual([branch_for_compound_sign(i) for i in range(12)],list('戌酉申未午巳辰卯寅丑子亥'))
    def test_06_borders_15_each_side(self):
        for i in range(12):
            self.assertEqual(border_gap_to_sign_center(i,'leading'),15)
            self.assertEqual(border_gap_to_sign_center(i,'trailing'),15)
    def test_07_not_equal_operator_types(self):
        self.assertNotEqual(SOURCE_CLASSES['T1299_new_revised_figure']['type'],SOURCE_CLASSES['T1308_figure']['type'])
    def test_08_year_365(self):self.assertEqual(sum(HUIHUI_SOLAR_DAYS),365)
    def test_09_all_signs_are_30deg_not_30days(self):
        self.assertIn(29,HUIHUI_SOLAR_DAYS)
        self.assertIn(32,HUIHUI_SOLAR_DAYS)
    def test_10_cancer_32_capricorn_29(self):
        self.assertEqual((HUIHUI_SOLAR_DAYS[3],HUIHUI_SOLAR_DAYS[9]),(32,29))
    def test_11_first_half_vs_second_half_9_days(self):
        self.assertEqual((sum(HUIHUI_SOLAR_DAYS[:6]),sum(HUIHUI_SOLAR_DAYS[6:])),(187,178))
    def test_12_six_opposite_pair_differences(self):
        self.assertEqual(huihui_opposition_differences(),(1,1,2,3,1,1))
    def test_13_no_opposite_day_count_pair_equal(self):
        self.assertTrue(all(d!=0 for d in huihui_opposition_differences()))
    def test_14_obliquity_only_opposition_symmetric_0_10_23_30_40(self):
        for tilt in (0,10,23.44,30,40):
            self.assertLess(obliquity_only_opposition_max_error(tilt),1e-10)
    def test_15_impossible_to_reproduce_3day_asym_from_ra_projection(self):
        self.assertGreater(max(abs(x) for x in huihui_opposition_differences()),2)
        self.assertLess(obliquity_only_opposition_max_error(23.44),1e-10)
    def test_16_precession_rate_1over75(self):self.assertEqual(precession_rate_huihui(),Fraction(1,75))
    def test_17_precession_639_years_8_52(self):self.assertEqual(precession_change(930,1569),Fraction(213,25))
    def test_18_graphical_15_never_precession_930_1569(self):
        self.assertNotEqual(precession_change(930,1569),Fraction(15))
    def test_19_1125years_for_15(self):self.assertEqual(Fraction(15)/precession_rate_huihui(),1125)
    def test_20_999_note_not_eighth_c(self):
        self.assertIn('999',SOURCE_CLASSES['T1308_999_NOTE']['source'])
    def test_21_no_japan_natal_fabrication(self):
        self.assertIsNone(report()['independent_observation_gates']['1268_JPN_original_natal_house_glyph'])
    def test_22_877_gender_still_unread(self):
        self.assertIsNone(report()['independent_observation_gates']['877_SP6_male_female_glyph'])
    def test_23_inexact_15_never_transmitted_as_physical(self):
        self.assertTrue(all(x['historical_physical_offset_inferred'] is None for x in report()['locked_compound_arcs']))
    def test_24_deterministic_and_source_paper(self):
        self.assertEqual(json.dumps(report(),sort_keys=True),json.dumps(report(),sort_keys=True))
        self.assertTrue('Qiyao' in SOURCE_CLASSES['T1308_figure']['source'])

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--test',action='store_true');v=a.parse_args()
    if v.test:unittest.main(argv=['P12'],verbosity=2)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
