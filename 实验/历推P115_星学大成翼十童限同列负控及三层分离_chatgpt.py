#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P115 | historical juvenile-limit holdout, not a natal mingdu validation.

Text: 《星學大成》四庫本卷03 <起大限>: 八月十四、日巳宮翼十度、
十三歲出童限入寅; no birth year, hour, birthplace or verified natal degree.
Grid: P113's SECONDARY 4x30 transcription of 《授時過宮度圖》,
NOT a 360-cell collation of primary glyphs. Use only 巳 and 丑 rows.
Independent secondary computational note: old-red continuous output
is 斗16.2..16.8 in 丑, interpreted at 丑斗3 as a 15-year limit.
All cross-source model substitutions are conditional; no parameter tuning.
"""
from decimal import Decimal as D
from math import ceil, floor
import json
import unittest

BRANCHES = '子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥'.split()
SOURCE_TEXT = 'https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷03'
SECONDARY = 'https://lhttjdr.github.io/calendar/docs/folk/qizheng'
PRIMARY_FACSIMILE = 'https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/45'
RECORDED = {'month':8, 'day':14, 'sun_house':'巳', 'sun_mansion':'翼',
            'sun_degree':10, 'juvenile_limit_age':13, 'entered_limit_house':'寅',
            'absolute_year':None, 'birth_hour':None, 'birthplace':None,
            'recorded_minggong':None, 'recorded_mingdu':None}
# TRANSCRIBED secondary matrix from P113, columns 1-30 in printed order.
ROWS = {
    '巳': [('轸',n) for n in range(9,0,-1)] + [('翼',n) for n in range(19,0,-1)] + [('张',16),('张',15)],
    '丑': [('女',1),('女',0)] + [('牛',n) for n in range(6,-1,-1)] + [('斗',n) for n in range(23,2,-1)],
}
BOOK_LIMIT_AGES = (13,23,33,48,57,64,75)
BOOK_LIMIT_HOUSES = ('寅','卯','辰','巳','午','未','申')
SECONDARY_BAILIU = (13,23,34,49,57,64,75)
OLD_RED_SECONDARY_DOUDU_RANGE = (D('16.2'),D('16.8'))
CONDITIONAL_CHOU_START_DOU = D(3)


def locate(house, star, degree):
    if house not in ROWS: raise NotImplementedError('secondary grid only covers 巳/丑 here')
    locations = [col for col, cell in enumerate(ROWS[house],1) if cell==(star,degree)]
    if len(locations)!=1: raise ValueError('unavailable or ambiguous cell')
    return locations[0]


def at(house, col):
    if house not in ROWS: raise NotImplementedError('source house not transcribed')
    if not isinstance(col,int) or not 1<=col<=30: raise ValueError('column outside 1..30')
    return ROWS[house][col-1]


def year_by_grid_column(col):
    if not isinstance(col,int) or not 1<=col<=30: raise ValueError('column outside 1..30')
    return 10 + ceil((31-col)/3)


def age_by_continuous_offset(palace_offset):
    value = D(palace_offset)
    if not D(0)<=value<D(30): raise ValueError('palace offset outside [0,30)')
    return 11 + floor(value/D(3))


def reverse_minggong_hour(solar_house, assumed_minggong):
    """Counterfactual inverse only; NEVER overwrite the book's missing hour."""
    if solar_house not in BRANCHES or assumed_minggong not in BRANCHES:
        raise ValueError('invalid branch')
    hour = (BRANCHES.index(solar_house)+3-BRANCHES.index(assumed_minggong))%12
    return BRANCHES[hour]


def frozen_lookup():
    src_col=locate('巳',RECORDED['sun_mansion'],RECORDED['sun_degree'])
    # The book says entry into 寅 at thirteen; previous 丑 is only an inference.
    target=at('丑',src_col)
    return {'source_col':src_col, 'target_palace_assumed':'丑',
            'target_at_same_column':target,'age_from_secondary_grid':year_by_grid_column(src_col),
            'book_age':RECORDED['juvenile_limit_age'],
            'residual_years':year_by_grid_column(src_col)-RECORDED['juvenile_limit_age']}


def candidate_13_columns():
    return [col for col in range(1,31) if year_by_grid_column(col)==13]


def red_continuous_secondary_limit():
    # Earlier independent scholar's computation 斗16.2..斗16.8,
    # converted to offset from the *assumed* 丑宫斗3 boundary; not a new ephemeris.
    offsets=tuple(v-CONDITIONAL_CHOU_START_DOU for v in OLD_RED_SECONDARY_DOUDU_RANGE)
    return {'old_red_dou_degree_bounds':OLD_RED_SECONDARY_DOUDU_RANGE,
            'palace_offsets':offsets,
            'age_at_bounds':tuple(age_by_continuous_offset(v) for v in offsets)}


def audit():
    result=frozen_lookup()
    result.update({
        'age_13_columns':[(c,at('丑',c)) for c in candidate_13_columns()],
        'age_after_plus_one_column':year_by_grid_column(result['source_col']+1),
        'minimum_positive_shift_to_13':min(c-result['source_col'] for c in candidate_13_columns() if c>result['source_col']),
        'old_red_continuous_secondary_age':red_continuous_secondary_limit()['age_at_bounds'],
        'limit_ages_text':BOOK_LIMIT_AGES,
        'limit_ages_bailiu_secondary':SECONDARY_BAILIU,
        'differing_limit_houses':[h for h,a,b in zip(BOOK_LIMIT_HOUSES,BOOK_LIMIT_AGES,SECONDARY_BAILIU) if a!=b],
        'birth_year_attested':RECORDED['absolute_year'],
        'birth_hour_attested':RECORDED['birth_hour'],
        'counterfactual_birth_hour_if_minggong_chou':reverse_minggong_hour('巳','丑'),
        'counterfactual_hour_is_historical_birth_hour':False,
        'calculation_category':'CHILDHOOD_LIMIT_NOT_NATAL_DEGREE_EXAMPLE',
        'degree_rule_P114':'UNCHANGED',
        'primary_image_360_cells_glyph_collated':0,
        'independent_complete_birth_chart_E3':'OPEN',
        'remote_CI':'NOT_RUN'
    })
    return result


