#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P121: historical tabletop counting algorithm and versioned row-end labels.
All glyphs from modern PDF machine descriptions are CANDIDATES, NOT facsimile
readings. Mathematical tests are not historical blind tests.
Text: 《辍耕录》卷29《日家安命法》; 《直斋书录解题》卷12;
      《四库全书总目》卷111. Matrix: late printed 《南村辍耕录》 PDF
      auto-extracted at printed pages 452-453 (unverified individual ink).
"""
import json
import unittest

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
CLOCK_REFERENCE = "卯"
HISTORICAL_TEXT = {
    "title": "百中经",
    "chapter": "日家安命法",
    "name_of_table": "周天宿度十二宫",
    "older_pages_recorded": 10,
    "condensed_pages_recorded": 1,
    "table_column_glyphs_verified": 0,
    "dated_real_natal_cases": 0,
}
# From secondary source of 张果星宗宫界, not the same old 《百中经》 print.
ZHANGGUO = {
    "子": ("女", 2), "丑": ("斗", 4), "寅": ("尾", 3),
    "卯": ("氐", 1), "辰": ("轸", 10), "巳": ("张", 15),
    "午": ("柳", 3), "未": ("井", 8), "申": ("毕", 6),
    "酉": ("胃", 3), "戌": ("奎", 1), "亥": ("危", 12),
}
# These 11 rows are low-confidence MACHINE EXTRACTED figures, no visual check.
# The 辰 row showed "参十", whereas the corresponding earlier label is 轸十:
# leave it missing, DO NOT silently emend to 轸十.
PDF_CANDIDATE = {
    "子": ("女", 2), "丑": ("斗", 4), "寅": ("尾", 3),
    "卯": ("氐", 2), "辰": None, "巳": ("张", 15),
    "午": ("柳", 4), "未": ("井", 9), "申": ("毕", 7),
    "酉": ("胃", 4), "戌": ("奎", 2), "亥": ("危", 13),
}
# P116 text case inputs were already used to validate P112's formula:
# do NOT classify these as independent blinded holdouts.
TEXT_CASES = [("辰", "子", "未"), ("寅", "午", "亥")]
P120_UNTESTED_PREDICTIONS = [
    ("子", ("虚", 6), "丑", ("斗", 17)),
    ("子", ("女", 3), "丑", ("斗", 3)),
    ("丑", ("斗", 19), "子", ("虚", 8)),
]

def branch_index(name):
    if name not in BRANCHES:
        raise ValueError("unknown branch")
    return BRANCHES.index(name)

def step_count(hour):
    return (branch_index(CLOCK_REFERENCE) - branch_index(hour)) % 12

def count_down_minggong(sun_palace, hour):
    # CONDITIONAL interpretation: table palace order increases 子→丑...
    # and hour labels increase one step per row, with modular wrap.
    s = branch_index(sun_palace)
    h = branch_index(hour)
    palace = s
    cursor = h
    n = 0
    while cursor != branch_index(CLOCK_REFERENCE):
        cursor = (cursor + 1) % 12
        palace = (palace + 1) % 12
        n += 1
        if n > 11:
            raise RuntimeError("nonterminating branch cycle")
    return BRANCHES[palace]

def closed_form_minggong(sun_palace, hour):
    return BRANCHES[(branch_index(sun_palace) + 3 - branch_index(hour)) % 12]

def reverse_direction_candidate(sun_palace, hour):
    return BRANCHES[(branch_index(sun_palace) - step_count(hour)) % 12]

def chart_label_audit():
    out = []
    for branch in BRANCHES:
        old = ZHANGGUO[branch]
        new = PDF_CANDIDATE[branch]
        if new is None:
            status = "GLYPH_UNRESOLVED"
            delta = None
        elif new[0] != old[0]:
            status = "MANSION_DISAGREEMENT"
            delta = None
        else:
            delta = new[1] - old[1]
            status = "SAME_LABEL" if delta == 0 else "ONE_LABEL_LATER" if delta == 1 else "OTHER_DELTA"
        out.append({"palace": branch, "secondary_zhangguo": old,
                    "machine_candidate": new, "delta": delta, "status": status})
    return out

def report():
    rows = chart_label_audit()
    return {
        "title_of_reported_book": HISTORICAL_TEXT["title"],
        "documented_ten_to_one_leaf_compaction": True,
        "forward_count_from_hour_to_mao_cases": [count_down_minggong(s,h)==m for s,h,m in TEXT_CASES],
        "reverse_direction_cases": [reverse_direction_candidate(s,h)==m for s,h,m in TEXT_CASES],
        "formula_agreement_144_of_144": sum(count_down_minggong(s,h)==closed_form_minggong(s,h)
                                            for s in BRANCHES for h in BRANCHES),
        "printed_table_exists_in_PDF_extraction": True,
        "original_glyphs_independently_read": HISTORICAL_TEXT["table_column_glyphs_verified"],
        "row_label_candidates": rows,
        "same_numeric_labels": sum(x["status"]=="SAME_LABEL" for x in rows),
        "plus_one_numeric_labels": sum(x["status"]=="ONE_LABEL_LATER" for x in rows),
        "unresolved_labels": sum(x["status"]=="GLYPH_UNRESOLVED" for x in rows),
        "P117_two_fitted_numeric_labels_reappear_in_extraction":
            PDF_CANDIDATE["未"] == ("井",9) and PDF_CANDIDATE["亥"] == ("危",13),
        "P117_historical_same_epoch_alignment_proven": False,
        "P120_three_predictions_checked_by_historical_holdouts": 0,
        "multiple_Baizhong_versions_in_Song_bibliography": True,
        "Qing_catalogue_mentions_multiple_calendar_parameters": True,
        "catalogue_means_original_table_survives": False,
        "full_independent_historical_natal_case_E3": "OPEN",
        "large_PDF_original_glyph_screenshot": "FAILED_SOURCE_SIZE_LIMIT",
        "remote_CI": "NOT_RUN",
    }

class P121Tests(unittest.TestCase):
    def test_twelve_branches(self): self.assertEqual(len(BRANCHES),12)
    def test_hour_mao_zero_steps(self): self.assertEqual(step_count("卯"),0)
    def test_hour_zi_three_steps(self): self.assertEqual(step_count("子"),3)
    def test_hour_wu_nine_steps(self): self.assertEqual(step_count("午"),9)
    def test_hour_chen_11_steps(self): self.assertEqual(step_count("辰"),11)
    def test_144_exhaustive_equivalence(self): self.assertEqual(report()["formula_agreement_144_of_144"],144)
    def test_12_unique_targets_each_solar(self):
        for s in BRANCHES:
            self.assertEqual(len({count_down_minggong(s,h) for h in BRANCHES}),12)
    def test_P116_A(self): self.assertEqual(count_down_minggong("辰","子"),"未")
    def test_P116_B(self): self.assertEqual(count_down_minggong("寅","午"),"亥")
    def test_P116_A_reverse_fails(self): self.assertNotEqual(reverse_direction_candidate("辰","子"),"未")
    def test_P116_B_reverse_fails(self): self.assertNotEqual(reverse_direction_candidate("寅","午"),"亥")
    def test_no_hour_typo(self):
        with self.assertRaises(ValueError):count_down_minggong("辰","?")
    def test_no_solar_typo(self):
        with self.assertRaises(ValueError):count_down_minggong("?","子")
    def test_baizhong_name(self): self.assertEqual(HISTORICAL_TEXT["title"],"百中经")
    def test_baizhong_10_leaves(self): self.assertEqual(HISTORICAL_TEXT["older_pages_recorded"],10)
    def test_condensed_one_leaf(self): self.assertEqual(HISTORICAL_TEXT["condensed_pages_recorded"],1)
    def test_12_candidate_rows(self): self.assertEqual(len(PDF_CANDIDATE),12)
    def test_missing_chen_gloss(self): self.assertIsNone(PDF_CANDIDATE["辰"])
    def test_4_same(self): self.assertEqual(report()["same_numeric_labels"],4)
    def test_7_plusone(self): self.assertEqual(report()["plus_one_numeric_labels"],7)
    def test_1_unresolved(self): self.assertEqual(report()["unresolved_labels"],1)
    def test_candidate_wei9(self): self.assertEqual(PDF_CANDIDATE["未"],("井",9))
    def test_candidate_hai13(self): self.assertEqual(PDF_CANDIDATE["亥"],("危",13))
    def test_p117_numeric_pair(self): self.assertTrue(report()["P117_two_fitted_numeric_labels_reappear_in_extraction"])
    def test_not_history_identical(self): self.assertFalse(report()["P117_historical_same_epoch_alignment_proven"])
    def test_not_original_ink(self): self.assertEqual(report()["original_glyphs_independently_read"],0)
    def test_p120_predictions_still_unverified(self): self.assertEqual(report()["P120_three_predictions_checked_by_historical_holdouts"],0)
    def test_pred_registration_count(self): self.assertEqual(len(P120_UNTESTED_PREDICTIONS),3)
    def test_versions_not_identical(self): self.assertTrue(report()["multiple_Baizhong_versions_in_Song_bibliography"])
    def test_catalogue_not_survival(self): self.assertFalse(report()["catalogue_means_original_table_survives"])
    def test_no_e3(self): self.assertEqual(report()["full_independent_historical_natal_case_E3"],"OPEN")
    def test_ci_not_run(self): self.assertEqual(report()["remote_CI"],"NOT_RUN")
    def test_json(self): self.assertEqual(len(json.loads(json.dumps(report(),ensure_ascii=False))["row_label_candidates"]),12)

if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:
        print(json.dumps(report(),ensure_ascii=False,indent=2))
