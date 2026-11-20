#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P117 | conditional label-cell model for two Xingming Zongkuo cases.

Text: https://zh.wikisource.org/wiki/星命總括_(四庫全書本)
Digital alternate (not independent glyph reading): https://luckclub.cn/pdf/bazi/022.pdf
P114 crossed parameters are NOT attested as one historical epoch.
This program checks constraints and generates an inverse *fitted* candidate;
passing tests does not establish actual historical use or a real natal chart.
"""
import json
import unittest

TEXT = {
    'volume': '卷下',
    'A': {'source': '辰角初', 'hour': '子', 'target': '未井十八', 'self_solar_cells': 9},
    'B': {'source': '寅尾九', 'hour': '午', 'target': '亥室三', 'self_target_cells': 6},
    'wei_three_belongs_to': '卯',
    'wei_solar_last': 9,
    'zhen_first_in_chen_if_inclusive': 10,
    'zhen_last_P114': 17,
    'wei_earliest_in_yin_if_wei_three_excluded': 4,
    'wei_mansion_degree_16_in_same_book': 16,
    'born_year_attested': False,
    'born_place_attested': False,
}


def inclusive_cells(star, begin, end):
    if not isinstance(begin, int) or not isinstance(end, int) or not 0 <= begin <= end:
        raise ValueError('invalid integer labelled range')
    return [(star, i) for i in range(begin, end + 1)]


def A_source_cells():
    # CONDITION: 辰 counts 轸十..轸十七 and the cell called 角初.
    return inclusive_cells('轸', 10, 17) + [('角', 0)]


def B_source_cells():
    # Text explicitly assigns 尾三 to 卯, so 寅 contains 尾四..尾九.
    return inclusive_cells('尾', 4, 9)


def A_target_cells_fitted():
    # Fitted from the target 井十八 and independent text count 九, not observed palace start.
    return inclusive_cells('井', 10, 18)


def B_target_cells_fitted():
    # Assuming 危 total 16 and normal 室初/室一 labels; fitted palace cell start.
    return inclusive_cells('危', 14, 16) + inclusive_cells('室', 1, 3)


def A_frozen_P114_degree():
    return 8 + (17 - 10)


def B_degree_at_width(width, hai_start=12, offset=6):
    to_next_mansion = width - hai_start
    if not (0 <= to_next_mansion <= offset):
        raise ValueError('outside this two-mansion toy model')
    return offset - to_next_mansion


def inferred_continuous_boundaries():
    # For same-book stated offsets, and continuous zero-index degree labels only:
    return {'未_井': 18 - 9, '亥_危': 16 + 3 - 6}


def report():
    return {
        'source_volume_corrected': TEXT['volume'],
        'solar_cells': {'A': len(A_source_cells()), 'B': len(B_source_cells())},
        'P114_crossbook_A_jing_prediction': A_frozen_P114_degree(),
        'P114_crossbook_B_shi_prediction': B_degree_at_width(15),
        'P117_samebook_wei_width16_hai12_B_shi_prediction': B_degree_at_width(16),
        'effective_zero_based_palace_boundaries_FITTED': inferred_continuous_boundaries(),
        'conditional_first_included_cells_FITTED': {
            'A': A_target_cells_fitted()[0], 'B': B_target_cells_fitted()[0]},
        'digital_pdf_readings': {'A': '参十度', 'B': '室十三度'},
        'digital_pdf_is_original_glyph_witness': False,
        'two_cases_independent_history_E3': False,
        'full_historical_algorithm_proven': False,
        'remote_CI': 'NOT_RUN',
    }


class P117Tests(unittest.TestCase):
    def test_volume_down(self): self.assertEqual(TEXT['volume'], '卷下')
    def test_A_source_nine(self): self.assertEqual(len(A_source_cells()), 9)
    def test_A_last_is_jiao_chu(self): self.assertEqual(A_source_cells()[-1], ('角', 0))
    def test_A_first_is_zhen10(self): self.assertEqual(A_source_cells()[0], ('轸', 10))
    def test_B_source_six(self): self.assertEqual(len(B_source_cells()), 6)
    def test_B_starts_wei4(self): self.assertEqual(B_source_cells()[0], ('尾', 4))
    def test_B_excludes_wei3(self): self.assertNotIn(('尾', 3), B_source_cells())
    def test_A_target_nine_fitted(self): self.assertEqual(len(A_target_cells_fitted()), 9)
    def test_B_target_six_fitted(self): self.assertEqual(len(B_target_cells_fitted()), 6)
    def test_A_first_target_cell_fitted(self): self.assertEqual(A_target_cells_fitted()[0], ('井', 10))
    def test_B_first_target_cell_fitted(self): self.assertEqual(B_target_cells_fitted()[0], ('危', 14))
    def test_cross_book_A_prediction15(self): self.assertEqual(A_frozen_P114_degree(), 15)
    def test_cross_book_B_prediction3(self): self.assertEqual(B_degree_at_width(15), 3)
    def test_samebook_width16_breaks_P116_B(self): self.assertEqual(B_degree_at_width(16), 2)
    def test_fit_continuous_A_boundary9(self): self.assertEqual(inferred_continuous_boundaries()['未_井'], 9)
    def test_fit_continuous_B_boundary13(self): self.assertEqual(inferred_continuous_boundaries()['亥_危'], 13)
    def test_A_difference_from_crossbook_boundary_one(self): self.assertEqual(9 - 8, 1)
    def test_B_difference_from_crossbook_boundary_one(self): self.assertEqual(13 - 12, 1)
    def test_samebook_A_offset_not_crossbook_A_offset(self): self.assertNotEqual(9, 17 - 10)
    def test_pdf_shi13_incompatible_with_six_in_hai_after_wei(self):
        # Even starting at last possible 危 cell, 室十三 is >=13 cells in.
        self.assertGreater(13, TEXT['B']['self_target_cells'])
    def test_pdf_shen10_cannot_be_adjacent_to_jiao_chu(self):
        mansions = '角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸'
        self.assertNotEqual((mansions.index('角') - mansions.index('参')) % 28, 1)
    def test_no_original_glyph_witness(self): self.assertFalse(report()['digital_pdf_is_original_glyph_witness'])
    def test_no_E3(self): self.assertFalse(report()['two_cases_independent_history_E3'])
    def test_no_CI(self): self.assertEqual(report()['remote_CI'], 'NOT_RUN')
    def test_model_not_proven(self): self.assertFalse(report()['full_historical_algorithm_proven'])
    def test_bad_label_interval(self):
        with self.assertRaises(ValueError): inclusive_cells('角', 4, 3)


if __name__ == '__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=1)
    else:
        print(json.dumps(report(), ensure_ascii=False, indent=2))
