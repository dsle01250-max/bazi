#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理45：大衍—九执交点周期来源负控与坐标尺度对照。

目的：检验“Dàyǎn 的交点周期接近九执历 6794 日”能否证明借用。
结论：不能。大衍的交终月与718年前未施行的《皇极历》交点月仅差0.645秒，
而《大衍历》月离术明言部分算法本出《皇极历》。这构成强中国本土前史负控。

所有时间周期换算使用 Fraction；现代值仅为数量级参照。
"""
from fractions import Fraction as F

# 《旧唐书》卷34 / 《新唐书》历志：大衍历参数
DAYAN_TROPICAL_YEAR = F(1110343, 3040)  # 策实 / 大衍通法
DAYAN_SYNODIC_MONTH = F(29) + F(1613, 3040)  # 四象之策
DAYAN_DRACONIC_MONTH = (
    F(27) + F(645, 3040) + F(1322, 3040 * 10000)
)  # 交终日：27日、余645、秒1322

# 《隋书》卷18《皇极历》参数；数值由国立天文台暦Wiki按原历常数归算
HUANGJI_TROPICAL_YEAR = F("365.244544")
HUANGJI_SYNODIC_MONTH = F("29.530596")
HUANGJI_DRACONIC_MONTH = F("27.212222")

# 《开元占经》卷104《九执历》：阿修/罗睺逆行一周 6794 日
JIUZHI_NODE_CYCLE = F(6794)

# 国立天文台月球周期公式 T≈0 的现代均值，作参照而非历史输入
MODERN_TROPICAL_YEAR = F("365.24219")
MODERN_SYNODIC_MONTH = F("29.53058886")
MODERN_DRACONIC_MONTH = F("27.21222082")

def node_cycle(tropical_year, synodic_month, draconic_month):
    """N = 1 / (1/D - 1/M - 1/Y), from relative angular frequencies."""
    inv_n = 1 / draconic_month - 1 / synodic_month - 1 / tropical_year
    assert inv_n > 0
    return 1 / inv_n

def draconic_from_node(tropical_year, synodic_month, node_days):
    """D = 1 / (1/M + 1/Y + 1/N)."""
    return 1 / (1 / synodic_month + 1 / tropical_year + 1 / node_days)

def main():
    dayan_node = node_cycle(
        DAYAN_TROPICAL_YEAR, DAYAN_SYNODIC_MONTH, DAYAN_DRACONIC_MONTH
    )
    huangji_node = node_cycle(
        HUANGJI_TROPICAL_YEAR, HUANGJI_SYNODIC_MONTH, HUANGJI_DRACONIC_MONTH
    )
    modern_node = node_cycle(
        MODERN_TROPICAL_YEAR, MODERN_SYNODIC_MONTH, MODERN_DRACONIC_MONTH
    )
    jiuzhi_implied_draconic = draconic_from_node(
        DAYAN_TROPICAL_YEAR, DAYAN_SYNODIC_MONTH, JIUZHI_NODE_CYCLE
    )

    # 核心负控：大衍交终月与前718年皇极历交点月相差不足1秒。
    d_diff_seconds = abs(
        DAYAN_DRACONIC_MONTH - HUANGJI_DRACONIC_MONTH
    ) * 86400
    assert d_diff_seconds < 1

    # 大衍由自身Y/M/D推得的节点周期，更接近皇极历而非九执6794日。
    assert abs(dayan_node - huangji_node) < F("0.22")
    assert abs(dayan_node - JIUZHI_NODE_CYCLE) > 3
    assert abs(dayan_node - huangji_node) < abs(dayan_node - JIUZHI_NODE_CYCLE)

    # 若把九执6794日与大衍Y/M配合，反推D与大衍D相差约4.23秒；
    # 说明两者都近似同一天文现象，不足以辨别传播方向。
    implied_diff_seconds = abs(
        DAYAN_DRACONIC_MONTH - jiuzhi_implied_draconic
    ) * 86400
    assert F("4.0") < implied_diff_seconds < F("4.5")

    # 360° vs 中国周天度：仅比较全局坐标单位，不把局部爻/象分段等同全周。
    JIUZHI_GLOBAL_CIRCLE = F(360)
    DAYAN_GLOBAL_CIRCLE = F(365) + F(1559, 6080)  # 365 + 779.5/3040; 太=半
    assert DAYAN_GLOBAL_CIRCLE == F(365) + F(1559, 6080)
    assert DAYAN_GLOBAL_CIRCLE > JIUZHI_GLOBAL_CIRCLE

    print("DAYAN tropical year =", float(DAYAN_TROPICAL_YEAR))
    print("DAYAN synodic month =", float(DAYAN_SYNODIC_MONTH))
    print("DAYAN draconic month =", float(DAYAN_DRACONIC_MONTH))
    print("DAYAN implied node cycle =", float(dayan_node), "days")
    print("HUANGJI draconic month =", float(HUANGJI_DRACONIC_MONTH))
    print("HUANGJI implied node cycle =", float(huangji_node), "days")
    print("DAYAN vs HUANGJI draconic month =", float(d_diff_seconds), "seconds")
    print("JIUZHI node cycle =", int(JIUZHI_NODE_CYCLE), "days")
    print("DAYAN node cycle minus JIUZHI =", float(dayan_node-JIUZHI_NODE_CYCLE), "days")
    print("JIUZHI 6794d + DAYAN Y/M implied draconic month =",
          float(jiuzhi_implied_draconic))
    print("implied D difference =", float(implied_diff_seconds), "seconds")
    print("MODERN node cycle reference =", float(modern_node), "days")
    print("global circle: JIUZHI =", float(JIUZHI_GLOBAL_CIRCLE),
          "DAYAN =", float(DAYAN_GLOBAL_CIRCLE))
    print("PASS: nodal-period similarity is not evidence of direct borrowing; pre-718 Huangji is a control.")

if __name__ == "__main__":
    main()
