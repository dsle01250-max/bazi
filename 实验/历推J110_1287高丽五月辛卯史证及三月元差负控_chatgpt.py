#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J110: Yuan 1287 May-first discriminator, positive/negative historical controls.
Requires the committed J109 sibling script. Uses only Python standard library.
E1 arithmetic/ E2 documentary transcriptions, NOT 1287 autograph E3 proof.
"""
from pathlib import Path
import importlib.util
import json

PARENT = Path(__file__).resolve().parent
J109 = PARENT / "历推J109_元历经通轨双三应1287五月跨日判别_chatgpt.py"
spec = importlib.util.spec_from_file_location("j109_shoushi", str(J109))
j = importlib.util.module_from_spec(spec)
spec.loader.exec_module(j)

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]
def gz(jdn):
    # 1287 Julian Jan 15 was 壬戌; astronomically anchor from J105.
    base = j.julian_jdn(1287, 1, 15)
    return CYCLE[(58 + jdn - base) % 60]
def indexed_gz(date_index):
    origin = j.julian_jdn(1287,1,15) - 2278
    return gz(origin + date_index)
def date_of(index):
    origin = j.julian_jdn(1287,1,15) - 2278
    return j.jdn_julian(origin + index)

def main():
    assert indexed_gz(2278) == "壬戌"
    outputs = {}
    for method in ("table", "limit_step"):
        old = j.compute(6, 7, j.ORIGINAL, method=method)
        revised = j.compute(6, 7, j.REVISED, method=method)
        assert old["civil_index"] == 2427
        assert revised["civil_index"] == 2426
        assert date_of(2427) == (1287,6,13)
        assert date_of(2426) == (1287,6,12)
        assert indexed_gz(2427) == "辛卯"
        assert indexed_gz(2426) == "庚寅"
        outputs[method] = {"lijing": old, "revised": revised}
    # Positive historical witness: Goryeosa 30, Chungnyeol 13,
    # "五月辛卯朔，雩，大雨". Goryeosa 54 repeats same compilation.
    assert indexed_gz(2427) == "辛卯"
    # A crucial negative control: Goryeosa 30 "三月壬辰朔" vs
    # BOTH Yuan frozen variants on Julian Apr 14 "辛卯朔".
    for params in (j.ORIGINAL,j.REVISED):
        yuan_march = j.compute(6, 5, params, method="limit_step")
        assert yuan_march["civil_index"] == 2367
        assert date_of(yuan_march["civil_index"]) == (1287,4,14)
        assert indexed_gz(yuan_march["civil_index"]) == "辛卯"
    assert gz(j.julian_jdn(1287,4,15)) == "壬辰"
    # Yuan Shi 14, 1287 May 己亥; June 庚申朔: BOTH models fit.
    june_old = j.compute(6,8,j.ORIGINAL,method="limit_step")
    june_revised = j.compute(6,8,j.REVISED,method="limit_step")
    assert june_old["civil_index"] == june_revised["civil_index"]
    assert date_of(june_old["civil_index"]) == (1287,7,12)
    assert indexed_gz(june_old["civil_index"]) == "庚申"
    # Yuan May first is either 辛卯 or 庚寅; 己亥 occurs on day9/day10.
    assert (CYCLE.index("己亥")-CYCLE.index("辛卯"))%60 +1 ==9
    assert (CYCLE.index("己亥")-CYCLE.index("庚寅"))%60 +1 ==10
    assert june_old["civil_index"]-2427 ==29
    assert june_revised["civil_index"]-2426 ==30
    print(json.dumps({
        "result":"J110_E1_TEXTUAL_CROSSCHECK_PASS",
        "historical_positive":"Goryeosa 30 1287 fifth month 辛卯朔",
        "historical_negative":"Goryeosa 30 third month 壬辰朔 vs both Yuan variants 辛卯朔",
        "yuan_text_indeterminate":"Yuan Shi 14 fifth month 己亥 and sixth month 庚申朔 fit both by a 29/30-day fifth month",
        "modern_reconstruction_not_independent":"Y.T.Liu and CText Gregorian/Julian conversion are not extra original chronicles",
        "rounding_original_witness":"E3 NOT CHECKED",
        "astronomical_optional":"Swiss Ephemeris Moshier 2.10.03 used for exploratory local conjunction estimate; not integrated into pass/fail",
        "remote_CI":"NOT_RUN",
        "methods":outputs
    },ensure_ascii=False,indent=2))
if __name__ == "__main__":
    main()
