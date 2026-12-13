import unittest
from copy import deepcopy
from itertools import permutations

import 三线交叉_TX011_codex as t


class TestLocal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.s, _, _ = t.read()
        cls.cases = cls.m["operators"]

    def test_active_and_blocked_not_just_two_names(self):
        self.assertTrue(t.split(self.cases[0])["refutes_shared_switch"])
        copy = deepcopy(self.cases[0])
        copy["effect"][1][2] = True
        self.assertFalse(t.split(copy)["refutes_shared_switch"])

    def test_no_backfilling_assistance(self):
        result = t.split(self.cases[1], omit_assist=True)
        self.assertFalse(result["refutes_shared_switch"])
        self.assertIsNone(result["edges"][1]["active"])
        self.assertFalse(result["edges"][0]["active"])

    def test_competing_defaults(self):
        stars = self.cases[:2]
        self.assertEqual(t.priority_conflicts(stars, "克"), ["zmetal:83"])
        self.assertEqual(t.priority_conflicts(stars, "克", True), [])
        self.assertEqual(t.priority_conflicts(stars, "生助", True), ["x:15"])

    def test_relation_not_surface_subject(self):
        self.assertEqual(t.transfer("壬","泄","辛"), "辛生壬")
        self.assertEqual(t.transfer("戊","泄","丙"), "丙生戊")
        self.assertEqual(t.transfer("火","克","金"), "火克金")

    def test_day_between_is_not_a_universal_barrier(self):
        for g in self.m["orders"]:
            tab = t.order_group(g)
            self.assertFalse(tab["set_only_possible"])
            self.assertEqual(tab["mismatches"]["adjacent"], [g["order"][2]])
            self.assertEqual(tab["mismatches"]["specific"], [])
            self.assertTrue(tab["location_and_specific_indistinguishable"])

    def test_structural_control_not_more_textual_cases(self):
        # Two targets + the named third party fill all non-day slots.
        for a,b,c in permutations("ABX"):
            p = t.placement(a+b+"D"+c, "AB", "X")
            self.assertEqual(p["not_endpoints"], p["specific"])
        # If one endpoint can be the day, the two hypotheses can separate.
        p = t.placement("AXDB", "AD", "X")
        self.assertTrue(p["not_endpoints"])
        self.assertFalse(p["specific"])

    def test_no_repeated_stem_ambiguity(self):
        with self.assertRaises(ValueError):
            t.placement("癸甲甲戊","戊癸","甲")

    def test_rescue_is_a_different_question(self):
        self.assertTrue(t.inherited(self.s)["rescue"]["childRestrainsAttacker"])
        bad = deepcopy(self.s)
        bad["res"]["rescue"]["child"] = "水"
        with self.assertRaisesRegex(ValueError, "GZ1204"):
            t.inherited(bad)

    def test_source_identity(self):
        item = self.m["witness"]
        page = t.DIR / item["file"]
        t.verify(page, item)
        with self.assertRaises(ValueError):
            t.verify(page, dict(item, sha256="0"*64))


if __name__ == "__main__":
    unittest.main()
