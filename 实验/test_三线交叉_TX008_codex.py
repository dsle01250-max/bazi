"""TX008: fail on changed witnesses, permit non-identifying readings."""
import copy
import unittest

import 三线交叉_TX008_codex as tx


class TX008(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.s, prov = tx.load()
        cls.a = tx.run(cls.m, cls.s, prov)

    def test_crossed_readings(self):
        f = self.a["fire"]["candidates"]
        self.assertTrue(f["丙"]["month_match"])
        self.assertFalse(f["丙"]["noon_stage_match"])
        self.assertFalse(f["丁"]["month_match"])
        self.assertTrue(f["丁"]["noon_stage_match"])
        self.assertEqual(f["丙"]["literal_matches"], ["亥"])
        self.assertEqual(f["丁"]["literal_matches"], ["子"])

    def test_swapped_ir_projection(self):
        s = copy.deepcopy(self.s)
        row = next(x for x in s["ir138"]["stem_rows"] if x["stem"] == "丁")
        row["yin_yang"], row["element_forward"] = row["element_forward"], row["yin_yang"]
        with self.assertRaisesRegex(ValueError, "生旺墓"):
            tx.fire(self.m, s)

    def test_changed_plate(self):
        m = copy.deepcopy(self.m)
        m["tables"]["B15"]["丁"] = m["tables"]["B15"]["丙"]
        with self.assertRaisesRegex(ValueError, "两影本"):
            tx.fire(m, self.s)

    def test_one_hour_misread(self):
        m = copy.deepcopy(self.m)
        m["hour_readings"]["S111"][3] = "亥子"
        with self.assertRaisesRegex(ValueError, "时例"):
            tx.fire(m, self.s)

    def test_address_scope(self):
        a = self.a["addressing"]
        self.assertEqual([a[k]["group"] for k in ("方位", "支元", "三合")], ["金水水", "土水水", "火木水"])
        self.assertEqual({k for k, r in a.items() if r["both_and_only"]}, {"方位"})
        self.assertEqual(set(a["方位"]["extra"]), set("申酉丑"))
        self.assertEqual(self.a["split_within_yi"], {"方位": [], "支元": [], "三合": ["水"]})

    def test_opposite_is_not_triad(self):
        s = copy.deepcopy(self.s)
        r = s["g875"]["rows"][0]
        r["byOpp"] = [r["sheng"], r["wang"], r["mu"]]
        with self.assertRaisesRegex(ValueError, "GZ875"):
            tx.maps(s)

    def test_chen_omitted(self):
        with self.assertRaisesRegex(ValueError, "神峰"):
            tx.run(dict(self.m, s113_few="子丑寅卯巳午"), self.s, {})
        self.assertEqual(self.a["sf_additional"], ["辰"])
        self.assertIsNone(self.a["geng"]["辰"]["yuan"])

    def test_unobserved_wei_not_imputed(self):
        self.assertEqual(self.a["conflicts"], ["巳", "午"])
        w = self.a["geng"]["未"]
        self.assertEqual((w["stage"], w["positions"]["方位"], w["positions"]["支元"]),
                         ("冠带", "火", "土"))
        self.assertIsNone(w["yuan"])
        self.assertFalse(w["sf_few"])


if __name__ == "__main__":
    unittest.main()
