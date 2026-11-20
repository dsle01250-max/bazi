#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P112: source-gated reconstruction of minggong and mingdu from period texts.

This script intentionally DOES NOT compute full historical natal degrees.
It verifies the twelve-branch rule in Art Dian 567 and audits whether
recorded historical cases have sufficient birth metadata for an independent
E3 comparison. The separate numeric 'liangtianchi' grid is NOT reconstructed.
"""
import json
import unittest

BRANCHES = "子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥".split()
BOOK = {
    "primary_method": "钦定古今图书集成/艺术典/第567卷, 张果星宗一, 安命度法",
    "second_method": "星学大成(四库本)/卷03, 起立命",
    "lookup_figure": "钦定古今图书集成/艺术典/第569卷, 授时过宫度图/命度图",
    "figure_reading": "not independently transcribed from original page",
}
# Only first example explicitly supplies the birth hour 酉. The second
# gives 子宫太阳/午宫命度, with hour implicit, not attested independently.
RULE_EXAMPLES = [
    {"id":"ART567_XU6", "solar_house":"子", "hour":"酉",
     "solar_mansion":"虚", "solar_degree":6, "expected_house":"午",
     "expected_mansion":"星", "expected_degree":5},
    {"id":"ART567_NU3", "solar_house":"子", "hour":None,
     "solar_mansion":"女", "solar_degree":3, "expected_house":"午",
     "expected_mansion":"柳", "expected_degree":4},
]
# Third-party research reconstruction, NOT verified here from the engraved
# table: corresponding same-column entries are 星6 and 柳5, while
# printed examples say 星5 and 柳4. One-column problem remains OPEN.
SECONDARY_GRID_CHECK = [
    {"example_id":"ART567_XU6", "input_column":15,
     "same_column_mansion":"星", "same_column_degree":6,
     "ancient_output_mansion":"星", "ancient_output_degree":5,
     "ancient_output_column":16},
    {"example_id":"ART567_NU3", "input_column":29,
     "same_column_mansion":"柳", "same_column_degree":5,
     "ancient_output_mansion":"柳", "ancient_output_degree":4,
     "ancient_output_column":30},
]
# Record all missing fields; NEVER resolve sixty-year year labels using
# a person's surname or a reported office without independent records.
REQUIRED_E3 = (
    "absolute_year", "month", "day", "calendar_basis", "hour",
    "birthplace", "solar_longitude", "recorded_minggong",
    "recorded_mingdu", "source_page_collation"
)
HISTORICAL_CASES = [
    {"id":"WHITE_OFFICIAL","label":"白布政","sexagenary_year":"己亥",
     "absolute_year":None,"month":4,"day":29,"calendar_basis":None,
     "hour":"子","birthplace":None,"solar_longitude":None,
     "recorded_minggong":None,"recorded_mingdu":"危十二度",
     "source_page_collation":None},
    {"id":"YIYOU_ANON","label":"乙酉生人","sexagenary_year":"乙酉",
     "absolute_year":None,"month":9,"day":30,"calendar_basis":None,
     "hour":"辰","birthplace":None,"solar_longitude":None,
     "recorded_minggong":None,"recorded_mingdu":"尾初度",
     "source_page_collation":None},
    {"id":"PENG_OFFICIAL","label":"彭布政","sexagenary_year":"己未",
     "absolute_year":None,"month":1,"day":None,"calendar_basis":None,
     "hour":"亥","birthplace":None,"solar_longitude":None,
     "recorded_minggong":None,"recorded_mingdu":"角木度",
     "source_page_collation":None},
]

def index(name):
    if name not in BRANCHES:
        raise ValueError(f"unknown earthly branch: {name}")
    return BRANCHES.index(name)

def minggong(sun_house, hour):
    """In 《张果星宗》: birth hour placed on sun house, count to 卯."""
    return BRANCHES[(index(sun_house) + index("卯") - index(hour)) % 12]

def inverse_hour(sun_house, resulting_house):
    """Invert the above discrete twelve-branch rule, not clock minutes."""
    return BRANCHES[(index(sun_house) + index("卯") - index(resulting_house)) % 12]

def candidate_gaps(case):
    return tuple(key for key in REQUIRED_E3 if case.get(key) is None)

def e3_qualified(case):
    return not candidate_gaps(case)

def translation_status():
    return {"minggong_formula":"PRIMARY_TEXT_DISCRETE_EXAMPLE_MATCH",
            "mingdu_two_examples":"ATTESTED_OUTPUTS_NOT_COMPUTABLE_FROM_COMPLETE_GRID",
            "secondary_figure":"ONE_COLUMN_OFFSET_IN_TWO_EXAMPLES_UNVERIFIED_ORIGINAL",
            "true_birth_case_count":sum(e3_qualified(c) for c in HISTORICAL_CASES),
            "precise_birth_time":"HOUR_BRANCH_ONLY",
            "mingdu_from_1628_western_degrees":"FORBIDDEN_WITHOUT_VERSION_MATCH",
            "mingdu_from_1684_qing_degrees":"FORBIDDEN_WITHOUT_VERSION_MATCH",
            "full_historical_natal_E3":"OPEN",
            "remote_CI":"NOT_RUN"}

def translate_degree(sun_mansion, sun_degree, birth_hour):
    """Refuse to supply invented data while 360-cell primary diagram is unverified."""
    raise NotImplementedError("Need original 569 12x30 transfer table, its direction and degree-zero convention")

class P112Tests(unittest.TestCase):
    def test_twelve_branches(self): self.assertEqual(len(BRANCHES),12)
    def test_unique_branches(self): self.assertEqual(len(set(BRANCHES)),12)
    def test_book_example_sun(self): self.assertEqual(minggong("子","酉"),"午")
    def test_book_example_inv(self): self.assertEqual(inverse_hour("子","午"),"酉")
    def test_mid_sun_different_hour(self): self.assertEqual(minggong("午","卯"),"午")
    def test_sun_ming_same_for_mao(self):
        for name in BRANCHES: self.assertEqual(minggong(name,"卯"),name)
    def test_at_zi_hour_plus_three(self):
        for i,b in enumerate(BRANCHES):self.assertEqual(minggong(b,"子"),BRANCHES[(i+3)%12])
    def test_all_solar_hour_pairs_inverse(self):
        for s in BRANCHES:
            for h in BRANCHES:self.assertEqual(inverse_hour(s,minggong(s,h)),h)
    def test_all_solar_houses_bijection(self):
        for s in BRANCHES:self.assertEqual(len({minggong(s,h) for h in BRANCHES}),12)
    def test_all_hours_bijection(self):
        for h in BRANCHES:self.assertEqual(len({minggong(s,h) for s in BRANCHES}),12)
    def test_invalid_solar_house(self):
        with self.assertRaises(ValueError):minggong("错误","酉")
    def test_invalid_birth_hour(self):
        with self.assertRaises(ValueError):minggong("子","错误")
    def test_explicit_hour_only_first_example(self):self.assertEqual([r["hour"] for r in RULE_EXAMPLES],["酉",None])
    def test_book_example_mingdu1(self): self.assertEqual((RULE_EXAMPLES[0]["expected_mansion"],RULE_EXAMPLES[0]["expected_degree"]),("星",5))
    def test_book_example_mingdu2(self): self.assertEqual((RULE_EXAMPLES[1]["expected_mansion"],RULE_EXAMPLES[1]["expected_degree"]),("柳",4))
    def test_printed_second_house_only(self): self.assertEqual(RULE_EXAMPLES[1]["expected_house"],"午")
    def test_secondary_grid_two_cases(self):self.assertEqual(len(SECONDARY_GRID_CHECK),2)
    def test_secondary_first_offset(self):self.assertEqual(SECONDARY_GRID_CHECK[0]["ancient_output_column"]-SECONDARY_GRID_CHECK[0]["input_column"],1)
    def test_secondary_second_offset(self):self.assertEqual(SECONDARY_GRID_CHECK[1]["ancient_output_column"]-SECONDARY_GRID_CHECK[1]["input_column"],1)
    def test_secondary_first_degree_minus1(self):self.assertEqual(SECONDARY_GRID_CHECK[0]["same_column_degree"]-SECONDARY_GRID_CHECK[0]["ancient_output_degree"],1)
    def test_secondary_second_degree_minus1(self):self.assertEqual(SECONDARY_GRID_CHECK[1]["same_column_degree"]-SECONDARY_GRID_CHECK[1]["ancient_output_degree"],1)
    def test_case_count(self):self.assertEqual(len(HISTORICAL_CASES),3)
    def test_records_unique(self):self.assertEqual(len({c["id"] for c in HISTORICAL_CASES}),3)
    def test_record_white_detail(self):self.assertEqual(HISTORICAL_CASES[0]["recorded_mingdu"],"危十二度")
    def test_record_yiyou_detail(self):self.assertEqual(HISTORICAL_CASES[1]["recorded_mingdu"],"尾初度")
    def test_record_peng_detail(self):self.assertEqual(HISTORICAL_CASES[2]["recorded_mingdu"],"角木度")
    def test_white_missing_absolute_year(self):self.assertIn("absolute_year",candidate_gaps(HISTORICAL_CASES[0]))
    def test_yiyou_missing_location(self):self.assertIn("birthplace",candidate_gaps(HISTORICAL_CASES[1]))
    def test_peng_missing_day(self):self.assertIn("day",candidate_gaps(HISTORICAL_CASES[2]))
    def test_all_unqualified(self):self.assertTrue(all(not e3_qualified(c) for c in HISTORICAL_CASES))
    def test_no_exact_birth_year_derived(self):self.assertTrue(all(c["absolute_year"] is None for c in HISTORICAL_CASES))
    def test_no_primary_569_table_claim(self):self.assertIn("not independently",BOOK["figure_reading"])
    def test_never_fill_mingdu_automatically(self):
        with self.assertRaises(NotImplementedError):translate_degree("虚",6,"酉")
    def test_gate_e3_zero(self):self.assertEqual(translation_status()["true_birth_case_count"],0)
    def test_gate_unfinished_mingdu(self):self.assertIn("NOT_COMPUTABLE",translation_status()["mingdu_two_examples"])
    def test_gate_version_control(self):self.assertTrue(translation_status()["mingdu_from_1628_western_degrees"].startswith("FORBIDDEN"))
    def test_gate_historical_not_full_e3(self):self.assertEqual(translation_status()["full_historical_natal_E3"],"OPEN")
    def test_gate_ci(self):self.assertEqual(translation_status()["remote_CI"],"NOT_RUN")

if __name__ == "__main__":
    import sys
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps({"method":BOOK, "historical_samples":HISTORICAL_CASES,
                          "missing":{c["id"]:candidate_gaps(c) for c in HISTORICAL_CASES},
                          "status":translation_status()},ensure_ascii=False,indent=2))
