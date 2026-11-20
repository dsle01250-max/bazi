#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P113: historical natal-degree 4x30 secondary grid and book-example holdout.

Primary facsimile located: Gujin Tushu Jicheng, Volume 468 (1700-1725),
DJVU page 45 (Art Dian vol. 569 授時過宮度圖); page 46 continuation.
The scan has been visually located but NOT independently collated in all
individual 360 tiny cells. The four rows below are TRANSCRIBED BY A MODERN
INDEPENDENT STUDY and expanded here for strict falsification, not E3.
https://lhttjdr.github.io/calendar/docs/folk/qizheng
Primary textual examples: Art Dian vol. 567 張果星宗一 安命度法/定限度法.
Do not silently shift a lookup by one column or mix 365.25 古度 with
Ming 1628 360°/60' and Qing 1684 ecliptic widths.
"""
import json
import math
import unittest

BRANCHES='子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥'.split()
SOURCE_IMAGE='https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/45'
SOURCE_TEXT='https://zh.wikisource.org/zh-hant/欽定古今圖書集成/博物彙編/藝術典/第567卷'
SECONDARY='https://lhttjdr.github.io/calendar/docs/folk/qizheng'
# Degree zero (初) explicitly retained only for the 丑 row; NOT a new mansion.
# Index 1 corresponds to printed column 一度, 30 to 三十度.
ROWS={
 '子': [('危',i) for i in range(11,0,-1)] + [('虚',i) for i in range(9,0,-1)] + [('女',i) for i in range(11,1,-1)],
 '丑': [('女',1),('女',0)] + [('牛',i) for i in range(6,-1,-1)] + [('斗',i) for i in range(23,2,-1)],
 '巳': [('轸',i) for i in range(9,0,-1)] + [('翼',i) for i in range(19,0,-1)] + [('张',16),('张',15)],
 '午': [('张',i) for i in range(14,0,-1)] + [('星',i) for i in range(6,0,-1)] + [('柳',i) for i in range(13,3,-1)],
}
GRID_ORIGIN='SECONDARY_TRANSCRIPTION_4_OF_12_HOUSES_NOT_PRIMARY_GLYPH_COLLATED'

# Two original book outputs (not independent full birth charts)
EXAMPLES=[
 ('虚',6,'午',('星',5)),
 ('女',3,'午',('柳',4)),
]
# Source 《張果星宗》定限度法, with original text obtained from Wikisource.
LIMIT_CASES=[
 ('星',5,15),('柳',3,11),('柳',4,11),('柳',5,11),
 ('张',11,20),('张',12,20),('张',13,20)
]

def minggong(sun_house,birth_hour):
    if sun_house not in BRANCHES or birth_hour not in BRANCHES: raise ValueError('invalid branch')
    return BRANCHES[(BRANCHES.index(sun_house)+3-BRANCHES.index(birth_hour))%12]

def at(house,col):
    if house not in ROWS: raise NotImplementedError('entire palace row not collated')
    if not isinstance(col,int) or col<1 or col>30:raise ValueError('column must be 1..30')
    return ROWS[house][col-1]

def find(house,name,degree):
    if house not in ROWS:raise NotImplementedError('entire palace row not collated')
    return [i for i,cell in enumerate(ROWS[house],start=1) if cell==(name,degree)]

def look_same_column(source_house,source_star,degree,dest_house):
    matches=find(source_house,source_star,degree)
    if len(matches)!=1:raise ValueError('missing/ambiguous star-degree')
    col=matches[0]
    return {'source_col':col,'destination_col':col,'destination':at(dest_house,col)}

def floor_age_at_column(col):
    if col not in range(1,31):raise ValueError(col)
    # Secondary reconstruction: 30..28 => 11 years, 27..25 =>12, etc.
    return 10+math.ceil((31-col)/3)

def limit_result(star,degree,expected_age):
    cols=find('午',star,degree)
    return {'star':star,'degree':degree,'columns':cols,
            'predicted_age':floor_age_at_column(cols[0]) if len(cols)==1 else None,
            'printed_age':expected_age,
            'status':'MATCH' if len(cols)==1 and floor_age_at_column(cols[0])==expected_age
                     else 'OUT_OF_ROW' if not cols else 'DISCORDANT'}

def audit():
    ancient=[]
    for star,d,house,expected in EXAMPLES:
        x=look_same_column('子',star,d,house)
        cols=find(house,*expected)
        ancient.append({'sun':f'{star}{d}','reported':f'{expected[0]}{expected[1]}',
           'same_col':x['destination'],'source_column':x['source_col'],
           'reported_column':cols[0] if len(cols)==1 else None,
           'column_gap':cols[0]-x['source_col'] if len(cols)==1 else None})
    holds=[limit_result(*e) for e in LIMIT_CASES]
    return {
       'primary_original_scan':SOURCE_IMAGE,'source_567':SOURCE_TEXT,
       'transcription_secondary':SECONDARY,
       'palaces_collated_secondary':sorted(ROWS),'cells_secondary':sum(map(len,ROWS.values())),
       'primary_glyph_cells_collated':0,'primary_image_page_identified':45,
       'original_example_checks':ancient,
       'out_of_example_limit_cases':holds,
       'limit_matched':sum(c['status']=='MATCH' for c in holds),
       'limit_discordant':sum(c['status']=='DISCORDANT' for c in holds),
       'limit_out_of_row':sum(c['status']=='OUT_OF_ROW' for c in holds),
       'sexagenary_birth_years_recovered':0,
       'mingdu_engine_stage':'SECONDARY_GRID_PARTIAL_EXPERIMENT_ONLY',
       'historical_natal_E3':'OPEN','remote_CI':'NOT_RUN'}

class P113Tests(unittest.TestCase):
    def test_four_houses(self):self.assertEqual(len(ROWS),4)
    def test_120_secondary_cells(self):self.assertEqual(sum(map(len,ROWS.values())),120)
    def test_all_30(self):self.assertTrue(all(len(x)==30 for x in ROWS.values()))
    def test_no_fake_original_360(self):self.assertEqual(audit()['primary_glyph_cells_collated'],0)
    def test_scanned_page(self):self.assertTrue(SOURCE_IMAGE.endswith('/45'))
    def test_sun_zi_you(self):self.assertEqual(minggong('子','酉'),'午')
    def test_reverse_pairs(self):self.assertEqual({minggong('子',h) for h in BRANCHES},set(BRANCHES))
    def test_zi_col15(self):self.assertEqual(at('子',15),('虚',6))
    def test_zi_col16(self):self.assertEqual(at('子',16),('虚',5))
    def test_wu_col15(self):self.assertEqual(at('午',15),('星',6))
    def test_wu_col16(self):self.assertEqual(at('午',16),('星',5))
    def test_zi_col29(self):self.assertEqual(at('子',29),('女',3))
    def test_zi_col30(self):self.assertEqual(at('子',30),('女',2))
    def test_wu_col29(self):self.assertEqual(at('午',29),('柳',5))
    def test_wu_col30(self):self.assertEqual(at('午',30),('柳',4))
    def test_book_xu_same_col(self):self.assertEqual(look_same_column('子','虚',6,'午')['destination'],('星',6))
    def test_book_nu_same_col(self):self.assertEqual(look_same_column('子','女',3,'午')['destination'],('柳',5))
    def test_book_reported_xu_next_col(self):self.assertEqual(find('午','星',5),[16])
    def test_book_reported_nu_next_col(self):self.assertEqual(find('午','柳',4),[30])
    def test_both_one_col(self):self.assertEqual([x['column_gap'] for x in audit()['original_example_checks']],[1,1])
    def test_zi_cusp(self):self.assertEqual((at('子',30),at('丑',1)),(('女',2),('女',1)))
    def test_wu_early(self):self.assertEqual(at('午',1),('张',14))
    def test_wu_late(self):self.assertEqual(at('午',30),('柳',4))
    def test_si_late(self):self.assertEqual((at('巳',29),at('巳',30)),(('张',16),('张',15)))
    def test_chou_first_two(self):self.assertEqual((at('丑',1),at('丑',2)),(('女',1),('女',0)))
    def test_limit_star5(self):self.assertEqual(limit_result('星',5,15)['status'],'MATCH')
    def test_limit_liu4(self):self.assertEqual(limit_result('柳',4,11)['status'],'MATCH')
    def test_limit_liu5(self):self.assertEqual(limit_result('柳',5,11)['status'],'MATCH')
    def test_limit_liu3_outside(self):self.assertEqual(limit_result('柳',3,11)['status'],'OUT_OF_ROW')
    def test_limit_zhang11_conflict(self):self.assertEqual(limit_result('张',11,20)['status'],'DISCORDANT')
    def test_limit_zhang12(self):self.assertEqual(limit_result('张',12,20)['status'],'MATCH')
    def test_limit_zhang13(self):self.assertEqual(limit_result('张',13,20)['status'],'MATCH')
    def test_limit_totals(self):self.assertEqual((audit()['limit_matched'],audit()['limit_discordant'],audit()['limit_out_of_row']),(5,1,1))
    def test_no_360_glyphs(self):self.assertNotEqual(audit()['cells_secondary'],360)
    def test_unsupported_hall(self):
        with self.assertRaises(NotImplementedError):at('亥',1)
    def test_bad_col(self):
        with self.assertRaises(ValueError):at('子',31)
    def test_unlisted_mansion(self):
        with self.assertRaises(ValueError):look_same_column('子','角',1,'午')
    def test_not_historical_e3(self):self.assertEqual(audit()['historical_natal_E3'],'OPEN')
    def test_no_ci(self):self.assertEqual(audit()['remote_CI'],'NOT_RUN')

if __name__=='__main__':
    unittest.main(verbosity=1)
