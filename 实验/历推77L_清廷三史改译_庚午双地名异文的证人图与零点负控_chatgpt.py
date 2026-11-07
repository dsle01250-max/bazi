#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推77L: 清廷三史改译的异名分流与庚午零点辨别器（只做证人/数值约束）。
作者：ChatGPT-Web，2026-11-07
注意：文本记录来自公开原典转录/前轮已目读原图；程序不自动认证印本字形或判决城市。
"""
from fractions import Fraction

DAY_PARTS = Fraction(5230)
K = Fraction(4359, 100000)

# https://zh.wikisource.org/wiki/欽定遼金元三史國語解_(四庫全書本)/元史語解卷04
# https://zh.wikisource.org/wiki/欽定遼金元三史國語解_(四庫全書本)/遼史語解卷04
# status=transcript; 此表既不包含元56直接改字记录，亦不等于1220年地理知识。
QING_OFFICIAL_SUBSTITUTIONS = (
    ("元史", 1, "尋思干", "塔石干"),
    ("元史", 149, "撏思干", "塔石干"),
    ("元史", 1, "薛迷思干", "賽瑪爾堪"),
    ("元史", 63, "撒麻耳干", "賽瑪爾堪"),
    ("遼史", 30, "尋思干", "塔什干"),
)

EVIDENCE_MATRIX = {
    "qing_wyg_yuan56_solar": dict(label="塔什干", type="original_leaf_read", page="WYG0293-0137c"),
    "qing_wyg_yuan56_lunar": dict(label="塔實罕", type="original_leaf_read", page="WYG0293-0146c"),
    "gujin_tushu_39_solar": dict(label="尋斯干", type="transcript_not_original_leaf", page="卷39"),
    "gujin_tushu_39_lunar": dict(label="尋斯干", type="transcript_not_original_leaf", page="卷39"),
    "ming_revised_edition_shidian_lunar": dict(label="尋斯干", type="ocr_transcript_not_glyph", page="元史56"),
    "shunzhi_ershiyi_shi_lunar": dict(label="尋斯千", type="noisy_ocr_not_glyph", page="元史56"),
    "kyoto_rb00031730_yuan56_solar": dict(label=None, type="original_leaf_not_acquired", page="vol11"),
    "kyoto_rb00031730_yuan56_lunar": dict(label=None, type="original_leaf_not_acquired", page="vol11"),
}

def canonicalize_observed_forms():
    # 禁止把「尋斯干」和「尋思干」自动视为同一历史地名；仅对字形完整一致建立替换。
    paths = {}
    for work, vol, source, target in QING_OFFICIAL_SUBSTITUTIONS:
        paths.setdefault((work, source), set()).add(target)
    return paths

def temporal_part(li):
    return K * Fraction(li)

def convert_minutes(part):
    return part * 1440 / DAY_PARTS

def old_clock(time0_a, x, a):
    return Fraction(time0_a) + temporal_part(Fraction(x) - Fraction(a))

def rebased_clock(time0_a, x, a, b):
    time0_b = Fraction(time0_a) + temporal_part(Fraction(b) - Fraction(a))
    return old_clock(time0_b, x, b)

def assert_rebase_tests():
    for diff in (-20000, -700, 0, 700, 20000):
        for x in (-25000, 0, 9500):
            a, b, time0 = Fraction(0), Fraction(diff), Fraction(4382, 3)
            assert old_clock(time0, x, a) == rebased_clock(time0, x, a, b)
            bad = old_clock(time0, x, b)
            assert bad - old_clock(time0, x, a) == -temporal_part(diff)

def assert_witness_tests():
    paths = canonicalize_observed_forms()
    assert paths[("元史", "尋思干")] == {"塔石干"}
    assert paths[("遼史", "尋思干")] == {"塔什干"}
    assert paths[("元史", "薛迷思干")] == {"賽瑪爾堪"}
    assert paths[("元史", "撒麻耳干")] == {"賽瑪爾堪"}
    # 这里没有《元史》卷56「尋斯干」直接对应「塔實罕」的官方改字条目。
    assert not any(work == "元史" and v == 56 for work, v, _, _ in QING_OFFICIAL_SUBSTITUTIONS)
    assert all(EVIDENCE_MATRIX[k]["label"] is None for k in
               ("kyoto_rb00031730_yuan56_solar","kyoto_rb00031730_yuan56_lunar"))
    assert EVIDENCE_MATRIX["shunzhi_ershiyi_shi_lunar"]["type"] == "noisy_ocr_not_glyph"

def main():
    assert_rebase_tests()
    assert_witness_tests()
    shift = temporal_part(700)
    assert shift == Fraction(30513, 1000)
    assert 8 < convert_minutes(shift) < 9
    assert Fraction(1, 4) < convert_minutes(shift / 18) < Fraction(1, 2)
    print("PASS: 5 Qing official substitution records, including split city-name destinations.")
    print("PASS: same-event clock invariance requires paired time-zero adjustment.")
    print("PASS: 700 hypothetical historical li ->", float(convert_minutes(shift)), "minutes.")
    print("PASS: Yuan 56 exact official substitution line remains UNKNOWN; Ming leaf both UNKNOWN.")
    print("NEGATIVE CONTROL: same sounds / editor-replaced city labels do NOT prove historic observatory relocation.")

if __name__ == "__main__":
    main()
