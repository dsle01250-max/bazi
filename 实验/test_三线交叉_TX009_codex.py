import json
import unittest

import 三线交叉_TX009_codex as tx


class TestTX009(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = tx.run()
        cls.first = cls.result["v8_first_group"]["reading"]
        cls.other = cls.result["v9_note"]["reading"]
        cls.tables = cls.result["alignment"]

    def test_asset_mutation(self):
        item = json.loads((tx.DIR / "sources.json").read_bytes())["windows"]["B796"]
        path = tx.DIR / "witness" / "B796.jpg"
        tx.verify(path, item)
        with self.assertRaises(ValueError):
            tx.verify(path, dict(item, sha256="0"*64))

    def test_split_by_year(self):
        cal = self.result["calibration"]
        self.assertEqual(len(cal), 10)
        self.assertEqual(cal["乙丑"], dict(pair="戌亥", parity="亥", half="戌"))
        self.assertEqual(cal["庚午"], dict(pair="戌亥", parity="戌", half="亥"))
        self.assertEqual(cal["己巳"], dict(pair="戌亥", parity="亥", half="亥"))

    def test_direction_and_anchor(self):
        a = self.first["checks"]
        self.assertIsNone(self.result["v8_main"]["year"])
        self.assertTrue(a["日时"]["hits"]["pair"])
        self.assertTrue(a["日月"]["hits"]["pair"])
        self.assertFalse(a["时日"]["hits"]["pair"])
        self.assertFalse(a["年时"]["hits"]["pair"])
        self.assertEqual(self.result["tx008_direction_checks"], 8)

    def test_two_day_selectors_disagree_in_opposite_directions(self):
        self.assertEqual(self.first["checks"]["日时"]["hits"],
                         dict(pair=True, parity=False, half=True))
        self.assertEqual(self.other["checks"]["日时"]["hits"],
                         dict(pair=True, parity=True, half=False))
        self.assertEqual(self.other["checks"]["年时"]["head"], "甲申")
        self.assertFalse(self.other["checks"]["时日"]["hits"]["pair"])

    def test_not_a_matched_control(self):
        self.assertEqual(self.first["crosses"], ["月日", "日时"])
        self.assertEqual(self.other["crosses"], [])
        self.assertEqual(self.other["opposes"], ["月日"])
        self.assertFalse(self.first["fire_set"])
        self.assertTrue(self.other["fire_set"])
        self.assertEqual(self.other["canopy_if_other"]["日"]["other"], ["年"])
        self.assertEqual(self.other["canopy_if_other"]["年"]["other"], [])

    def test_no_reordering_repairs_a(self):
        t = self.tables["A"]
        self.assertEqual(t["expected"][3], "甲辰")
        self.assertEqual(t["permutations"], 5040)
        self.assertEqual(t["matches"], [])
        self.assertEqual([i for i, ok in enumerate(t["printed_ok"]) if not ok], [3])

    def test_no_silent_emendation(self):
        a, b, hybrid = (self.tables[k] for k in ("A", "B", "A_if_B4"))
        self.assertEqual(a["rows"][3], "丁亥庚辰")
        self.assertEqual(b["rows"][3], "乙亥庚辰")
        self.assertEqual(b["matches"], [[1,2,3,4,5], [1,5,3,4,2]])
        self.assertEqual(len(hybrid["matches"]), 8)
        self.assertTrue(all(hybrid["printed_ok"]))

    def test_month_wrap_and_invalid_pair(self):
        starts = {k: tx.STEMS.index(v[0]) for k, v in self.result["month_starts"].items()}
        self.assertEqual(tx.month(starts, "庚辰", "丑"), "己丑")
        self.assertEqual(tx.month(starts, "乙亥", "辰"), "庚辰")
        with self.assertRaises(ValueError):
            tx.month(starts, "乙戌", "辰")
        with self.assertRaisesRegex(ValueError, "年月不合"):
            tx.profile({"starts": starts}, "丁亥", "庚辰", "乙亥", "甲申")


if __name__ == "__main__":
    unittest.main()
