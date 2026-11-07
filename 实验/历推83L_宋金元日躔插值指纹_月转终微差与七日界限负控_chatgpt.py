#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推83L：三代非均匀太阳盈缩与月转终分的“同型 / 重新量化 / 局部修订”反证。
数据来自《宋史》79、《金史》21/22、《元史》56的公开电子录文。
作者: ChatGPT-Web, 2026-11-07
运行: python3 本文件.py
只用标准库 Fraction；不依赖网络。未取古书目标页原刻图，不宣称古代操作习惯已获证明。
"""
from fractions import Fraction as F

D_SONG, D_JIN, D_YUAN = 7290, 5230, 5230
RATIO = F(D_JIN, D_SONG)
# 三套历法的均值朔望月共享情况在82L已记录
M_SONG, M_JIN, M_YUAN = 215278, 154445, 154445

# 唐宋太阳盈缩分段表类型；前六节气数值为冬至后数组。
# 宋卷79「盈縮分」; 金卷21、元卷56「損益率」。
# 相似的运算作用域使列间比较有意义，但其他表项不可以直接互换量纲。
SOLAR_TERMS = ("冬至", "小寒", "大寒", "立春", "雨水", "驚蟄")
SONG_SOLAR = (7060, 5920, 4717, 3451, 2122, 730)
JIN_SOLAR = (7059, 5920, 4718, 3453, 2126, 739)
YUAN_SOLAR = (7059, 5920, 4718, 3453, 2126, 739)

# 宋的每日插值乘法/除法 119/1811；金元以六因如象限而一。
# 周天度和象限使用百进制“分/秒”：象限91.3109古度。
SONG_INTERPOLATOR = F(119, 1811)
JY_QUADRANT_DEGREES = F(913109, 10000)
JIN_YUAN_INTERPOLATOR = F(6) / JY_QUADRANT_DEGREES

# 月亮“转周/转终”：宋秒母1万，金秒母1万，元秒母1万、微母100。
SONG_TURN = F(200873) + F(990, 10000)
JIN_TURN = F(144110) + F(6066, 10000)
YUAN_TURN = F(144110) + F(6020, 10000) + F(60, 10000 * 100)

# 同为“四分转周初末限”的四段数；不是四项独立任意性基因，
# 可能由同一月转终和分段限值导出。不得计作4次独立传承证据。
BOUNDARY_DAYS = (7, 14, 21, 28)
SONG_INITIALS = (6478, 5666, 4854, 4043)
JIN_INITIALS = (4648, 4065, 3483, 2901)
YUAN_INITIALS = (4648, 4065, 3483, 2901)

def ceil_frac(x: F) -> int:
    return -(-x.numerator // x.denominator)

def round_half_up(x: F) -> int:
    y = x + F(1,2)
    return y.numerator // y.denominator

def real_seconds(diff_days: F) -> F:
    return diff_days * 86400

def verify():
    assert RATIO == F(523, 729)
    assert SONG_INTERPOLATOR != JIN_YUAN_INTERPOLATOR
    assert abs(SONG_INTERPOLATOR / JIN_YUAN_INTERPOLATOR - 1) < F(3,10000000)
    # 从宋119/1811反演象限，按四位百进制小数读正好91.3109。
    inverse_quadrant = F(6) / SONG_INTERPOLATOR
    assert round_half_up(inverse_quadrant * 10000) == 913109
    assert JIN_SOLAR == YUAN_SOLAR
    differences = tuple(j-s for s,j in zip(SONG_SOLAR,JIN_SOLAR))
    assert differences == (-1,0,1,2,4,9)
    # 太阳表量纲不是日法古分，不应强套82L岁实/朔实的523/729缩放法。
    assert F(SONG_SOLAR[0]) * RATIO != JIN_SOLAR[0]

    s, j, y = SONG_TURN / D_SONG, JIN_TURN / D_JIN, YUAN_TURN / D_YUAN
    assert j != y and s != j and s != y
    assert JIN_TURN - YUAN_TURN == F(227, 50000)   # 0.00454金元古分
    assert abs(float(real_seconds(j-y))-0.07500114722753345) < 1e-12
    assert abs(float(real_seconds(s-j))+0.032505346646838046) < 1e-12
    assert abs(float(real_seconds(s-y))-0.042495800580695416) < 1e-12
    scaled_song = SONG_TURN*RATIO
    assert round_half_up(scaled_song*10000) != JIN_TURN*10000
    assert round_half_up(scaled_song*10000) == 1441106046
    assert scaled_song != JIN_TURN and scaled_song != YUAN_TURN

    assert JIN_INITIALS == YUAN_INITIALS
    ceilings = tuple(ceil_frac(F(x)*RATIO) for x in SONG_INITIALS)
    assert ceilings == JIN_INITIALS
    nearest = tuple(round_half_up(F(x)*RATIO) for x in SONG_INITIALS)
    assert nearest != JIN_INITIALS
    assert nearest == (4647,4065,3482,2901)
    return s,j,y,inverse_quadrant,scaled_song

def main():
    s,j,y,q,scaled=verify()
    print("E1 PASS: interpolation Song 119/1811 =",float(SONG_INTERPOLATOR))
    print("E1 PASS: Jin/Yuan 6/(91.3109) =",float(JIN_YUAN_INTERPOLATOR))
    print("E1 PASS: implied quadrant 6*1811/119 =",float(q),"rounds to 91.3109")
    for term,x,jj in zip(SOLAR_TERMS,SONG_SOLAR,JIN_SOLAR):
        print(f"E2+E1 solar {term}: Song={x}, Jin=Yuan={jj}, delta={jj-x:+d}")
    print("E1 PASS: Song/Jin/Yuan moon turn days =", float(s),float(j),float(y))
    print("E1 PASS: Song-Jin turn difference sec =",float(real_seconds(s-j)))
    print("E1 PASS: Jin-Yuan turn difference sec =",float(real_seconds(j-y)))
    print("E1 PASS: Song->Jin units moon turn =",float(scaled))
    print("E1 PASS: Jin/Yuan boundary 7,14,21,28; Song scaled and CEIL matches all 4.")
    print("CAUTION: those 4 boundaries may derive from 1 turn/remainder rule; not independent 4 clues.")
    print("CAUTION: Jin lunar daily-turn table is omitted in accessible text; not 28/28 checked.")
    print("OPEN: Independent historic recalibration procedure; early print original glyphs; 1297 fixed-case E3.")

if __name__ == "__main__":
    main()
