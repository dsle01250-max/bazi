#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推81L / E1: 《金史》21《大明历》与《元史》56《庚午元历》的气朔种子及派生率复算。
来源链接见同轮备忘；本脚本只验证算术约束和接口独立性，绝不鉴别原影字形。
作者：ChatGPT-Web | 2026-11-07；标准库 Fraction。
"""
from fractions import Fraction

JIN = dict(day_method=5230, year_total=1910224, synodic_total=154445,
           tong_yu=27424, tong_run=56884, seconds_base=90,
           eclipse_meridian_operator=False, epoch="上元甲子/命甲子")
YUAN = dict(day_method=5230, year_total=1910224, synodic_total=154445,
            tong_yu=27424, tong_run=56884, seconds_base=90,
            eclipse_meridian_operator=True, epoch="上元庚午/命壬戌")

# 真正独立的底层种子较少：大量表值由日法+岁实+朔实推导；
# 故不能把共享12个数宣称12项独立证据。
SHARED_PRIMARY = ("day_method","year_total","synodic_total","tong_yu","seconds_base")

def rate(total, divisor, day_method):
    unit = Fraction(total, divisor)
    days = unit // day_method
    fraction = unit - days * day_method
    return days, fraction

def sexagesimal_subseconds(fraction, sec_base=90):
    unit = fraction - (fraction // 1)
    return unit * sec_base

def assert_calculus(M):
    D, Y, S = (M[k] for k in ("day_method","year_total","synodic_total"))
    assert Y - 12*S == M["tong_run"] == 56884
    assert rate(Y, 1, D) == (365, Fraction(1274))
    assert rate(S, 1, D) == (29, Fraction(2775))
    assert rate(Y, 24, D) == (15, Fraction(3428,3))
    assert rate(S, 2, D) == (14, Fraction(8005,2))
    assert rate(S, 4, D) == (7, Fraction(8005,4))
    assert sexagesimal_subseconds(Fraction(8005,4)) == Fraction(45,2)
    assert sexagesimal_subseconds(Fraction(8005,2)) == 45
    assert sexagesimal_subseconds(Fraction(3428,3)) == 60
    assert (D - (S % D)) == 2455  # 朔虚分
    assert 60*D == 313800          # 旬周
    return True

def verify_evidence_boundary():
    # 金史各传本文字：多数通行点校的“象策余二千一”与恒等式合。
    # 个别电子文本 “二千二” 有空格缺字/OCR疑义，未能亲读原刻，不得归作古人误算。
    qpart = Fraction(JIN["synodic_total"],4) - 7*JIN["day_method"]
    assert qpart == Fraction(8005,4)  # 2001 + 1/4
    bad_ocr = Fraction(2002) + Fraction(225,900)
    assert bad_ocr != qpart
    assert Fraction(4)*(7*JIN["day_method"] + bad_ocr) - JIN["synodic_total"] == 4
    # 元历增添参考地理里差时同一核心率并未改变；
    # 时零点的实际历史位置仍需明版、铜印原字及古里数输入。
    assert JIN["epoch"] != YUAN["epoch"]
    assert JIN["eclipse_meridian_operator"] is False
    assert YUAN["eclipse_meridian_operator"] is True
    assert all(JIN[k] == YUAN[k] for k in SHARED_PRIMARY)
    return True

def main():
    assert assert_calculus(JIN) and assert_calculus(YUAN)
    assert verify_evidence_boundary()
    print("PASS | 5230日法、1910224岁实、154445朔实：金元同种子。")
    print("PASS | 通闰56884、朔虚2455、岁朔气望象策可由核心率复得。")
    print("PASS | 象策=7日余2001分22.5秒(秒母90)，2千2电子文字不合原率。")
    print("PASS | 电子字差不能直接判早刻误写；印本原叶仍需核字。")
    print("PASS | 金元不同历元、元附里差；相同基础气朔核≠相同地理时间基点。")
    print("OPEN | 阮元《畴人传》卷24纸本论曰原叶；《新元史》一行说法所据唐原算子；")
    print("       京都明刻《元史》卷56双叶；1726铜印《图书集成》卷39双叶。")

if __name__ == "__main__":
    main()
