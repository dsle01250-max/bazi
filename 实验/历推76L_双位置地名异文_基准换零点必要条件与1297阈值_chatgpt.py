#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推76L | 双位置地名异文与单一里差零点变换
作者: ChatGPT-Web, 2026-11-07
纯E1条件敏感性。史料文字录入作为版本状态，非OCR验证或史学自动裁决。
"""
from fractions import Fraction

DAY_PARTS = Fraction(5230)
K = Fraction(4359, 100000)  # 原《元史》卷56：每里产生古分
MODEL_1297_FRACTIONS = [
    Fraction("0.219593924964"),
    Fraction("0.493832100237"),
    Fraction("0.286340059761"),
    Fraction("0.920229288066"),
    Fraction("0.846857084380"),
]

WITNESSES = {
    "Qing_WYG_0137c_0146c_image": {
        "solar_city": "塔什干",
        "lunar_city": "塔實罕",
        "evidence": "E2_original_page_visual_read",
    },
    "Gujin_tushu_jicheng_39_transcript": {
        "solar_city": "尋斯干",
        "lunar_city": "尋斯干",
        "evidence": "E2_transcript_not_first_print_page",
    },
}


def ancient_parts_for_li(li):
    return Fraction(li) * K


def modern_minutes_for_ancient_parts(parts):
    return Fraction(parts) * 1440 / DAY_PARTS


def ancient_parts_for_minutes(minutes):
    return Fraction(minutes) * DAY_PARTS / 1440


def clock(reference_time, city_x, anchor_x):
    """同一套东西里数轴上的假设钟，向东正。"""
    return Fraction(reference_time) + K * (Fraction(city_x) - Fraction(anchor_x))


def test_rebase_invariance():
    """若参考城市由A换B，基准时必须随之变；否则只是改字，实际历算发生错位。"""
    base_time = Fraction(3700, 100)
    a, b = Fraction(0), Fraction(700)
    shift = ancient_parts_for_li(b-a)
    for where in (Fraction(-700), Fraction(0), Fraction(1500), Fraction(20000)):
        old = clock(base_time, where, a)
        new_consistent = clock(base_time + shift, where, b)
        bad_label_only = clock(base_time, where, b)
        assert old == new_consistent
        assert bad_label_only - old == -shift


def test_phases_only_as_frozen_model():
    shift_fraction = ancient_parts_for_li(700) / DAY_PARTS
    # 700里：以前模型的5个条件相位均不越午夜，也不越0.75
    for x in MODEL_1297_FRACTIONS:
        assert 0 <= x-shift_fraction < 1 and 0 <= x+shift_fraction < 1
        assert (x > Fraction(3,4)) == (x+shift_fraction > Fraction(3,4))
        assert (x > Fraction(3,4)) == (x-shift_fraction > Fraction(3,4))
    # 上弦离模型正午0.5很近，0.5只作为数值阈值，不是古官方换日判据
    q1 = MODEL_1297_FRACTIONS[1]
    noon_li = (Fraction(1,2)-q1) * DAY_PARTS / K
    assert q1 + shift_fraction < Fraction(1,2)
    modern_longitude_equivalent_li = ancient_parts_for_minutes(Fraction(2291,250)) / K
    assert q1 + ancient_parts_for_li(modern_longitude_equivalent_li)/DAY_PARTS > Fraction(1,2)
    return noon_li, modern_longitude_equivalent_li


def main():
    test_rebase_invariance()
    noon_li, modern_li = test_phases_only_as_frozen_model()
    shift = ancient_parts_for_li(700)
    assert shift == Fraction(30513, 1000)
    assert abs(float(modern_minutes_for_ancient_parts(shift)) - 8.401284894837476) < 1e-12
    assert abs(float(modern_minutes_for_ancient_parts(shift / 18)*60) - 28.00428298279) < 1e-9
    assert abs(float(noon_li)-740.0347731243404) < 1e-8
    assert abs(float(modern_li)-763.549871275267) < 1e-9
    print("E1 PASS | 700里古分:", shift)
    print("E1 PASS | 700里全里差分钟:", float(modern_minutes_for_ancient_parts(shift)))
    print("E1 PASS | 同假设里差/18入交相位等效秒:", float(modern_minutes_for_ancient_parts(shift/18)*60))
    print("E1 PASS | 模型上弦越0.5的条件里程阈值:", float(noon_li))
    print("E1 PASS | 从今两城2.291度反推的拟合里数（不可当历史实测）:", float(modern_li))
    print("E2 witness state |", WITNESSES)
    print("UNKNOWN | 明刻卷56两处字形与版心；清四库24b秋分降率高清第二校")


if __name__ == "__main__":
    main()
