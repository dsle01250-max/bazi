"""Mutation tests for the six TX004 addresses and the Daquan diagrams."""
from copy import deepcopy
import unittest

import 三线交叉_TX004_codex as tx


class WitnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m, cls.s, _ = tx.load()

    def test_collisions_and_non_gate(self):
        m = deepcopy(self.m)
        m["readings"].reverse()
        out = tx.compare(m, self.s)
        self.assertEqual(out["ding_ji_upper"], "巳卯丑亥")
        self.assertEqual(out["ten_day_else_depth_misses"],
                         [{"day": "癸卯", "predicted": "亥酉未", "seen": "丑亥酉"}])
        self.assertEqual(out["tan_internal_conflicts"],
                         [{"day": "乙卯", "k": 7, "main": "午丑申", "note": "亥",
                           "note_in_candidates": False}])
        self.assertIsNone(out["rows"][4]["tan_main"])

    def test_diagram_with_optional_generals(self):
        dq = tx.book_examples(self.s)
        self.assertEqual(dq["九丑"]["lessons"], ["乙寅", "寅子", "卯丑", "丑亥"])
        self.assertEqual([x["chain"] for x in dq.values() if isinstance(x, dict)],
                         ["丑亥酉", "亥酉未", "亥酉未"])

    def test_corrupt_diagram(self):
        for i, text, err in ((69, "亥 丑 寅 子", "原图四课"), (61, "辰白", "传序"),
                             (67, "亥 丑 子 寅", "四课行不唯一")):
            with self.subTest(line=i):
                lines = self.s["dq10"].splitlines()
                lines[i-1] = text
                if i == 67:
                    lines[67] = "丑卯寅乙"
                with self.assertRaisesRegex(ValueError, err):
                    tx.book_examples(dict(self.s, dq10="\n".join(lines)))

    def test_duplicate_address_and_model_backfill(self):
        for col, value, err in ((1, 6, "重复输入"), (5, "亥酉未", "底本")):
            m = deepcopy(self.m)
            m["readings"][0][col] = value
            with self.assertRaisesRegex(ValueError, err):
                tx.compare(m, self.s)

    def test_wrong_xun(self):
        with self.assertRaisesRegex(ValueError, "旧录"):
            tx.compare(self.m, dict(self.s, gz280=self.s["gz280"].replace("亥酉未", "丑亥酉")))


if __name__ == "__main__":
    unittest.main()
