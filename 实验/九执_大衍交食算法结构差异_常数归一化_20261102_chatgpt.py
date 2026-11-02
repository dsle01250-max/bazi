#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理46：九执圆规法 vs 大衍步交会术——常数/函数结构归一化。

本脚本只复算可直接从原典/现代论文提取的常数与单位转换；
不把OCR有误的九执24段表当作已校定数据，也不伪造完整交食预报器。
来源：
- 《开元占经》卷104《九执历》，四库本：推月间量命、推月量、推阿修量、
  推蚀经刻、推月规、推日量、推日蚀。
- 《旧唐书》卷34《大衍步交会术》；《新唐书》卷28下。
- 袁敏、曲安京：《大衍历日食原理》，清华学报37(1), 2007, pp.159-174。
"""
from fractions import Fraction as F

# Yuan Min & Qu Anjing 2007: v=13.36875 ancient degrees/day; A=3040.
V = F(10695, 800)                 # 13.36875 exactly
A = F(3040)
DAYAN_UNIT_TO_MODERN_DEG = V / A  # 0.0043976... degree per 去交定分 unit

def modern_degrees(units: int | F) -> F:
    return F(units) * DAYAN_UNIT_TO_MODERN_DEG

def dayan_seasonal_parallax(x: int | F) -> F:
    """Dàyǎn solar-eclipse touch/parallax correction p(x), modern degrees.
    x: distance from winter solstice in modern degrees, 0<=x<=180.
    p = [1275 - ((45+x)*x/90)] * v/A
    """
    x = F(x)
    if not 0 <= x <= 180:
        raise ValueError("x must be within [0, 180]")
    difference_accum = (45 + x) * x / 90
    return (F(1275) - difference_accum) * DAYAN_UNIT_TO_MODERN_DEG

# Dayan eclipse thresholds. Old Tang has a textual 2524 reading;
# New Tang and Yuan/Qu's reconstruction use 3524. Preserve both.
DAYAN_THRESHOLDS = {
    "yin_eclipse_limit_old_tang_variant": 2524,
    "yin_eclipse_limit_new_tang_and_2007_paper": 3524,
    "yin_possible_limit": 3659,
    "yang_eclipse_limit": 135,
    "yang_possible_limit": 974,
    "eclipse_difference_baseline": 1275,
    "lunar_total_threshold": 779,
    "lunar_magnitude_divisor": 183,
    "magnitude_scale": 15,
}

# Nine-Exec text: 月量 and 阿修量 are measures whose halves are used as radii
# by 月规法. The original text says:
# 月量 = 2*月域/49; 阿修量 = 5*月域/48.
JIUZHI_MOON_MEASURE_PER_DOMAIN = F(2, 49)
JIUZHI_RAHU_MEASURE_PER_DOMAIN = F(5, 48)
JIUZHI_NODE_CYCLE_DAYS = 6794
JIUZHI_JYA_RADIUS = 3438
JIUZHI_JYA_SEGMENTS = 24
JIUZHI_JYA_STEP_ARCMIN = 225  # 3°45' each; 24 steps cover 90 degrees.
JIUZHI_INTERVAL_FACTOR = 4
JIUZHI_INTERVAL_DIVISOR = 43041

# Dàyǎn formal algorithm constants from Old/New Tang histories.
DAYAN_TONGFA = 3040
DAYAN_DRACONIC_MONTH_DAYS = F(27) + F(645, 3040) + F(1322, 3040 * 10000)
DAYAN_JIAOLU = 343
DAYAN_JIAOSHU = 4369
DAYAN_QIAOJIAO_NUMERATOR = 11
DAYAN_QIAOJIAO_DENOMINATOR = 2643

# Dàyǎn 月去黄道 table (New Tang, 28下): six yao rates and their mirror.
DAYAN_YAO_RATES = (187, 171, 147, 115, 75, 27)
DAYAN_YAO_MIRROR = tuple(reversed(DAYAN_YAO_RATES))

def main():
    print("=== Dàyǎn seasonal parallax correction (modern degrees) ===")
    for x in (0, 45, 90, 135, 180):
        print(f"x={x:3d}°  p={float(dayan_seasonal_parallax(x)):.6f}°")

    print("\n=== Dàyǎn threshold conversion (modern degrees) ===")
    for key, value in DAYAN_THRESHOLDS.items():
        print(f"{key:48s} {value:4d} -> {float(modern_degrees(value)):.6f}°")

    print("\n=== Nine-Exec ratios ===")
    print("moon measure / month-domain =", JIUZHI_MOON_MEASURE_PER_DOMAIN)
    print("Rahu measure / month-domain =", JIUZHI_RAHU_MEASURE_PER_DOMAIN)
    print("moon radius / domain =", JIUZHI_MOON_MEASURE_PER_DOMAIN / 2)
    print("Rahu-shadow radius / domain =", JIUZHI_RAHU_MEASURE_PER_DOMAIN / 2)
    print("jyā table: R =", JIUZHI_JYA_RADIUS,
          "; segments =", JIUZHI_JYA_SEGMENTS,
          "; step =", JIUZHI_JYA_STEP_ARCMIN, "arcmin")
    print("interval conversion: 4 * interval_jya * month_domain / 43041")

    print("\n=== Structural comparison ===")
    print("Dàyǎn 交终月 =", float(DAYAN_DRACONIC_MONTH_DAYS), "days")
    print("Nine-Exec 阿修周期 =", JIUZHI_NODE_CYCLE_DAYS, "days (not the same parameter as Dàyǎn 交终月)")
    print("Dàyǎn交率/九执jyā radius =", float(F(DAYAN_JIAOLU, JIUZHI_JYA_RADIUS)))
    print("九执jyā radius/大衍交数 =", float(F(JIUZHI_JYA_RADIUS, DAYAN_JIAOSHU)))
    print("Dàyǎn 去交定分 conversion = 11/2643; 九执间量 uses 24-step jyā table + 4/43041 scaling")
    print("Dàyǎn 月去黄道 uses 4象×6爻 piecewise rates =", DAYAN_YAO_RATES,
          "then mirror =", DAYAN_YAO_MIRROR)
    print("Nine-Exec circle geometry: 月量/2 and 阿修量/2 as radii; 间量 as center offset.")
    print("Dàyǎn formal eclipse algorithm: node-distance limits + piecewise magnitude functions; no explicit disk radii.")

    # Regression checks for exact textual arithmetic and known converted values.
    assert DAYAN_UNIT_TO_MODERN_DEG == F(2139, 486400)
    assert round(float(modern_degrees(3524)), 3) == 15.497
    assert round(float(modern_degrees(3659)), 3) == 16.091
    assert round(float(modern_degrees(1275)), 3) == 5.607
    assert JIUZHI_JYA_SEGMENTS * JIUZHI_JYA_STEP_ARCMIN == 5400  # 90 degrees
    assert JIUZHI_MOON_MEASURE_PER_DOMAIN != JIUZHI_RAHU_MEASURE_PER_DOMAIN
    assert DAYAN_YAO_RATES == tuple(reversed(DAYAN_YAO_MIRROR))
    print("\nPASS: unit conversions and structural fingerprints are internally consistent.")
    print("NOTE: Old Tang 2524 vs New Tang/2007 reconstruction 3524 remains unresolved; no silent correction.")

if __name__ == "__main__":
    main()
