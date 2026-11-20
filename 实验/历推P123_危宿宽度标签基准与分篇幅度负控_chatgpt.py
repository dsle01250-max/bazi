#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P123: degree labels, counts, and *section*-level provenance guards.

Primary textual witnesses (digital transcription, not ink-collated):
  https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷01
  https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷05
  https://zh.wikisource.org/wiki/星命總括_(四庫全書本)
Original print-image layout (target characters remain uncollated):
  https://commons.wikimedia.org/wiki/File:日家安命法.png
Nothing here counts as an independently verified natal chart, astronomical
position, identical edition, or photographically collated ancient graph.
"""
import json
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Witness:
    work: str
    volume: str
    section: str
    fact: str
    value: int | str
    textual_status: str = 'DIGITAL_TRANSCRIPTION_NOT_FACSIMILE_COLLATED'


WITNESSES = (
    Witness('星學大成', '01', '約二十八宿度數歌', '危宿總寬度', 16),
    Witness('星學大成', '01', '約二十八宿度數歌', '室宿總寬度', 18),
    Witness('星學大成', '05', '十二宮各度喜忌說', '亥宮危度段末字', 18),
    Witness('星學大成', '05', '十二宮各度喜忌說', '未宮井度段首字', 9),
    Witness('星學大成', '05', '陳都憲十二宮安命論/亥宮安命論', '危度段末字', 15),
    Witness('星學大成', '05', '陳都憲十二宮安命論/亥宮安命論', '下一宿明記初', '室初'),
    Witness('星學大成', '05', '陳都憲十二宮安命論/未宮安命論', '未宮井度段首字', 9),
)

SRC_PNG = 'https://commons.wikimedia.org/wiki/File:日家安命法.png'
SRC_PNG_WH = (1600, 1281)
B_FROM_TEXT = {'solar':'寅尾九','hour':'午','ming_house':'亥',
               'stated_offset':6,'goal':('室',3)}
A_FROM_TEXT = {'solar':'辰角初','hour':'子','ming_house':'未',
               'stated_offset':9,'goal':('井',18)}
MACHINE_CANDIDATES = {'未':('井',9),'亥':('危',13)}


def source_value(section, fact):
    hits = [w.value for w in WITNESSES if w.section == section and w.fact == fact]
    if len(hits) != 1:
        raise ValueError('unresolved or ambiguous section fact')
    return hits[0]


def lodge_cells(lodge, width, first=0):
    if not (isinstance(width,int) and width>=1 and first in (0,1)):
        raise ValueError('unsupported label convention')
    return [(lodge, n) for n in range(first, first+width)]


def forward_cell(source, offset, convention):
    if not (isinstance(offset,int) and offset>=0):
        raise ValueError('offset must be a nonnegative whole step')
    if convention == 'ZERO_BASED_FULL_16':
        stream = lodge_cells('危',16,0) + lodge_cells('室',18,0)
    elif convention == 'ONE_BASED_WITH_NO_SEPARATE_SHI_CHU':
        stream = lodge_cells('危',16,1) + lodge_cells('室',18,1)
    elif convention == 'MIXED_WEI_1_TO_16_AND_SHI_0_TO_17':
        # The old P122 countermodel; *not* compatible with Chen's 危15末.
        stream = lodge_cells('危',16,1) + lodge_cells('室',18,0)
    else:
        raise ValueError('unregistered convention')
    if source not in stream:
        raise ValueError('starting label outside stream')
    i = stream.index(source) + offset
    if i >= len(stream):
        raise ValueError('beyond two-lodge toy stream')
    return stream[i]


def compatible_with_chen_scheme(convention):
    return convention == 'ZERO_BASED_FULL_16'


def boundary_report():
    return {
        'A_numeric_conditional':('井',MACHINE_CANDIDATES['未'][1]+9),
        'B_zero_based':forward_cell(('危',13),6,'ZERO_BASED_FULL_16'),
        'B_one_based_no_shi_chu':forward_cell(('危',13),6,'ONE_BASED_WITH_NO_SEPARATE_SHI_CHU'),
        'B_mixed_with_shi_chu':forward_cell(('危',13),6,'MIXED_WEI_1_TO_16_AND_SHI_0_TO_17'),
        'chen_last_wei':source_value('陳都憲十二宮安命論/亥宮安命論','危度段末字'),
        'earlier_section_last_wei':source_value('十二宮各度喜忌說','亥宮危度段末字'),
        'old_wide_wei_width':source_value('約二十八宿度數歌','危宿總寬度'),
        'internal_section_disagreement':18 != 15,
        'earlier_section_exceeds_zero_based_max':18 >= 16,
        'same_book_two_mentions_of_wei9':sum(w.fact=='未宮井度段首字' and w.value==9 for w in WITNESSES),
        'original_print_png_layout_seen':True,
        'original_print_image_glyphs_independently_collated':0,
        'original_physical_print_edition_verified':False,
        'other_books_same_scheme_proven':False,
        'P122_mixed_model_invalidated_globally':False,
        'P122_mixed_model_incompatible_with_chen_excerpt':True,
        'new_independent_birthday_with_mingdu_E3':0,
        'P120_three_pre_registered_chou_zi_predictions_passed':0,
        'remote_CI':'NOT_RUN'
    }


class Tests(unittest.TestCase):
    def test_seven_witness_rows(self): self.assertEqual(len(WITNESSES),7)
    def test_four_distinct_sections(self): self.assertEqual(len({w.section for w in WITNESSES}),4)
    def test_width_wei_16(self): self.assertEqual(source_value('約二十八宿度數歌','危宿總寬度'),16)
    def test_width_shi_18(self): self.assertEqual(source_value('約二十八宿度數歌','室宿總寬度'),18)
    def test_zero_label_count(self): self.assertEqual(len(lodge_cells('危',16,0)),16)
    def test_zero_label_first(self): self.assertEqual(lodge_cells('危',16,0)[0],('危',0))
    def test_zero_label_last(self): self.assertEqual(lodge_cells('危',16,0)[-1],('危',15))
    def test_one_label_count(self): self.assertEqual(len(lodge_cells('危',16,1)),16)
    def test_one_label_last(self): self.assertEqual(lodge_cells('危',16,1)[-1],('危',16))
    def test_start_13_supported_in_all(self):
        for kind in ('ZERO_BASED_FULL_16','ONE_BASED_WITH_NO_SEPARATE_SHI_CHU','MIXED_WEI_1_TO_16_AND_SHI_0_TO_17'):
            self.assertEqual(forward_cell(('危',13),0,kind),('危',13))
    def test_zero_crossing_at_offset3(self):self.assertEqual(forward_cell(('危',13),3,'ZERO_BASED_FULL_16'),('室',0))
    def test_zero_at_offset6(self):self.assertEqual(forward_cell(('危',13),6,'ZERO_BASED_FULL_16'),('室',3))
    def test_one_based_offset6(self):self.assertEqual(forward_cell(('危',13),6,'ONE_BASED_WITH_NO_SEPARATE_SHI_CHU'),('室',3))
    def test_mixed_offset6(self):self.assertEqual(forward_cell(('危',13),6,'MIXED_WEI_1_TO_16_AND_SHI_0_TO_17'),('室',2))
    def test_mixed_offset3_is_wei16(self):self.assertEqual(forward_cell(('危',13),3,'MIXED_WEI_1_TO_16_AND_SHI_0_TO_17'),('危',16))
    def test_chens_last15(self):self.assertEqual(boundary_report()['chen_last_wei'],15)
    def test_other_excerpt_last18(self):self.assertEqual(boundary_report()['earlier_section_last_wei'],18)
    def test_excerpt_conflict(self):self.assertTrue(boundary_report()['internal_section_disagreement'])
    def test_18_exceeds_width(self):self.assertTrue(boundary_report()['earlier_section_exceeds_zero_based_max'])
    def test_chens_next_shi_chu(self):self.assertEqual(source_value('陳都憲十二宮安命論/亥宮安命論','下一宿明記初'),'室初')
    def test_chens_scheme_zero(self):self.assertTrue(compatible_with_chen_scheme('ZERO_BASED_FULL_16'))
    def test_chens_scheme_mixed_not(self):self.assertFalse(compatible_with_chen_scheme('MIXED_WEI_1_TO_16_AND_SHI_0_TO_17'))
    def test_chens_scheme_one_without_initial_not(self):self.assertFalse(compatible_with_chen_scheme('ONE_BASED_WITH_NO_SEPARATE_SHI_CHU'))
    def test_A_candidate(self):self.assertEqual(boundary_report()['A_numeric_conditional'],('井',18))
    def test_B_original_goal(self):self.assertEqual(B_FROM_TEXT['goal'],('室',3))
    def test_wei9_twice(self):self.assertEqual(boundary_report()['same_book_two_mentions_of_wei9'],2)
    def test_distinct_provenance_subsections(self):self.assertNotEqual(WITNESSES[2].section,WITNESSES[4].section)
    def test_pdf_candidate_not_original(self):self.assertEqual(boundary_report()['original_print_image_glyphs_independently_collated'],0)
    def test_original_edition_unknown(self):self.assertFalse(boundary_report()['original_physical_print_edition_verified'])
    def test_no_cross_book_proof(self):self.assertFalse(boundary_report()['other_books_same_scheme_proven'])
    def test_no_global_rejection_of_mixed(self):self.assertFalse(boundary_report()['P122_mixed_model_invalidated_globally'])
    def test_no_e3(self):self.assertEqual(boundary_report()['new_independent_birthday_with_mingdu_E3'],0)
    def test_no_P120_holdout(self):self.assertEqual(boundary_report()['P120_three_pre_registered_chou_zi_predictions_passed'],0)
    def test_no_ci(self):self.assertEqual(boundary_report()['remote_CI'],'NOT_RUN')
    def test_missing_section_guard(self):
        with self.assertRaises(ValueError):source_value('UNKNOWN','危宿總寬度')
    def test_bad_label_count_guard(self):
        with self.assertRaises(ValueError):lodge_cells('危',0,0)
    def test_bad_convention_guard(self):
        with self.assertRaises(ValueError):forward_cell(('危',13),6,'UNKNOWN')
    def test_bad_source_label_guard(self):
        with self.assertRaises(ValueError):forward_cell(('危',20),0,'ZERO_BASED_FULL_16')
    def test_invalid_offset_guard(self):
        with self.assertRaises(ValueError):forward_cell(('危',13),-1,'ZERO_BASED_FULL_16')
    def test_json_roundtrip(self):self.assertTrue(json.loads(json.dumps(boundary_report(),ensure_ascii=False))['internal_section_disagreement'])


if __name__=='__main__':
    import sys
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:print(json.dumps(boundary_report(),ensure_ascii=False,indent=2))
