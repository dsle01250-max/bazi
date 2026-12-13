from copy import deepcopy
import unittest

import 三线交叉_TX010_codex as tx


class TestCross(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.s, _, _ = tx.read()
        cls.r = tx.compare(cls.s, cls.m)

    def test_never_impute_own_palace(self):
        for row in [self.r["masked_day"]] + [x["masked"] for x in self.r["candidates"]]:
            self.assertIsNone(row["place"])
            self.assertIsNone(row["on_four"])
        self.assertTrue(self.r["by_day"]["on_four"])

    def test_anchor_collision_and_split(self):
        a, b = self.r["candidates"]
        self.assertTrue(a["matches_context"])
        self.assertFalse(b["matches_context"])
        self.assertEqual(a["seventh"], dict(star="金", address="酉", place="辰", on_four=False))
        self.assertEqual(b["seventh"], self.r["by_day"])
        self.assertNotIn("void", a["seventh"])

    def test_changing_observed_seat_only(self):
        rulers = dict(zip(tx.B, self.s["rulers"]["d"], strict=True))
        a, b = [tx.follow(rulers, "巳", {"水": x}, self.r["four"]) for x in "巳辰"]
        self.assertEqual(a["star"], b["star"])
        self.assertNotEqual(a["on_four"], b["on_four"])

    def test_ren_not_planet(self):
        a, b = [self.r["time_change"][k] for k in "申辰"]
        self.assertEqual((a["derived"], b["derived"]), ("壬申", "戊辰"))
        self.assertEqual(a["day_ruler"], b["day_ruler"])
        self.assertEqual((a["visible_water"], b["visible_water"]), (["壬"], []))
        self.assertNotIn("place", b)

    def test_partial_text(self):
        a, b = self.r["native_controls"]["v9"]["rows"]
        self.assertEqual((a["by_day"], b["by_day"]), ("木", "土"))
        self.assertEqual(a["fixed_if_shared"], b["fixed_if_shared"])
        self.assertEqual((a["hits_day"], b["hits_day"]), (True, False))
        self.assertEqual((a["in_day_void"], b["in_day_void"]), (False, True))
        m = deepcopy(self.m)
        m["readings"]["v9"]["anchor"] = "申上安命未為妻星飛入亥宫"
        with self.assertRaisesRegex(ValueError, "对宫读法"):
            tx.compare(self.s, m)

    def test_independent_role_change(self):
        sj = self.r["sj"]
        self.assertEqual((sj["native"][-1], sj["changed_stem_only"][-1]), ("妻財", "兄弟"))
        s = deepcopy(self.s)
        next(x for x in s["sj"]["native_cases"] if x["id"] == "V03-51")["kin_from_yi"][-1] = "兄弟"
        with self.assertRaisesRegex(ValueError, "三传关系"):
            tx.compare(s, self.m)

    def test_not_modern_positions(self):
        s = deepcopy(self.s)
        for star in s["inputs"]["physical"]:
            star["longitude"] = 0
            star["label"] = "羊"
        self.assertEqual(tx.compare(s, self.m), self.r)
        next(x for x in s["inputs"]["physical"] if x["body"] == "水")["printed"] = "天秤"
        with self.assertRaisesRegex(ValueError, "只取录文"):
            tx.compare(s, self.m)


if __name__ == "__main__":
    unittest.main()
