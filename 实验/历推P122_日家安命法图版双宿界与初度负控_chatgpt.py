#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P122: early illustrated 日家安命法 table, source-typing and 室初 count ambiguity.

Primary *image of a printed table*:
https://commons.wikimedia.org/wiki/File:日家安命法.png (1600x1281, uploaded 2018)
The epoch/physical copy of this image is not independently established.
Numbers are PDF automatic extraction candidates, NOT facsimile-collated cells.
Ancient text for target values: 《星命总括》卷下《洞元经》.
This is a conditional model: matching two values previously FITTED in P117
is NOT a new blinded natal-example validation.
"""
from dataclasses import dataclass
import json
import unittest

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
ZHANGGUO_TEXT_BOUNDARY = {
    '子': ('女',2),'丑': ('斗',4),'寅': ('尾',3),'卯': ('氐',1),
    '辰': ('轸',10),'巳': ('张',15),'午': ('柳',3),'未': ('井',8),
    '申': ('毕',6),'酉': ('胃',3),'戌': ('奎',1),'亥': ('危',12),
}
CHUO_PDF_MACHINE_ROW_EDGE = {
    '子': ('女',2),'丑': ('斗',4),'寅': ('尾',3),'卯': ('氐',2),
    '辰': None,'巳': ('张',15),'午': ('柳',4),'未': ('井',9),
    '申': ('毕',7),'酉': ('胃',4),'戌': ('奎',2),'亥': ('危',13),
}
PRINTED_IMAGE = 'https://commons.wikimedia.org/wiki/File:日家安命法.png'
PRINTED_IMAGE_SIZE = (1600,1281)
CHUO_PDF = 'https://upload.wikimedia.org/wikipedia/commons/1/19/SSID-14697554_輟耕錄_三_新1版.pdf'
TWO_CASES = {
    'A': {'solar':'辰角初','hour':'子','target_palace':'未',
          'self_stated_solar_offset':9,'attested_dest':('井',18)},
    'B': {'solar':'寅尾九','hour':'午','target_palace':'亥',
          'self_stated_palace_offset':6,'attested_dest':('室',3)},
}

@dataclass(frozen=True)
class SourceParameter:
    edition: str
    field: str
    values: dict
    observation: str
    original_glyphs_collated: bool

CHUO=SourceParameter(
    edition='CHUO_ILLUSTRATION_UNDATED_PHYSICAL_PRINT',
    field='ROW_EDGE_LABEL_NOT_DEMONSTRABLY_SAME_AS_PALACE_CUSP',
    values=CHUO_PDF_MACHINE_ROW_EDGE,
    observation='PDF_MACHINE_EXTRACTION_WITH_SEPARATE_1600PX_IMAGE_LAYOUT',
    original_glyphs_collated=False)
ZHANGGUO=SourceParameter(
    edition='ZHANGGUO_SECONDARY_TEXT',
    field='PRINTED_PALACE_BOUNDARY',
    values=ZHANGGUO_TEXT_BOUNDARY,
    observation='MODERN_TEXT_COLLATION_NOT_FACSIMILE_IN_THIS_ROUND',
    original_glyphs_collated=False)


def get_label(source, palace, require_original=False):
    if palace not in BRANCHES: raise ValueError('invalid branch')
    if require_original and not source.original_glyphs_collated:
        raise PermissionError('ancient glyph not independently confirmed')
    value=source.values[palace]
    if value is None:raise ValueError('unresolved candidate glyph')
    return value


def compare_labels(a,b):
    out=[]
    for p in BRANCHES:
        x,y=a.values[p],b.values[p]
        delta=y[1]-x[1] if x and y and x[0]==y[0] else None
        out.append({'palace':p,'left':x,'right':y,'numeric_delta':delta,
                    'source_fields_semantically_equivalent': a.field==b.field,
                    'kind':'UNREADABLE' if not y else 'NUMERIC_ONLY'})
    return out


def a_conditional(source):
    star,start=get_label(source,'未')
    if star!='井':raise ValueError('only same-lodge A tested')
    return ('井',start + TWO_CASES['A']['self_stated_solar_offset'])


def b_continuous(source,wei_width=16):
    """Treat full 宿宽=16 and 室初 as coordinate zero (shared cusp)."""
    star,start=get_label(source,'亥')
    if star!='危' or not 1<=start<=wei_width: raise ValueError('outside model')
    offset=TWO_CASES['B']['self_stated_palace_offset']
    distance=wei_width-start
    if offset<distance:return ('危',start+offset)
    return ('室',offset-distance)


def b_literal_inclusive_cells(source,wei_last=16):
    """Contrasting interpretation: 危13..16, 室初, 室1.. are distinct cells.
    Return the cell at 0-index displacement 6 from the 危13 label.
    No assertion that this convention is historically valid.
    """
    star,start=get_label(source,'亥')
    if star!='危' or not 1<=start<=wei_last:raise ValueError('outside model')
    cells=[('危',v) for v in range(start,wei_last+1)]
    cells += [('室',v) for v in range(0,17)]
    return cells[TWO_CASES['B']['self_stated_palace_offset']]


def conditional_report(source):
    return {'A_predicted':a_conditional(source),'B_continuous':b_continuous(source),
            'B_inclusive_cells':b_literal_inclusive_cells(source),
            'A_match':a_conditional(source)==TWO_CASES['A']['attested_dest'],
            'B_continuous_match':b_continuous(source)==TWO_CASES['B']['attested_dest'],
            'B_inclusive_match':b_literal_inclusive_cells(source)==TWO_CASES['B']['attested_dest']}


def report():
    labels=compare_labels(ZHANGGUO,CHUO)
    return {
      'source_png':PRINTED_IMAGE,'png_dimensions':PRINTED_IMAGE_SIZE,
      'two_facing_page_table_image_located':True,
      'PDF_screenshot_tool_failed_by_size':True,
      'illustration_macrolayout_visually_available':True,
      'label_glyphs_independently_collated':0,
      'table_numeric_entry_provenance':'PDF_MACHINE_CANDIDATE',
      'all_360_cells_collated_from_original':False,
      'edition_of_physical_copy_verified':False,
      'numeric_rows':labels,
      'numeric_same':sum(x['numeric_delta']==0 for x in labels),
      'numeric_plus_one':sum(x['numeric_delta']==1 for x in labels),
      'numeric_unknown':sum(x['numeric_delta'] is None for x in labels),
      'P117_chuo_conditional':conditional_report(CHUO),
      'P117_zhangguo_conditional':conditional_report(ZHANGGUO),
      'original_E3_natal_chart':'OPEN','P120_independent_chouzi_holdouts':0,
      'same_epoch_solar_offset_and_table_proven':False,
      'new_blind_predictions_validated':0,
      'zero_degree_counting_resolved':False,
      'historical_P121_formula_kept_separate':True,
      'remote_CI':'NOT_RUN',
    }


class Tests(unittest.TestCase):
    def test_12_old(self):self.assertEqual(len(ZHANGGUO.values),12)
    def test_12_new(self):self.assertEqual(len(CHUO.values),12)
    def test_png_original_retrieval_link(self):self.assertTrue(PRINTED_IMAGE.endswith('.png'))
    def test_png_width(self):self.assertEqual(PRINTED_IMAGE_SIZE[0],1600)
    def test_png_height(self):self.assertEqual(PRINTED_IMAGE_SIZE[1],1281)
    def test_png_not_pdf(self):self.assertNotEqual(PRINTED_IMAGE,CHUO_PDF)
    def test_chuo_wei9(self):self.assertEqual(get_label(CHUO,'未'),('井',9))
    def test_chuo_hai13(self):self.assertEqual(get_label(CHUO,'亥'),('危',13))
    def test_old_wei8(self):self.assertEqual(get_label(ZHANGGUO,'未'),('井',8))
    def test_old_hai12(self):self.assertEqual(get_label(ZHANGGUO,'亥'),('危',12))
    def test_A_candidate(self):self.assertEqual(a_conditional(CHUO),('井',18))
    def test_B_candidate(self):self.assertEqual(b_continuous(CHUO),('室',3))
    def test_B_inclusive_disagrees(self):self.assertEqual(b_literal_inclusive_cells(CHUO),('室',2))
    def test_b_inclusive_not_equal_continuous(self):self.assertNotEqual(b_continuous(CHUO),b_literal_inclusive_cells(CHUO))
    def test_A_old_fails(self):self.assertEqual(a_conditional(ZHANGGUO),('井',17))
    def test_B_old_fails_with_width16(self):self.assertEqual(b_continuous(ZHANGGUO),('室',2))
    def test_B_old_can_fit_with_width15_crossedition(self):self.assertEqual(b_continuous(ZHANGGUO,15),('室',3))
    def test_a_assertion(self):self.assertTrue(conditional_report(CHUO)['A_match'])
    def test_b_continuous_assertion(self):self.assertTrue(conditional_report(CHUO)['B_continuous_match'])
    def test_b_inclusive_misses(self):self.assertFalse(conditional_report(CHUO)['B_inclusive_match'])
    def test_old_a_misses(self):self.assertFalse(conditional_report(ZHANGGUO)['A_match'])
    def test_old_b_misses_width16(self):self.assertFalse(conditional_report(ZHANGGUO)['B_continuous_match'])
    def test_num_same4(self):self.assertEqual(report()['numeric_same'],4)
    def test_num_plus7(self):self.assertEqual(report()['numeric_plus_one'],7)
    def test_num_unknown1(self):self.assertEqual(report()['numeric_unknown'],1)
    def test_no_equal_source_field(self):self.assertFalse(any(x['source_fields_semantically_equivalent'] for x in compare_labels(ZHANGGUO,CHUO)))
    def test_unknown_chen(self):
        with self.assertRaises(ValueError):get_label(CHUO,'辰')
    def test_invalid_branch(self):
        with self.assertRaises(ValueError):get_label(CHUO,'?')
    def test_guard_original(self):
        with self.assertRaises(PermissionError):get_label(CHUO,'未',True)
    def test_guard_old_original(self):
        with self.assertRaises(PermissionError):get_label(ZHANGGUO,'未',True)
    def test_no_original_collation(self):self.assertEqual(report()['label_glyphs_independently_collated'],0)
    def test_no_whole_table(self):self.assertFalse(report()['all_360_cells_collated_from_original'])
    def test_no_edition_cert(self):self.assertFalse(report()['edition_of_physical_copy_verified'])
    def test_not_E3(self):self.assertEqual(report()['original_E3_natal_chart'],'OPEN')
    def test_no_true_holdout(self):self.assertEqual(report()['new_blind_predictions_validated'],0)
    def test_no_same_epoch(self):self.assertFalse(report()['same_epoch_solar_offset_and_table_proven'])
    def test_zero_degree_unresolved(self):self.assertFalse(report()['zero_degree_counting_resolved'])
    def test_cases_self_offset(self):self.assertEqual(TWO_CASES['A']['self_stated_solar_offset'],9)
    def test_cases_target_B(self):self.assertEqual(TWO_CASES['B']['attested_dest'],('室',3))
    def test_invalid_width(self):
        with self.assertRaises(ValueError):b_continuous(CHUO,12)
    def test_no_ci(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')
    def test_json(self):self.assertEqual(len(json.loads(json.dumps(report(),ensure_ascii=False))['numeric_rows']),12)

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:
        print(json.dumps(report(),ensure_ascii=False,indent=2))