class P115Tests(unittest.TestCase):
    def test_source_has_no_absolute_year(self): self.assertIsNone(RECORDED['absolute_year'])
    def test_source_has_no_hour(self): self.assertIsNone(RECORDED['birth_hour'])
    def test_source_has_no_birthplace(self): self.assertIsNone(RECORDED['birthplace'])
    def test_source_has_no_mingdu(self): self.assertIsNone(RECORDED['recorded_mingdu'])
    def test_source_has_no_minggong(self): self.assertIsNone(RECORDED['recorded_minggong'])
    def test_original_recorded_age(self): self.assertEqual(RECORDED['juvenile_limit_age'],13)
    def test_original_sun_location(self): self.assertEqual((RECORDED['sun_house'],RECORDED['sun_mansion'],RECORDED['sun_degree']),('巳','翼',10))
    def test_grid_rows_are_secondary(self): self.assertEqual([len(ROWS[n]) for n in ('巳','丑')],[30,30])
    def test_si_column19(self): self.assertEqual(locate('巳','翼',10),19)
    def test_chou_column19(self): self.assertEqual(at('丑',19),('斗',14))
    def test_chou_column20(self): self.assertEqual(at('丑',20),('斗',13))
    def test_chou_column21(self): self.assertEqual(at('丑',21),('斗',12))
    def test_chou_column22(self): self.assertEqual(at('丑',22),('斗',11))
    def test_chou_column24(self): self.assertEqual(at('丑',24),('斗',9))
    def test_age_col19(self): self.assertEqual(year_by_grid_column(19),14)
    def test_age_col20(self): self.assertEqual(year_by_grid_column(20),14)
    def test_age_col21(self): self.assertEqual(year_by_grid_column(21),14)
    def test_age_col22(self): self.assertEqual(year_by_grid_column(22),13)
    def test_age_col23(self): self.assertEqual(year_by_grid_column(23),13)
    def test_age_col24(self): self.assertEqual(year_by_grid_column(24),13)
    def test_13_columns(self): self.assertEqual(candidate_13_columns(),[22,23,24])
    def test_no_plus_one_fix(self): self.assertEqual(audit()['age_after_plus_one_column'],14)
    def test_minimum_three_shift(self): self.assertEqual(audit()['minimum_positive_shift_to_13'],3)
    def test_negative_one_year_holdout(self): self.assertEqual(frozen_lookup()['residual_years'],1)
    def test_red_continuous_lower_offset(self): self.assertEqual(red_continuous_secondary_limit()['palace_offsets'][0],D('13.2'))
    def test_red_continuous_upper_offset(self): self.assertEqual(red_continuous_secondary_limit()['palace_offsets'][1],D('13.8'))
    def test_red_continuous_age15(self): self.assertEqual(red_continuous_secondary_limit()['age_at_bounds'],(15,15))
    def test_continuous_13_interval(self):
        self.assertEqual([age_by_continuous_offset(D(v)) for v in ('6','8.99','9','13.2')],[13,13,14,15])
    def test_conditional_chou_hour(self): self.assertEqual(reverse_minggong_hour('巳','丑'),'未')
    def test_hour_not_attested(self): self.assertFalse(audit()['counterfactual_hour_is_historical_birth_hour'])
    def test_year_sequence_from_book(self): self.assertEqual(BOOK_LIMIT_AGES,(13,23,33,48,57,64,75))
    def test_book_limit_progression(self): self.assertEqual([b-a for a,b in zip(BOOK_LIMIT_AGES,BOOK_LIMIT_AGES[1:])],[10,10,15,9,7,11])
    def test_bailiu_differing_houses(self): self.assertEqual(audit()['differing_limit_houses'],['辰','巳'])
    def test_category_not_mingdu(self): self.assertEqual(audit()['calculation_category'],'CHILDHOOD_LIMIT_NOT_NATAL_DEGREE_EXAMPLE')
    def test_no_model_update(self): self.assertEqual(audit()['degree_rule_P114'],'UNCHANGED')
    def test_unknown_house_rejected(self):
        with self.assertRaises(NotImplementedError):at('亥',3)
    def test_bad_col_rejected(self):
        with self.assertRaises(ValueError):at('巳',31)
    def test_unknown_star_rejected(self):
        with self.assertRaises(ValueError):locate('巳','角',1)
    def test_out_of_range_rejected(self):
        with self.assertRaises(ValueError):age_by_continuous_offset(D(30))
    def test_no_full_glyph_claim(self): self.assertEqual(audit()['primary_image_360_cells_glyph_collated'],0)
    def test_no_historical_birth_chart(self): self.assertEqual(audit()['independent_complete_birth_chart_E3'],'OPEN')
    def test_no_remote_ci(self): self.assertEqual(audit()['remote_CI'],'NOT_RUN')


if __name__ == '__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:
        print(json.dumps(audit(),ensure_ascii=False,indent=2,default=str))
