#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P149 A04 table/witness gate. Python stdlib. Do not generate unknown cells.
Run: python3 实验/历推P149_A04_百中经原图证据门禁_chatgpt.py
This script validates a JSON ledger in the same directory, but it is NOT
a successful historical degree-table transcription or original-page review.
"""
from fractions import Fraction
from pathlib import Path
import json
import unittest

HERE=Path(__file__).resolve().parent
LEDGER=HERE/"历推P149_A04_百中经宿度图_图版版次与空值注册_chatgpt.json"
DATA=json.loads(LEDGER.read_text(encoding="utf-8"))
WITNESSES={item["id"]:item for item in DATA["witnesses"]}

class P149Gates(unittest.TestCase):
    def test_two_image_bearing_sources_and_one_text(self):
        assert len(WITNESSES)==3
        assert sum(bool(w.get("pdf_parsed_visual_table")) for w in WITNESSES.values())==2
    def test_ming_print_circa_range_is_catalog_only(self):
        b=WITNESSES["A04-BERKELEY-EAL-73602-1A029"]
        self.assertEqual((b["date_min"],b["date_max"]),(1522,1572))
        self.assertEqual(b["date_type"],"catalog_range_not_read_from_colophon")
    def test_independent_print_editions_unproven(self):
        self.assertTrue(all(not w["independent_print_edition_confirmed"] for w in WITNESSES.values()))
    def test_image_screenshot_failed_on_both(self):
        for k in ("A04-BERKELEY-EAL-73602-1A029","A04-CNTS-47696744-61"):
            self.assertIn(("403" if "BERKELEY" in k else "400"),WITNESSES[k]["direct_image_screenshot_result"])
    def test_cnts_page_labels_are_not_pdf_indices(self):
        c=WITNESSES["A04-CNTS-47696744-61"]
        self.assertEqual(c["parsed_page_labels"],[137,138])
        self.assertIsNone(c["specific_pdf_page_index"])
        self.assertIsNone(c["printed_leaf_folio"])
    def test_degree_grid_not_invented(self):
        g=DATA["degree_grid"]
        self.assertEqual(g["raw_cells"],[])
        self.assertEqual(g["reliable_original_print_cells"],0)
        self.assertFalse(g["ocr_numeral_sequences_are_cells"])
    def test_no_12x30_preallocation(self):
        self.assertFalse(DATA["degree_grid"]["assume_12_times_30"])
        # A controlled historic-unit counterexample, not the A04's own unit proof:
        full=Fraction(1461,4) # 365 1/4 old degrees, if this basis applied
        self.assertEqual(full/12,Fraction(487,16)) # 30.4375 per 12th
        self.assertNotEqual(full,12*30)
    def test_table_geometry_remains_unknown(self):
        t=DATA["table_axes"]
        self.assertIsNone(t["actual_rows"])
        self.assertIsNone(t["actual_columns"])
        self.assertIsNone(t["total_cells"])
        self.assertFalse(t["direction_verified"])
    def test_no_astrological_source_laundering(self):
        self.assertIn("No copying values from A03",DATA["anti_leakage_gates"])
        self.assertIn("No E3 historical person blind-test claim",DATA["anti_leakage_gates"])
    def test_ten_vs_ninety_leaves_unresolved(self):
        self.assertEqual(DATA["textual_variants_to_check"][0]["status"],"OCR_OR_EDITION_UNRESOLVED")

def read_a04_degree(*args,**kwargs):
    raise LookupError("A04_ORIGINAL_PRINT_CELL_UNOBSERVED")

class StrictApi(unittest.TestCase):
    def test_no_fake_lookup(self):
        with self.assertRaisesRegex(LookupError,"UNOBSERVED"):
            read_a04_degree("子","女",9,"亥")

if __name__=="__main__":
    unittest.main(verbosity=2)
    print("A04 evidence ledger gates pass; actual source-cell readings remain ZERO.")
