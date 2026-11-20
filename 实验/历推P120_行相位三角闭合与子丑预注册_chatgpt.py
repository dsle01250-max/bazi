#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P120 frozen P113 4x30 secondary matrix: offset identifiability audit.

Not a primary-glyph reading. Uniform house-row offsets are counterfactual
nuisance parameters, NOT a historical emendation. Eligible holdout remains OPEN.
Text inputs: 《張果星宗》虛六/女三; 《星學大成》斗十九對度張一.
Secondary matrix: https://lhttjdr.github.io/calendar/docs/folk/qizheng
Primary image: https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/45
"""
import itertools
import json
import unittest

ROWS={
  '子':[('危',i) for i in range(11,0,-1)]+[('虚',i) for i in range(9,0,-1)]+[('女',i) for i in range(11,1,-1)],
  '丑':[('女',1),('女',0)]+[('牛',i) for i in range(6,-1,-1)]+[('斗',i) for i in range(23,2,-1)],
  '巳':[('轸',i) for i in range(9,0,-1)]+[('翼',i) for i in range(19,0,-1)]+[('张',16),('张',15)],
  '午':[('张',i) for i in range(14,0,-1)]+[('星',i) for i in range(6,0,-1)]+[('柳',i) for i in range(13,3,-1)],
}
INPUTS=[
  ('子',('虚',6),'午',('星',5),'Z_XU6_WU_XING5'),
  ('子',('女',3),'午',('柳',4),'Z_NU3_WU_LIU4'),
  ('丑',('斗',19),'午',('张',1),'C_DOU19_WU_ZHANG1'),
]
ATTESTED_ORIGIN='SECONDARY_120_OF_360_GLYPHS_NOT_INDEPENDENT_INK'
PRIMARY_45='https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/45'


def locate(palace,degree):
    if palace not in ROWS:raise ValueError('untranscribed house')
    hits=[n for n,e in enumerate(ROWS[palace],1) if e==degree]
    if len(hits)!=1:raise ValueError('missing or ambiguous degree')
    return hits[0]


def cell(palace,column):
    if palace not in ROWS:raise ValueError('untranscribed house')
    if not (isinstance(column,int) and 1<=column<=30):raise ValueError('column out of range')
    return ROWS[palace][column-1]


def pairs():
    return [{'name':name,'source':src,'target':dst,
             'source_column':locate(src,source_degree),
             'target_column':locate(dst,target_degree),
             'observed_shift':locate(dst,target_degree)-locate(src,source_degree)}
            for src,source_degree,dst,target_degree,name in INPUTS]


def fit_relative_offsets():
    # Gauge fix: one global shift of all rows does not change observed pair deltas.
    # By choosing 午=0, the constraints yield 子=-1 and 丑=0.
    return {'子':-1,'丑':0,'午':0}


def predicted_shift(src,dst,offsets=None):
    o=fit_relative_offsets() if offsets is None else offsets
    if src not in o or dst not in o:raise ValueError('house lacks calibrated row offset')
    return o[dst]-o[src]


def prediction(src,src_degree,dst):
    return cell(dst,locate(src,src_degree)+predicted_shift(src,dst))


def small_integer_solution_count():
    rows=[]
    for zi,chou,wu in itertools.product((-1,0,1),repeat=3):
        if wu-zi==1 and wu-chou==0:rows.append({'子':zi,'丑':chou,'午':wu})
    return rows


def anchor_sensitivity():
    # Abstract row-registration one-unit perturbation, not independently observed ambiguity.
    # Each pair can preserve same-column match iff perturbations are equal.
    variants=[{'chou_change':ch,'wu_change':wu,'coherent':ch==wu}
              for ch,wu in itertools.product((-1,0,1),repeat=2)]
    return {'scenarios':len(variants),'retained_same_column':sum(x['coherent'] for x in variants),
            'broken':sum(not x['coherent'] for x in variants)}


def report():
    return {'frozen_rows':{k:len(v) for k,v in ROWS.items()},'case_column_pairs':pairs(),
            'raw_shift_signature':[p['observed_shift'] for p in pairs()],
            'effective_constraint_rank':2,'effective_relative_row_parameters':2,
            'free_holdout_constraints_from_three_cases':0,
            'gauge_fixed_offsets_FITTED_NOT_HISTORICAL':fit_relative_offsets(),
            'pre_registered_possible_zi_to_chou_shift':predicted_shift('子','丑'),
            'pre_registered_zi_xu6_to_chou':prediction('子',('虚',6),'丑'),
            'pre_registered_zi_nu3_to_chou':prediction('子',('女',3),'丑'),
            'pre_registered_chou_dou19_to_zi':prediction('丑',('斗',19),'子'),
            'small_integer_calibration_solutions':small_integer_solution_count(),
            'anchor_plusminus1_counterfactual':anchor_sensitivity(),
            'original_glyphs_directly_collated_this_round':0,
            'primary_image_access':'PAGE_45_PREVIEW_VISIBLE_GLYPHS_UNRESOLVED',
            'historical_same_epoch_calibration_confirmed':False,
            'third_independent_sourced_full_natal_chart_E3':'OPEN',
            'remote_CI':'NOT_RUN','secondary_provenance':ATTESTED_ORIGIN}

class P120Tests(unittest.TestCase):
    def test_all_rows_30(self):self.assertTrue(all(len(v)==30 for v in ROWS.values()))
    def test_four_rows(self):self.assertEqual(len(ROWS),4)
    def test_zi_xu6_col15(self):self.assertEqual(locate('子',('虚',6)),15)
    def test_wu_xing5_col16(self):self.assertEqual(locate('午',('星',5)),16)
    def test_zi_nu3_col29(self):self.assertEqual(locate('子',('女',3)),29)
    def test_wu_liu4_col30(self):self.assertEqual(locate('午',('柳',4)),30)
    def test_chou_dou19_col14(self):self.assertEqual(locate('丑',('斗',19)),14)
    def test_wu_zhang1_col14(self):self.assertEqual(locate('午',('张',1)),14)
    def test_observed_signature(self):self.assertEqual([p['observed_shift'] for p in pairs()],[1,1,0])
    def test_first_2_redundant(self):self.assertEqual(pairs()[0]['observed_shift'],pairs()[1]['observed_shift'])
    def test_constraint_rank(self):self.assertEqual(report()['effective_constraint_rank'],2)
    def test_effective_parameters(self):self.assertEqual(report()['effective_relative_row_parameters'],2)
    def test_no_holdout(self):self.assertEqual(report()['free_holdout_constraints_from_three_cases'],0)
    def test_fitted_zi_wu(self):self.assertEqual(predicted_shift('子','午'),1)
    def test_fitted_chou_wu(self):self.assertEqual(predicted_shift('丑','午'),0)
    def test_cycle_prediction_zi_chou(self):self.assertEqual(predicted_shift('子','丑'),1)
    def test_zi_chou_xu(self):self.assertEqual(prediction('子',('虚',6),'丑'),('斗',17))
    def test_zi_chou_nu(self):self.assertEqual(prediction('子',('女',3),'丑'),('斗',3))
    def test_chou_zi_dou(self):self.assertEqual(prediction('丑',('斗',19),'子'),('虚',8))
    def test_antisymmetric_shift(self):self.assertEqual(predicted_shift('子','丑'),-predicted_shift('丑','子'))
    def test_triangle_closure(self):self.assertEqual(predicted_shift('子','丑')+predicted_shift('丑','午'),predicted_shift('子','午'))
    def test_indeterminate_gauge(self):self.assertEqual(len(small_integer_solution_count()),2)
    def test_perturbations_total(self):self.assertEqual(anchor_sensitivity()['scenarios'],9)
    def test_perturbation_equal_3(self):self.assertEqual(anchor_sensitivity()['retained_same_column'],3)
    def test_perturbation_unequal_6(self):self.assertEqual(anchor_sensitivity()['broken'],6)
    def test_no_primary_claim(self):self.assertEqual(report()['original_glyphs_directly_collated_this_round'],0)
    def test_no_full_natal(self):self.assertEqual(report()['third_independent_sourced_full_natal_chart_E3'],'OPEN')
    def test_no_ci(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')
    def test_unknown_house(self):
        with self.assertRaises(ValueError):locate('亥',('斗',2))
    def test_bad_column(self):
        with self.assertRaises(ValueError):cell('午',31)
    def test_missing_degree(self):
        with self.assertRaises(ValueError):locate('午',('斗',19))
    def test_no_other_shift(self):
        with self.assertRaises(ValueError):predicted_shift('子','巳')
    def test_json_serializable(self):self.assertEqual(len(json.loads(json.dumps(report(),ensure_ascii=False))['case_column_pairs']),3)

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:
        print(json.dumps(report(),ensure_ascii=False,indent=2))
