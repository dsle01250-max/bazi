#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P102: reconstructed origin/phase of historical 量天尺 degree grid.

Text (Wanli Daozang, 儒門崇理折衷堪輿完孝錄, chapters 41 and 量天尺):
 https://zh.wikisource.org/wiki/儒門崇理折衷堪輿完孝錄
 Transcribed source explicitly says center of 子 lies between 虛七/虛六,
 center of 午 lies between 星六/星五; tabular 量天尺 may differ 1-2 old
 degrees and must be adjusted by continuous palace calculations.
 Printed chart: 欽定古今圖書集成 藝術典卷569, page 45 of Volume 468 scan:
 https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/45
 Other chart source/legacy transcription:
 https://lhttjdr.github.io/calendar/docs/folk/qizheng
 Child-limit example from 星學大成卷3:
 https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷03
 Textual parallels share source lineage; not independent natal-chart E3.
"""
from fractions import Fraction as Q
from dataclasses import dataclass
import json
import unittest


def descending(lodge, hi, lo):
    return [(lodge, v) for v in range(hi, lo-1, -1)]

# FOUR ROWS of a MODERN secondary partial reading, NOT our own original-scan transcription.
ROWS = {
    '子':descending('危',11,1)+descending('虚',9,1)+descending('女',11,2),
    '丑':[('女',1),('女',0)]+descending('牛',6,0)+descending('斗',23,3),
    '巳':descending('轸',9,1)+descending('翼',19,1)+descending('张',16,15),
    '午':descending('张',14,1)+descending('星',6,1)+descending('柳',13,4),
}
assert len(ROWS)==4 and all(len(v)==30 for v in ROWS.values())


def col(palace, item):
    if palace not in ROWS:
        return None
    try:
        return ROWS[palace].index(item)+1
    except ValueError:
        return None


def center_pair(palace, a, b):
    ca, cb=col(palace,a),col(palace,b)
    if ca is None or cb is None or cb!=ca+1:
        return {'status':'CENTER_NOT_LOCATABLE_IN_SECONDARY_GRID'}
    return {'status':'TEXTUAL_CENTER_CONDITIONED_ON_SECONDARY_GRID',
            'a':ca,'b':cb, 'center':Q(ca+cb,2)}


def center_shift():
    src=center_pair('子',('虚',7),('虚',6))
    dst=center_pair('午',('星',6),('星',5))
    if src['status']!=dst['status'] or 'center' not in src:
        return {'status':'NOT_IDENTIFIED'}
    delta=dst['center']-src['center']
    return {'status':'SOURCE_TEXT_PLUS_SECONDARY_GRID','source':str(src['center']),
            'target':str(dst['center']),'delta_columns':str(delta),
            'no_full_360_cell_authentication':True}


def projected_degree(solar, shift):
    idx=col('子',solar)
    if idx is None: return {'status':'UNKNOWN_SOURCE'}
    target=idx+shift
    if not 1<=target<=30:
        return {'status':'MISSING_NEXT_PALACE_CARRY','source':idx,'candidate':target}
    return {'status':'SECONDARY_CONDITIONAL','source':idx,'target':target,
            'prediction':ROWS['午'][target-1]}


def childhood_age(palace, degree):
    """Only the P93 *conditional* 3-column grouping rule; NOT independent historical truth."""
    c=col(palace,degree)
    if c is None:return {'status':'NOT_IN_PARTIAL_ROW','age':None}
    return {'status':'SECONDARY_CONDITIONAL','age':10+(31-c+2)//3, 'column':c}


def finite_checks():
    return {
      'natal_cases':[{'source':s,'book':b,'shift0':projected_degree(s,0),
                    'shift1':projected_degree(s,1)} for s,b in (
                       (('虚',6),('星',5)),(('女',3),('柳',4)))],
      'midpoint':center_shift(),
      'limit_stars':{str(x):childhood_age('午',x) for x in (
          ('星',5),('柳',3),('柳',4),('柳',5),('张',11),('张',12),('张',13))},
      'xue_example':{'source':('翼',10),'source_column':col('巳',('翼',10)),
                    'printed_child_age':13,'if_assume_target_chou':childhood_age('丑',('斗',14)),
                    'birth_hour_is_not_explicit_in_example':True}
    }


def flexible_degree_map(x, epsilon=Q(0)):
    """Construct different continuous transforms with all 3 observed anchors fixed.
    Not a claimed historical formula. Proves that the finite text does NOT identify
    an interpolating map between the discretely labelled degrees.
    Observed anchors: middle x14.5; source case x15; source case x29.
    """
    x=Q(x)
    return x+1+Q(epsilon)*(x-Q(29,2))*(x-15)*(x-29)


def evidence_gate():
    return {'historical_phrase_for_1_2_degree_lookup_error':'TEXT_PRESENT_UNCOLLATED_ORIGINAL_LEAF',
            'printed_tabular_chart':'WIKISOURCE_PAGE45_IMG_VISUALLY_PRESENT',
            'fully_collated_360_cells':False,
            'independent_song_1134_1211_ephemeris':'NOT_RUN',
            'independent_natal_holdout':'BLOCKED_E3',
            'rule':'do not promote tabular phase fit or age mismatch into astronomical E3'}

class P102Tests(unittest.TestCase):
    def test_four_rows_partial_only(self): self.assertEqual(sum(map(len,ROWS.values())),120)
    def test_midpoint_positions(self):
        self.assertEqual(center_pair('子',('虚',7),('虚',6))['center'],Q(29,2))
        self.assertEqual(center_pair('午',('星',6),('星',5))['center'],Q(31,2))
    def test_midpoint_one_column(self):self.assertEqual(center_shift()['delta_columns'],'1')
    def test_example_one(self):self.assertEqual(projected_degree(('虚',6),1)['prediction'],('星',5))
    def test_example_two(self):self.assertEqual(projected_degree(('女',3),1)['prediction'],('柳',4))
    def test_same_column_fail_one(self):self.assertNotEqual(projected_degree(('虚',6),0)['prediction'],('星',5))
    def test_same_column_fail_two(self):self.assertNotEqual(projected_degree(('女',3),0)['prediction'],('柳',4))
    def test_no_carry_silent(self):self.assertEqual(projected_degree(('女',2),1)['status'],'MISSING_NEXT_PALACE_CARRY')
    def test_star_five_fifteen(self):self.assertEqual(childhood_age('午',('星',5))['age'],15)
    def test_liu_four_and_five_eleven(self):
        self.assertEqual([childhood_age('午',('柳',n))['age'] for n in (4,5)],[11,11])
    def test_liu_three_outside(self):self.assertEqual(childhood_age('午',('柳',3))['status'],'NOT_IN_PARTIAL_ROW')
    def test_zhang_12_13_twenty(self):
        self.assertEqual([childhood_age('午',('张',n))['age'] for n in (12,13)],[20,20])
    def test_zhang11_counterexample(self):self.assertEqual(childhood_age('午',('张',11))['age'],19)
    def test_wing_source_column(self):self.assertEqual(col('巳',('翼',10)),19)
    def test_wing_conditional_age_gap(self):
        self.assertEqual(childhood_age('丑',('斗',14))['age'],14)
        self.assertTrue(finite_checks()['xue_example']['birth_hour_is_not_explicit_in_example'])
    def test_continuous_transform_same_observed_points(self):
        for x in [Q(29,2),Q(15),Q(29)]:
            self.assertEqual(flexible_degree_map(x),flexible_degree_map(x,Q(1,10000)))
    def test_continuous_transform_different_elsewhere(self):
        self.assertNotEqual(flexible_degree_map(20), flexible_degree_map(20,Q(1,10000)))
    def test_continuous_not_claimed_historic(self):self.assertFalse(evidence_gate()['fully_collated_360_cells'])
    def test_independent_sky_not_run(self):self.assertEqual(evidence_gate()['independent_song_1134_1211_ephemeris'],'NOT_RUN')
    def test_e3_still_blocked(self):self.assertEqual(evidence_gate()['independent_natal_holdout'],'BLOCKED_E3')

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:
        result=finite_checks()
        result['evidence']=evidence_gate()
        print(json.dumps(result,default=lambda x:str(x),ensure_ascii=False,indent=2))
