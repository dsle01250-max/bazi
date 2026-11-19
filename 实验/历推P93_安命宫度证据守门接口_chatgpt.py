#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P93 source-constrained ancient natal-palace / degree-map engine.

Python 3 standard library. This is a research interface, not a validated
universal chart calculator. Chinese branches are PALACE labels, not western
Aries-first zodiac indices. The partial four-palace 30-slot table is a
SECONDARY transcription, not a verified 1726 scan. Never silently choose
a column offset, epoch, direction, or calendrical day boundary.
"""
import json
import sys
import unittest
from decimal import Decimal as D, ROUND_HALF_UP
from fractions import Fraction

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
RULE = "BIRTH_HOUR_AT_SUN_PALACE_COUNT_FORWARD_TO_MAO"
TABLE_SOURCE = ("modern_partial_transcription_of_1726_569_"
                "https://lhttjdr.github.io/calendar/docs/folk/qizheng")
UNCERTAIN_CELLS = {("子", 1), ("子", 12), ("子", 21),
                   ("丑", 1), ("巳", 10), ("午", 15)}

def desc(lodge, hi, lo):
    return [(lodge, i) for i in range(hi, lo - 1, -1)]

PARTIAL_TABLE = {
    "子": desc("危", 11, 1) + desc("虚", 9, 1) + desc("女", 11, 2),
    "丑": [("女", 1), ("女", 0)] + desc("牛", 6, 0) + desc("斗", 23, 3),
    "巳": desc("轸", 9, 1) + desc("翼", 19, 1) + desc("张", 16, 15),
    "午": desc("张", 14, 1) + desc("星", 6, 1) + desc("柳", 13, 4),
}
assert len(PARTIAL_TABLE) == 4
assert all(len(v) == 30 for v in PARTIAL_TABLE.values())

def palace_count(solar_palace=None, birth_hour=None, rule=RULE):
    """Return only a textual-rule palace; this is not actual Ascendant."""
    base = {"rule": rule, "solar_palace": solar_palace, "birth_hour": birth_hour,
            "palace": None}
    if solar_palace is None or birth_hour is None:
        return dict(base, status="UNKNOWN_INPUT", reason="solar palace and historical birth-hour branch are both mandatory")
    if solar_palace not in BRANCHES or birth_hour not in BRANCHES:
        return dict(base, status="INVALID_INPUT", reason="expected twelve Earth-branch palace/hour labels")
    if rule != RULE:
        return dict(base, status="UNRESOLVED_RULE_DIRECTION", reason="only the three attested birth-hour→Mao examples are encoded")
    a, h = BRANCHES.index(solar_palace), BRANCHES.index(birth_hour)
    m = (a + 3 - h) % 12
    return dict(base, status="TEXTUAL_RULE_CONDITIONAL", palace=BRANCHES[m],
                palace_index=m, reason="formula checked against three printed examples; source epoch/hour boundary not determined")

def _lookup(branch, symbol):
    if branch not in PARTIAL_TABLE:
        return None, "UNKNOWN_TABLE"
    try:
        return PARTIAL_TABLE[branch].index(tuple(symbol)) + 1, None
    except (ValueError, TypeError):
        return None, "OUT_OF_PARTIAL_ROW"

def degree_map(solar_palace, solar_lodge, solar_degree, birth_hour, mode=None):
    """No default degree model: multiple historically plausible candidates."""
    p = palace_count(solar_palace, birth_hour)
    base = {"status": "UNKNOWN", "palace": p.get("palace"),
            "palace_status": p["status"], "mode": mode,
            "degree": None, "historical_validation": "NOT_ESTABLISHED"}
    if p["status"] != "TEXTUAL_RULE_CONDITIONAL":
        return dict(base, status=p["status"], reason=p["reason"])
    if mode is None:
        return dict(base, status="MODEL_NOT_SELECTED", reason="choose explicit same_column, next_column, or red_1106_mixed_epoch; none is historically validated")
    if mode not in ("same_column", "next_column", "red_1106_mixed_epoch"):
        return dict(base, status="INVALID_MODEL", reason="unrecognized degree transform")
    if not isinstance(solar_degree, int) or isinstance(solar_degree, bool) or solar_degree < 0:
        return dict(base, status="INVALID_INPUT", reason="integer printed lodge degree required; 初度 represented as zero")
    sym = (solar_lodge, solar_degree)
    if mode == "red_1106_mixed_epoch":
        return _red1106_conditional(base, solar_palace, sym, p["palace"])
    col, error = _lookup(solar_palace, sym)
    if error:
        return dict(base, status=error, reason="only four secondary-transcribed rows exist; source lodge/degree may be outside recorded row")
    target = p["palace"]
    if target not in PARTIAL_TABLE:
        return dict(base, status="UNKNOWN_TARGET_TABLE", source_column=col,
                    reason="target palace row absent from the four-row partial transcription")
    target_col = col + (mode == "next_column")
    if not (1 <= target_col <= 30):
        return dict(base, status="OUT_OF_DOMAIN", source_column=col,
                    reason="the 31st column / next palace carry has no attested convention; no wrap")
    dst = PARTIAL_TABLE[target][target_col - 1]
    disputed = (solar_palace, col) in UNCERTAIN_CELLS or (target, target_col) in UNCERTAIN_CELLS
    return dict(base, status="CONDITIONAL_SECONDARY_TABLE", degree={"lodge": dst[0], "number": dst[1]},
                source_column=col, target_column=target_col,
                table_source=TABLE_SOURCE, glyph_uncertain=disputed,
                reason="secondary published table; not a direct 1726 scan; the chosen endpoint rule is a hypothesis")

def _red1106_conditional(base, palace, sym, target):
    # Reimplements only the narrow conditional model already frozen in P52/P53.
    # Uses 1106 red lodge widths + later approximate palace starts,
    # not one coherent attested ancient table/epoch.
    if (palace, target) != ("子", "午") or sym[0] not in ("危", "虚", "女"):
        return dict(base, status="OUT_OF_MODEL_SCOPE", reason="mixed-epoch trial only implements 子→午 and 女/虚/危 source lodges")
    lod, deg = sym
    if lod == "女": dist = D(deg) - D("2")
    elif lod == "虚": dist = D("9.25") + D(deg)
    else: dist = D("9.25") + D("9.2572") + D(deg)
    if dist < 0:
        return dict(base, status="OUT_OF_MODEL_SCOPE", reason="source degree lies before assumed 子 palace start")
    liu_remaining = D("13.75") - D("3")
    if dist < liu_remaining: lodge, exact = "柳", D("3") + dist
    elif dist < liu_remaining + D("6.75"): lodge, exact = "星", dist - liu_remaining
    else: lodge, exact = "张", dist - liu_remaining - D("6.75")
    num = int(exact.quantize(D("1"), rounding=ROUND_HALF_UP))
    return dict(base, status="CONDITIONAL_MIXED_EPOCH_MODEL",
                degree={"lodge": lodge, "number": num}, exact_old_degree=str(exact),
                rounding="ROUND_HALF_UP", reason="1106 red lodge widths + later approximate palace boundaries; not an attested single-epoch chart")

def experimental_youth_age(target_palace, symbol):
    """Separated age proxy: never identify youth periods with natal degree."""
    col, err = _lookup(target_palace, symbol)
    if err:
        return {"status": err, "age": None}
    if target_palace != "午":
        return {"status": "NOT_MODELED", "age": None}
    from math import ceil
    age = 10 + ceil((31 - col) / 3)
    return {"status": "CONDITIONAL_AGE_PROXY", "age": age, "column": col}

E3_FIELDS = (
    "independently_dated_year", "calendar_and_month_day", "unambiguous_birth_hour",
    "historical_birthplace", "time_basis", "solar_table_epoch_and_frame",
    "original_natal_lodge_degree", "identified_source_leaf",
    "independent_witness", "frozen_model_revision",
)

def e3_gate(record):
    """Completeness/preregistration gate; can never itself report E3 PASS."""
    if not isinstance(record, dict):
        return {"status": "INVALID_INPUT", "missing": list(E3_FIELDS)}
    missing = [k for k in E3_FIELDS if record.get(k) is None or
               record.get(k) == "" or record.get(k) is False]
    if missing:
        return {"status": "BLOCKED_E3", "missing": missing,
                "reason": "historical holdout input or provenance is incomplete"}
    return {"status": "READY_FOR_HOLDOUT_NOT_SCORED", "missing": [],
            "reason": "completeness only; scorer must use the frozen model and independent witness"}

class Regression(unittest.TestCase):
    def test_three_book_examples(self):
        for a, h, m in [("卯", "子", "午"), ("戌", "巳", "申"), ("子", "酉", "午")]:
            self.assertEqual(palace_count(a, h)["palace"], m)
    def test_full_ring(self):
        for a in BRANCHES:
            for h in BRANCHES:
                self.assertEqual(BRANCHES.index(palace_count(a,h)["palace"]),
                                 (BRANCHES.index(a) + 3 - BRANCHES.index(h)) % 12)
    def test_fail_closed(self):
        self.assertEqual(degree_map("子","虚",6,"酉")["status"], "MODEL_NOT_SELECTED")
        self.assertEqual(degree_map("子","虚",6,"酉",mode="unknown")["status"], "INVALID_MODEL")
        self.assertEqual(degree_map("子","虚",6,"午",mode="same_column")["status"], "UNKNOWN_TARGET_TABLE")
        self.assertEqual(palace_count("子",None)["status"], "UNKNOWN_INPUT")
    def test_p52_three_way_discriminator_not_blind(self):
        for src, same, nxt, red in [
            (("虚",6),("星",6),("星",5),("星",5)),
            (("女",3),("柳",5),("柳",4),("柳",4)),
            (("危",10),("张",13),("张",12),("张",11)),
        ]:
            def sym(result):
                x=result["degree"]
                return (x["lodge"],x["number"])
            self.assertEqual(sym(degree_map("子",src[0],src[1],"酉","same_column")),same)
            self.assertEqual(sym(degree_map("子",src[0],src[1],"酉","next_column")),nxt)
            self.assertEqual(sym(degree_map("子",src[0],src[1],"酉","red_1106_mixed_epoch")),red)
    def test_no_silent_carry(self):
        self.assertEqual(degree_map("子","女",2,"酉","next_column")["status"],"OUT_OF_DOMAIN")
        self.assertEqual(degree_map("子","女",2,"酉","same_column")["degree"],
                         {"lodge":"柳","number":4})
    def test_secondhand_glyph(self):
        self.assertTrue(degree_map("子","虚",6,"酉","same_column")["glyph_uncertain"])
        self.assertFalse(degree_map("子","虚",6,"酉","next_column")["glyph_uncertain"])
    def test_separate_age_negative(self):
        self.assertEqual(experimental_youth_age("午",("张",11))["age"],19)
        self.assertEqual(experimental_youth_age("午",("柳",3))["status"],"OUT_OF_PARTIAL_ROW")
    def test_two_ancient_circle_constants_are_not_equivalent(self):
        # P92 Zhangguo 365.25 vs P55 Sanchen Tongzai 365.2550.
        # Only compare if both denote the same old-degree unit, a hypothesis.
        a = Fraction(1461, 4)
        b = Fraction(73051, 200)
        self.assertEqual(b-a, Fraction(1, 200))
        self.assertEqual((b-a)/12, Fraction(1, 2400))
        self.assertEqual((b-a)/360, Fraction(1, 72000))
    def test_e3_gate_not_pseudoblind(self):
        block = e3_gate({"calendar_and_month_day": "ninth month day14",
                         "original_natal_lodge_degree": "胃土十五度"})
        self.assertEqual(block["status"], "BLOCKED_E3")
        self.assertIn("independently_dated_year", block["missing"])
        self.assertIn("unambiguous_birth_hour", block["missing"])
        ready = e3_gate(dict.fromkeys(E3_FIELDS, "frozen independent value"))
        self.assertEqual(ready["status"], "READY_FOR_HOLDOUT_NOT_SCORED")
    def test_no_unsupported_age_or_geometric_asc(self):
        self.assertEqual(experimental_youth_age("子",("虚",6))["status"],"NOT_MODELED")
        self.assertEqual(degree_map("子","张",11,"酉","same_column")["status"],"OUT_OF_PARTIAL_ROW")

def demo():
    for source in [("子","虚",6,"酉"),("子","女",3,"酉"),("子","危",10,"酉"),
                   ("子","女",2,"酉"),("卯","翼",10,"子")]:
        x={"input":source,"palace":palace_count(source[0],source[3]),
           "unselected":degree_map(*source),
           "candidates":{mode:degree_map(*source,mode=mode)
                         for mode in ("same_column","next_column","red_1106_mixed_epoch")}}
        print(json.dumps(x,ensure_ascii=False))

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:
        demo()
