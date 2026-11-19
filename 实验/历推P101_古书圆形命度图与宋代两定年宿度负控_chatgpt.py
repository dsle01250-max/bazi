#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P101: original circular diagram, discrete vs old-degree units, and two
independently dated *textual* Song astronomy worked examples.

Sources are printed textual witnesses, NOT two independent observations:
  https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第567卷
  https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/28
  https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第571卷
  https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷23
  https://jsg.aks.ac.kr/dir/view?dataId=LIB_169178

P93's four 30-cell rows are SECONDARY transcriptions and are not verified
against the circular drawing in the surviving page. No claim that 30 cells
are 30 equal *old degrees*, no historical-person E3, no star computation.
"""
from dataclasses import dataclass, asdict
from fractions import Fraction
from collections import Counter
import json
import unittest
import sys

OLD_CIRCLE = Fraction(1461, 4)  # 365 1/4 old-degree units, not 360 modern degrees
MODERN_CIRCLE = Fraction(360)
PALACES = 12
SECONDARY_COLUMNS_PER_PALACE = 30
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
STEMS = '甲乙丙丁戊己庚辛壬癸'
CYCLE = tuple(STEMS[i%10]+BRANCHES[i%12] for i in range(60))

@dataclass(frozen=True)
class HistoricalExample:
    example_id: str
    era: str
    sexagenary_year: str
    absolute_year: int
    lunar_month: int
    lunar_day: int
    observed_text: tuple
    source_family: str
    independent_ephemeris_checked: bool=False
    is_natal_chart: bool=False

DATED_TEXTS = (
    HistoricalExample('SHAOXING_JIAYIN_1134_11_NEW','绍兴','甲寅',1134,11,1,
         ('朔夜半日在斗一度','朔夜半月在斗四度'), 'SONG_SCHOOL_QUOTED_ASTRONOMY'),
    HistoricalExample('JIADING_XINWEI_1211_01_NEW','嘉定','辛未',1211,1,1,
         ('太阳前月十二月二十八日已过子宫', '朔日日在女六度',
          '朔日月离犹在牛二度','交于午正后之语义待查'),
         'SONG_SCHOOL_QUOTED_ASTRONOMY'),
)
SOURCES = {
    'JICHENG_567_SCAN_PAGE_28':{
      'family':'JICHENG_PRINT_CIRCULAR_CHART',
      'claim':'圆图原版包含度数所在过宫图、宫度偏正垣图和365.25古度文本',
      'numerical_transcription_complete':False,
    },
    'JICHENG_571_TEXT':{'family':'SONG_SCHOOL_QUOTED_ASTRONOMY',
      'claim':'1134/1211两组定年文献算例，作为同一段引用串',
      'numerical_transcription_complete':True},
    'XINGXUE_DACHENG_23':{'family':'SONG_SCHOOL_QUOTED_ASTRONOMY',
      'claim':'同一1134/1211段落，不能作另一独立天文观测',
      'numerical_transcription_complete':True},
    'ZHANGGUO_1594_CATALOG':{'family':'BIBLIOGRAPHY_ONLY',
      'claim':'韩国藏书阁元数据记录万历二十二年（1594）十卷木刻本',
      'numerical_transcription_complete':False},
}

# P93's SECONDARY PARTIAL table. Case pair is attested in printed
# 《张果星宗》安命度法 but neither this grid nor its zero point is original-collated.
def desc(lod, hi, lo):
    return [(lod,k) for k in range(hi,lo-1,-1)]

SECONDARY_ROWS={
    '子':desc('危',11,1)+desc('虚',9,1)+desc('女',11,2),
    '午':desc('张',14,1)+desc('星',6,1)+desc('柳',13,4),
}
BOOK_CASES=(
    {'solar':('虚',6),'palace':'子','natal_palace':'午','target':('星',5)},
    {'solar':('女',3),'palace':'子','natal_palace':'午','target':('柳',4)},
)

def sexagenary_year(year):
    return CYCLE[(year-1984)%60]


def equal_circle_comparison():
    palace_width=OLD_CIRCLE/PALACES
    if SECONDARY_COLUMNS_PER_PALACE*PALACES!=360:
        raise AssertionError('unexpected secondary grid shape')
    return {'old_circle':str(OLD_CIRCLE), 'old_degrees_per_equal_palace':str(palace_width),
      'total_if_each_cell_one_old_degree':str(PALACES*SECONDARY_COLUMNS_PER_PALACE),
      'missing_if_cell_one_old_degree':str(OLD_CIRCLE-PALACES*SECONDARY_COLUMNS_PER_PALACE),
      'old_degrees_per_cell_if_each_palace_has_30_equal_bins':str(palace_width/SECONDARY_COLUMNS_PER_PALACE),
      'modern_degrees_per_old_degree_IF_uniform_angle':str(MODERN_CIRCLE/OLD_CIRCLE),
      'modern_degrees_per_palace_IF_uniform_angle':str(palace_width*MODERN_CIRCLE/OLD_CIRCLE),
      'status':'ALTERNATIVE_CONVENTIONS_NOT_IDENTIFIED_FROM_CIRCULAR_SCAN'}


def secondary_grid_correspondence(case, offset):
    if offset not in (0,1): return {'status':'UNSUPPORTED_OFFSET'}
    a=SECONDARY_ROWS.get(case['palace'])
    b=SECONDARY_ROWS.get(case['natal_palace'])
    if a is None or b is None:
        return {'status':'SECONDARY_ROW_MISSING'}
    try: source_col=a.index(case['solar'])+1
    except ValueError: return {'status':'SOLAR_NOT_IN_SECONDARY_ROW'}
    dst_col=source_col+offset
    if not 1<=dst_col<=30:
        return {'status':'COLUMN_OUT_OF_DOMAIN_NO_SILENT_CARRY', 'source_col':source_col}
    return {'status':'CONDITIONAL_SECONDARY_GRID',
            'source_col':source_col,'target_col':dst_col,
            'predicted':b[dst_col-1], 'target':case['target'],
            'matches':b[dst_col-1]==case['target']}


def compare_offsets():
    return {str(k):{'matches':sum(secondary_grid_correspondence(c,k).get('matches',False) for c in BOOK_CASES),
       'n_book_cases':len(BOOK_CASES),'source':'SECONDARY_GRID_NOT_ORIGINAL'}
       for k in (0,1)}


def dated_text_gate(ex):
    correct_year=sexagenary_year(ex.absolute_year)==ex.sexagenary_year
    return {'id':ex.example_id, 'year_fixed':correct_year,
       'date_completeness':'ERA_YEAR_LUNAR_MONTH_DAY',
       'independent_ancient_ephemeris':'NOT_RUN',
       'original_lodge_distance_stars_epoch':'NOT_LOCKED',
       'natal_E3':'NOT_NATAL_CHART',
       'textual_witness_families':1,
       'status':'DATED_TEXT_READY_FOR_ASTRONOMICAL_TEST_NOT_VERIFIED' if correct_year else 'YEAR_ANCHOR_CONFLICT'}


def anonymous_natal_gate():
    return {'XINMAO_BI13':'BLOCKED_E3_ABSOLUTE_YEAR_AND_BIRTHPLACE_MISSING',
            'YIYOU_WEI0':'BLOCKED_E3_ABSOLUTE_YEAR_AND_BIRTHPLACE_MISSING',
            'status':'DO_NOT_SELECT_BIRTH_YEAR_BY_MATCHING_DEGREE'}


def report():
    return {'circle':equal_circle_comparison(), 'conditional_table_offset':compare_offsets(),
            'dated_cases':[dated_text_gate(r) for r in DATED_TEXTS],
            'source_families':dict(Counter(r['family'] for r in SOURCES.values())),
            'anonymous_cases':anonymous_natal_gate(),
            'verdict':'E1_ARITHMETIC_E2_TEXT_NO_INDEPENDENT_ASTRONOMY_OR_E3_NATAL'}

class P101Tests(unittest.TestCase):
    def test_year_shao(self): self.assertEqual(sexagenary_year(1134),'甲寅')
    def test_year_jiading(self): self.assertEqual(sexagenary_year(1211),'辛未')
    def test_dated_lunar_months(self): self.assertEqual([(x.lunar_month,x.lunar_day) for x in DATED_TEXTS],[(11,1),(1,1)])
    def test_dated_not_natal(self): self.assertTrue(all(not x.is_natal_chart for x in DATED_TEXTS))
    def test_dated_ephemeris_not_performed(self): self.assertTrue(all(not x.independent_ephemeris_checked for x in DATED_TEXTS))
    def test_dated_text_gate(self): self.assertTrue(all('NOT_VERIFIED' in dated_text_gate(x)['status'] for x in DATED_TEXTS))
    def test_same_source_family_not_two_observations(self):
        self.assertEqual(SOURCES['JICHENG_571_TEXT']['family'],SOURCES['XINGXUE_DACHENG_23']['family'])
    def test_original_scan_present_but_numeric_unchecked(self):
        self.assertFalse(SOURCES['JICHENG_567_SCAN_PAGE_28']['numerical_transcription_complete'])
    def test_365_25_not_360(self):
        self.assertEqual(OLD_CIRCLE-Fraction(360),Fraction(21,4))
    def test_equal_palace_width_old(self):
        self.assertEqual(OLD_CIRCLE/12,Fraction(487,16))
    def test_equal_palace_width_modern(self):
        self.assertEqual(OLD_CIRCLE/12*MODERN_CIRCLE/OLD_CIRCLE,Fraction(30))
    def test_columns_must_not_equal_old_degrees_without_gate(self):
        self.assertEqual(OLD_CIRCLE/12-Fraction(30),Fraction(7,16))
    def test_grid_lengths(self): self.assertEqual([len(x) for x in SECONDARY_ROWS.values()],[30,30])
    def test_next_column_conditional_fits_two_book_examples(self):
        self.assertEqual(compare_offsets()['1']['matches'],2)
    def test_same_column_rejected_on_secondary_grid(self):
        self.assertEqual(compare_offsets()['0']['matches'],0)
    def test_example_one_outputs_star5(self):
        self.assertEqual(secondary_grid_correspondence(BOOK_CASES[0],1)['predicted'],('星',5))
    def test_example_two_outputs_liu4(self):
        self.assertEqual(secondary_grid_correspondence(BOOK_CASES[1],1)['predicted'],('柳',4))
    def test_no_silent_31st_column(self):
        c=dict(BOOK_CASES[1],solar=('女',2))
        self.assertEqual(secondary_grid_correspondence(c,1)['status'],'COLUMN_OUT_OF_DOMAIN_NO_SILENT_CARRY')
    def test_anonymous_e3_still_blocked(self): self.assertIn('BLOCKED_E3',anonymous_natal_gate()['XINMAO_BI13'])
    def test_no_stars_measured(self): self.assertIn('NO_INDEPENDENT_ASTRONOMY',report()['verdict'])

if __name__=='__main__':
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=2)
    else: print(json.dumps(report(),ensure_ascii=False,indent=2))
