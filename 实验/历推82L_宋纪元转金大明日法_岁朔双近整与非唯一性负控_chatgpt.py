#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推82L: 宋纪元历→金大明历→庚午历的日法换算/近整/程序接口检验。

E1: 原始古率全文来自《宋史》79,《金史》21,《元史》56的现代原文电子录文。
有理数精确运算，严格区分:
  (1) 宋期实/朔实→金5230日法时，最近整数恰好重建金原率;
  (2) 这不是唯一可能的分母变换，更不等于古历官明确采用了此法;
  (3) 金与元气朔内核种子完全相同，但历元/干支起算与元里差不同。
作者: ChatGPT-Web, 2026-11-07。标准库；无网络依赖。
"""
from dataclasses import dataclass
from fractions import Fraction as F

@dataclass(frozen=True)
class Core:
    name: str
    day: int
    year: int
    month: int
    reference: str
    local_time_offset: bool
    source: str

SONG = Core("宋崇宁纪元",7290,2662626,215278,"上元上章执徐；命己卯算外",False,
            "https://zh.wikisource.org/wiki/宋史/卷079")
JIN = Core("金大明",5230,1910224,154445,"上元甲子；命甲子算外",False,
           "https://zh.wikisource.org/wiki/金史/卷21")
YUAN = Core("元庚午",5230,1910224,154445,"上元庚午；命壬戌算外",True,
            "https://zh.wikisource.org/wiki/元史/卷056")

def round_half_up(f: F) -> int:
    n = f + F(1, 2)
    return n.numerator // n.denominator

def scale_to(source: Core, target_d: int, key: str) -> F:
    return F(getattr(source, key) * target_d, source.day)

def derivations(v: Core):
    return {
        "通余_由岁实减360日导出": v.year - 360*v.day,
        "岁周余分": v.year - 365*v.day,
        "朔策余分": v.month - 29*v.day,
        "通闰_由岁实减12朔实导出": v.year - 12*v.month,
        "旬周": 60*v.day,
        "望策": F(v.month, 2),
        "象策": F(v.month, 4),
        "气策": F(v.year, 24)
    }

def phase_base(n: int, v: Core):
    """仅比较相对同一历元经过n年时的归一化相位，不模拟干支基准或地理里差。"""
    total = n*v.year
    period = 60*v.day
    winter = total % period
    new_moon = (total - (total % v.month)) % period
    return F(winter,v.day), F(new_moon,v.day)

def main():
    assert derivations(SONG)["岁周余分"] == 1776
    assert derivations(SONG)["朔策余分"] == 3868
    assert derivations(SONG)["旬周"] == 437400
    assert derivations(JIN)["通余_由岁实减360日导出"] == 27424
    assert derivations(JIN)["通闰_由岁实减12朔实导出"] == 56884
    assert derivations(JIN)["旬周"] == 313800
    assert derivations(JIN) == derivations(YUAN)

    ratio = F(JIN.day, SONG.day)
    assert ratio == F(523, 729)
    sy = scale_to(SONG, JIN.day, "year")
    sm = scale_to(SONG, JIN.day, "month")
    assert sy == F(464184466,243)  # =1910224+34/243
    assert sm == F(112590394,729) # =154445-11/729
    assert round_half_up(sy) == JIN.year
    assert round_half_up(sm) == JIN.month
    assert JIN.year - sy == -F(34,243)
    assert JIN.month - sm == F(11,729)
    assert round_half_up(F(SONG.year - 360*SONG.day)*ratio) == 27424
    assert round_half_up(F(SONG.year - 12*SONG.month)*ratio) == 56884
    assert (SONG.year*JIN.day - JIN.year*SONG.day) == 1020
    assert (SONG.month*JIN.day - JIN.month*SONG.day) == -110

    # 对单一旧历日法和两个旧整数也可用 D'=3645 完全同时等比例缩小。
    # 因而“给定历史D'=5230的匹配”不是从两个宋率中唯一求出的变分母。
    alt = SONG.day // 2
    assert alt == 3645
    assert scale_to(SONG, alt, "year") == F(SONG.year,2)
    assert scale_to(SONG, alt, "month") == F(SONG.month,2)
    assert scale_to(SONG, alt, "year").denominator == 1
    assert scale_to(SONG, alt, "month").denominator == 1

    dy = (F(SONG.year,SONG.day)-F(JIN.year,JIN.day))*86400
    dm = (F(SONG.month,SONG.day)-F(JIN.month,JIN.day))*86400
    assert dy == F(17,635445)*86400
    assert dm == -F(11,3812670)*86400
    assert 2.3 < float(dy) < 2.4 and -.26 < float(dm) < -.24
    # 核心同构并不推翻金/元历元和地理时间参数差别。
    assert SONG.reference != JIN.reference != YUAN.reference
    assert JIN.reference != YUAN.reference
    assert not SONG.local_time_offset and not JIN.local_time_offset
    assert YUAN.local_time_offset

    print("PASS | Song D/Y/S =", SONG.day, SONG.year, SONG.month)
    print("PASS | Jin/Yuan D/Y/S =", JIN.day, JIN.year, JIN.month)
    print("PASS | D_Jin / D_Song =", ratio, "=", float(ratio))
    print("PASS | Song year scaled =", sy, "=", float(sy), "nearest =>", JIN.year)
    print("PASS | Song month scaled =", sm, "=", float(sm), "nearest =>", JIN.month)
    print("PASS | Song-Jin year seconds =", float(dy))
    print("PASS | Song-Jin synodic month seconds =", float(dm))
    print("PASS | independent-base-only negative control D=3645 is exact => rescaling nonunique")
    print("NOT PROVED | Jin editors historically rounded Song constants; epoch match; other celestial tables.")
    print("OPEN | original early print leaves and independent eclipse/date blind test.")

if __name__ == "__main__":
    main()
