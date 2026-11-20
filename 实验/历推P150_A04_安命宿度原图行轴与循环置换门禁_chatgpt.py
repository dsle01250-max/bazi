#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P150 A04 evidence & cyclic-row traversal, stdlib-only.
Run from repository: python3 实验/历推P150_A04_安命宿度原图行轴与循环置换门禁_chatgpt.py
No original historical DEGREE VALUE is generated or imported from A03.
"""
import json
import unittest
from pathlib import Path
PATH=Path(__file__).with_name("历推P150_A04_可见原图_图轴与版次互斥证据账_chatgpt.json")
M=json.loads(PATH.read_text(encoding="utf-8"))
BRANCHES="子丑寅卯辰巳午未申酉戌亥"

def rotate_solar_degree_column(solar_row:str, birth_hour:str, opaque_column):
    """Conditional grid traversal: hour label is laid atop solar row,
    count downward over 12 branches until 卯. Column must stay an OPAQUE
    identifier. Actual degree cells cannot be read by this function.
    """
    if solar_row not in BRANCHES or birth_hour not in BRANCHES:
        raise ValueError("a known branch for both inputs is required")
    if opaque_column is None:
        raise LookupError("A04_TABLE_DEGREE_COLUMN_UNOBSERVED")
    row=BRANCHES[(BRANCHES.index(solar_row)+BRANCHES.index("卯")-BRANCHES.index(birth_hour))%12]
    return row,opaque_column

def lookup_historical_degree(row,column):
    raise LookupError("A04_ORIGINAL_NUMERIC_DEGREE_CELL_UNOBSERVED")

class TestP150(unittest.TestCase):
    def test_commons_image_exact_metadata(self):
        w=M["image_witness"]
        self.assertEqual((w["pixel_width"],w["pixel_height"]),(1600,1281))
        self.assertEqual(w["upload_date"],"2018-03-16")
        self.assertEqual(w["metadata_sha1"],"64f8197deb5795e6a9f0b642005c19443afd8500")
    def test_uploaded_image_has_no_imprint(self):
        w=M["image_witness"]
        self.assertIsNone(w["image_historical_imprint"])
        self.assertEqual(w["status"],"REAL_VIEWABLE_IMAGE_BUT_UNATTRIBUTED_EDITION")
    def test_axis_branches_readable(self):
        self.assertEqual("".join(M["image_witness"]["visual_observations"]["right_outer_branch_axis_top_to_bottom"]),BRANCHES)
        self.assertEqual(M["image_witness"]["visual_observations"]["row_count"],12)
    def test_no_numeric_cells_read_yet(self):
        self.assertEqual(M["key_evidence_status"]["numeric_degree_cells_verified"],0)
        self.assertEqual(M["image_witness"]["visual_observations"]["degree_cells_verified"],[])
    def test_mansion_labels_not_equal_degree_cells(self):
        self.assertEqual(len(M["image_witness"]["visual_observations"]["visible_mansion_name_candidates"]),3)
        self.assertEqual(M["image_witness"]["visual_observations"]["candidates_type"],"VISIBLE_LABEL_FRAGMENTS_NOT_DEGREE_CELLS")
    def test_modern_pdf_partial_ocr_not_complete_table(self):
        p=M["counter_witness"]
        self.assertEqual(p["machine_transcribed_part_columns"],10)
        self.assertIsNone(p["complete_column_count"])
    def test_berkeley_and_ncl_are_distinct_catalog_date_claims(self):
        items=M["catalog_witnesses"]
        self.assertEqual(items[0]["catalog_range"],[1522,1572])
        self.assertEqual(items[1]["catalog_year"],1604)
        self.assertTrue(all(w["shared_woodblocks_with_other_records"] is None for w in items))
    def test_known_solar_hour_example_from_1657_version(self):
        # Separate witness text, NOT one actual degree-table cell:
        self.assertEqual(rotate_solar_degree_column("午","子","COL?"),("酉","COL?"))
        self.assertEqual(rotate_solar_degree_column("午","寅","COL?"),("未","COL?"))
    def test_full_12x12_row_permutation(self):
        for s in BRANCHES:
            for h in BRANCHES:
                target,col=rotate_solar_degree_column(s,h,"C_SYNTHETIC")
                self.assertIn(target,BRANCHES)
                self.assertEqual(col,"C_SYNTHETIC")
        self.assertEqual(len({rotate_solar_degree_column(s,"子","C")[0] for s in BRANCHES}),12)
    def test_crossing_row_bottom_wraps(self):
        self.assertEqual(rotate_solar_degree_column("亥","子","C"),("寅","C"))
        self.assertEqual(rotate_solar_degree_column("亥","卯","C"),("亥","C"))
    def test_refuse_unknown_column(self):
        with self.assertRaisesRegex(LookupError,"UNOBSERVED"):
            rotate_solar_degree_column("子","酉",None)
    def test_no_ancient_degree_invention(self):
        with self.assertRaisesRegex(LookupError,"UNOBSERVED"):
            lookup_historical_degree("子","女二")
    def test_captions_not_date_evidence(self):
        self.assertEqual(M["image_witness"]["caption_date_approx"],1366)
        self.assertIsNone(M["image_witness"]["image_historical_imprint"])
    def test_no_historical_blind_validation(self):
        self.assertEqual(M["key_evidence_status"]["ancient_person_holdout_cases"],0)
        self.assertFalse(M["key_evidence_status"]["historical_transmission_attribution_proven"])

if __name__=="__main__":
    unittest.main(verbosity=2)
    print("PASS: provenance/row-permutation gates; original degree cells remain zero.")
