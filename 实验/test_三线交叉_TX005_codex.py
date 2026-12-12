"""TX005: address, role and missing-input controls on the actual comparison."""
from copy import deepcopy
import unittest

import 三线交叉_TX005_codex as tx


class MatchedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.s, _ = tx.load()
        cls.result = tx.compare(cls.m, cls.s)

    def test_strata_and_sensitivity(self):
        r = self.result
        rows = r["pairs"]
        self.assertEqual(len({p["id"] for p in rows}), 144)
        self.assertEqual(sum(p["differs"] for p in rows), 41)
        strict = [p for p in rows if p["group"].startswith("同条件")]
        self.assertEqual(len(strict), 36)
        self.assertEqual([p["id"] for p in strict if p["group"] == "同条件涉害"], [tx.KNOWN])
        self.assertEqual(r["new_strict"], ["丁卯/己卯/2"])
        self.assertEqual(len(r["strict_without_ocr"]), 30)
        self.assertTrue(set(r["strict_disagreements"]) <= set(r["strict_without_ocr"]))

    def test_candidate_and_role(self):
        second = tx.mechanism("己卯", 11)
        self.assertEqual((second["slots"], second["kept"]), ("4", "丑"))
        self.assertNotIn("子", second["upper"])
        self.assertNotIn("寅", tx.mechanism("己卯", 9)["upper"])
        self.assertEqual(self.result["printed"]["tracks"]["丑子亥"]["stems"], "丁丙乙")
        self.assertFalse(self.result["sj"]["v03-e"]["matches"])
        self.assertTrue(self.result["sj"]["v04-b"]["matches"])
        m = deepcopy(self.m)
        m["sj"]["v04-b"][4] = "上神"
        self.assertFalse(tx.compare(m, self.s)["sj"]["v04-b"]["matches"])

    def test_addresses_and_transmission_substitution(self):
        bad = deepcopy(self.s["Y"])
        bad["all"][0] = bad["all"][1]
        with self.assertRaisesRegex(ValueError, "重复输入"):
            tx.grid(dict(self.s, Y=bad))
        m = deepcopy(self.m)
        m["table_by_ju"]["己卯"]["2"][1] = "丑子亥"
        with self.assertRaisesRegex(ValueError, "己卯2"):
            tx.compare(m, self.s)
        with self.assertRaisesRegex(ValueError, "毕法赋"):
            tx.compare(self.m, dict(self.s, Bifa=self.s["Bifa"].replace("初传丁丑加寅", "初传丙子加丑")))

    def test_block_and_controls(self):
        a = self.result["adjacent"]
        self.assertEqual([a["total"], a["eligible"], len(a["rejected_by_other_ju"]),
                          len(a["rejected_by_image"]), a["pending"]], [590, 375, 205, 10, []])
        self.assertEqual(len(a["hits"]), 6)
        self.assertEqual(sum(h["same_titles"] is False for h in a["hits"]), 5)
        only, = [h for h in a["hits"] if h["same_titles"]]
        self.assertEqual((only["days"], only["start"]), (["戊寅", "己卯"], 2))
        self.assertEqual(only["triples"], only["pred_left"])
        self.assertTrue(all(a != b for a, b in zip(only["triples"], only["pred_right"])))

    def test_missing_is_not_difference(self):
        m = deepcopy(self.m)
        m["exclusion_witness"] = []
        del m["table_by_ju"]["戊寅"]["3"]
        a = tx.compare(m, self.s)["adjacent"]
        self.assertEqual(len(a["pending"]), 10)
        self.assertIsNone(next(h for h in a["hits"] if h["days"][0] == "戊寅")["same_titles"])

    def test_not_backfilled_from_prediction(self):
        m = deepcopy(self.m)
        m["table_by_ju"]["戊寅"]["3"][0] = "異名"
        for row in m["images"]:
            if row[0] == "丁丑":
                self.assertEqual(row[2][1], "子")
                row[2] = row[2][0] + "丑" + row[2][2:]
        r = tx.compare(m, self.s)
        self.assertFalse(any(h["same_titles"] for h in r["adjacent"]["hits"]))
        self.assertIn("丁丑/己丑/2", r["new_strict"])


if __name__ == "__main__":
    unittest.main()
