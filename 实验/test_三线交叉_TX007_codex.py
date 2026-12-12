"""Counterexamples and fail-closed controls for TX007."""
import unittest

import 三线交叉_TX007_codex as tx


class TestTX007(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.s, provenance = tx.load()
        cls.result = tx.run(cls.m, cls.s, provenance)

    def test_changing_key(self):
        a = self.result
        self.assertEqual(a["equal_graph_only"], ["乙丑"])
        self.assertEqual(a["ruler_to_wealth"], {"水": ["土", "金"], "土": ["土", "金"]})
        self.assertEqual(a["wealth_to_ruler"], {"土": ["土", "水"], "金": ["土", "水"]})
        self.assertEqual(a["ruler_to_officer"], {"水": ["水", "金"]})

    def test_legal_hours(self):
        self.assertEqual([x["hour"] for x in self.result["conditional_inputs"]],
                         ["辛巳", "甲申"] * 2 + ["乙巳", "戊申"] * 2)
        with self.assertRaisesRegex(ValueError, "阴阳"):
            tx.hour({1: 2}, "乙申", "巳")

    def test_changed_midnight(self):
        s = dict(self.s, hours={"fieldRows": [dict(x, s=0) if x["role"] == "midnight"
                                                 and x["d"] == 1 else x
                                                 for x in self.s["hours"]["fieldRows"]]})
        with self.assertRaisesRegex(ValueError, "乙庚"):
            tx.selector(s)

    def test_wrong_ruler(self):
        d = list(self.s["rulers"]["d"])
        d[5] = "火"
        with self.assertRaisesRegex(ValueError, "归属"):
            tx.selector(dict(self.s, rulers={"d": d}))

    def test_omitted_branch_in_one_edition(self):
        books = self.m["readings"]
        bad = dict(books, B=dict(books["B"], yi_few="子丑寅卯午"))
        with self.assertRaisesRegex(ValueError, "分组异文"):
            tx.audit_cases(self.s, bad, {})

    def test_example_not_completed_from_table(self):
        case = self.result["six_yi"]
        self.assertEqual(case["by_ruler"], {"水": ["多", "少"]})
        self.assertEqual(case["conflicts"], ["巳", "午"])
        self.assertEqual(case["unlisted"], "辰未酉戌亥")
        self.assertEqual(case["added_in_shenfeng"], "辰")

    def test_address_changes(self):
        case = self.result["exploratory"]
        self.assertEqual(case["locations"], {"day_branch": ["辰", False],
                                              "stem_birth": ["亥", True],
                                              "sound_birth": ["寅", False]})
        self.assertEqual(case["separate_hour"], {"hour": "甲子", "direct": "子", "sound_peak": "酉"})
        bad = dict(self.s, y47=self.s["y47"].replace("金旺于酉", "金旺于申"))
        with self.assertRaisesRegex(ValueError, "垣城帝座"):
            tx.addresses(bad, self.m["readings"])


if __name__ == "__main__":
    unittest.main()
