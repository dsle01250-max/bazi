#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理47：九执 jyā 表与大衍四象六爻月去黄道函数比较。

本脚本刻意分开两种比较：
A. 仅在各自“表内角坐标”上比较归一化曲线形状；
B. 单独记录原典的输入/输出接口，避免把两个表误当成同一输入输出函数。

来源：
- 《开元占经》卷104《推月间量命段法》《推月间量法》《推月域章》，四库本。
- 《新唐书》卷28下《步交会术·阴阳历》。
- 《旧唐书》卷34《大衍步交会术》第六，四库本。
- 《高丽史》卷50《步交会术第六》：后世改写本，原文明言“自大衍历，有此度差”，不作为大衍原表的独立同源见证。
"""

from fractions import Fraction as F
from math import sin, radians, sqrt

# ---------------------------------------------------------------------------
# A. 九执 jyā 24 段表：保留四库本网页文本层与校正值
# ---------------------------------------------------------------------------
JYA_RAW_DELTAS = (
    225, 224, 222, 119, 215, 310, 205, 199,
    191, 183, 174, 164, 154, 143, 131, 119,
    106, 93, 79, 65, 51, 37, 22, 7,
)
# 四库本文本层侧注的累计值；异常值不直接用作函数输入。
JYA_RAW_CUMULATIVE = (
    225, 449, 671, 890, 1105, 1315, 1520, 1719,
    1901, 2093, 2267, 2431, 2585, 2728, 2859, 2978,
    3804, 3177, 3256, 3321, 3572, 3409, 3421, 3438,
)
# 第4段：原表转录119，但同页术文举例明言“第四段二百一十九”；
# 且累计锚 890-671=219。第6段：累计锚1315-1105=210，
# 与标准 Aryabhata jyā 差表一致；仍标“算术校正”，未声称影印字形已核。
JYA_DELTAS = (
    225, 224, 222, 219, 215, 210, 205, 199,
    191, 183, 174, 164, 154, 143, 131, 119,
    106, 93, 79, 65, 51, 37, 22, 7,
)
JYA_CUMULATIVE = [0]
for delta in JYA_DELTAS:
    JYA_CUMULATIVE.append(JYA_CUMULATIVE[-1] + delta)

JYA_RADIUS = 3438
JYA_SEGMENT_ARCMIN = 225
JYA_SEGMENT_DEGREES = 3.75
JYA_15_DEGREE_ANCHORS = tuple(JYA_CUMULATIVE[::4])
JYA_RAW_CUMULATIVE_ANOMALIES = {
    9: (1901, 1910),
    17: (3804, 3084),
    21: (3572, 3372),
    23: (3421, 3431),
}

def jy_curve(theta_degrees: float) -> float:
    """《推月间量命段法》：按225分一段，段内线性内插jyā。"""
    if not 0.0 <= theta_degrees <= 90.0:
        raise ValueError("theta must be in [0, 90]")
    idx = min(int(theta_degrees / JYA_SEGMENT_DEGREES), 23)
    local = theta_degrees - idx * JYA_SEGMENT_DEGREES
    return JYA_CUMULATIVE[idx] + JYA_DELTAS[idx] * (
        local / JYA_SEGMENT_DEGREES
    )

# 九执后续接口，不把 jyā 值直接当成月黄纬：
# 月间量位 = 4 * jyā(间量府) * 月域 / 43041。
# 月域由今日定月 - 昨日定月求得；原文注称其中兼有日行分合。
JYA_TO_MONTH_GAP_NUMERATOR = 4
JYA_TO_MONTH_GAP_DENOMINATOR = 43041

# ---------------------------------------------------------------------------
# B. 大衍：以《新唐书》卷28下表为可复算基线
# ---------------------------------------------------------------------------
DAYAN_RATES = (187, 171, 147, 115, 75, 27)
DAYAN_PRINTED_CUMULATIVE = (0, 187, 358, 505, 620, 695, 722)
DAYAN_PRINTED_LATITUDE_120THS = (
    F(0), F(187), F(358), F(505), F(620), F(695), F(722)
)
DAYAN_UNITS_PER_DEGREE = 120
DAYAN_YAO_WIDTH_DEGREES = 15
# 第六爻的“次后爻”跨到老象初爻，故取 -27 作为第七个差分节点。
DAYAN_RATE_SEQUENCE_WITH_NEXT = tuple(F(x) for x in DAYAN_RATES + (-27,))

# 原典另有输入坐标转换：
# “先以三十乘阴阳度分，十九而一，为度分” => 30/19；
# 少象还涉及差度“一度、分百六、大分十三、小分十四”。
# 本脚本不擅自把这一步解释成与九执间量府同一角度，只比较转换后的表内坐标。
DAYAN_INPUT_SCALE = F(30, 19)
DAYAN_SMALL_IMAGE_CORRECTION_TEXT = "一度、度分百六、大分十三、小分十四"

def reconstruct_dayan_boundary_rates():
    """按“前差—后差—中差—爻末率—度差”复原各15°爻边界率。

    对第 j 个内边界：
      front = r[j] - r[j-1]
      back  = r[j+1] - r[j]
      middle = front - back
      end_rate = (r[j-1] + r[j] + middle/2) / 30

    “初爻无初率、上爻无末率”按原文特殊式反求两端：
      first_start = 2*r[0]/15 - first_end
      last_end    = 2*r[5]/15 - last_start

    端点率是每度加减分；逐度线性递变，逐度累积即二次段函数。
    """
    rates = DAYAN_RATE_SEQUENCE_WITH_NEXT
    endpoints = [None] * 7
    for j in range(1, 6):
        r0, r1, r2 = rates[j - 1:j + 2]
        front = r1 - r0
        back = r2 - r1
        middle = front - back
        endpoints[j] = (r0 + r1 + middle / 2) / (2 * DAYAN_YAO_WIDTH_DEGREES)
    endpoints[0] = (
        F(2 * DAYAN_RATES[0], DAYAN_YAO_WIDTH_DEGREES) - endpoints[1]
    )
    endpoints[6] = (
        F(2 * DAYAN_RATES[-1], DAYAN_YAO_WIDTH_DEGREES) - endpoints[5]
    )
    return tuple(endpoints)

DAYAN_BOUNDARY_RATES = reconstruct_dayan_boundary_rates()

def reconstruct_dayan_nodes():
    """积分每爻的线性每度率，返回0°至90°的累计月去黄道数。"""
    nodes = [F(0)]
    for i in range(6):
        area = F(DAYAN_YAO_WIDTH_DEGREES, 2) * (
            DAYAN_BOUNDARY_RATES[i] + DAYAN_BOUNDARY_RATES[i + 1]
        )
        nodes.append(nodes[-1] + area)
    return tuple(nodes)

DAYAN_EXACT_NODES = reconstruct_dayan_nodes()

def dayan_curve(theta_degrees: float) -> float:
    """大衍六爻插值的连续重建：每爻内对每度率作线性递变后累积。"""
    if not 0.0 <= theta_degrees <= 90.0:
        raise ValueError("theta must be in [0, 90]")
    idx = min(int(theta_degrees / DAYAN_YAO_WIDTH_DEGREES), 5)
    local = theta_degrees - idx * DAYAN_YAO_WIDTH_DEGREES
    d0 = float(DAYAN_BOUNDARY_RATES[idx])
    d1 = float(DAYAN_BOUNDARY_RATES[idx + 1])
    base = float(DAYAN_EXACT_NODES[idx])
    slope = (d1 - d0) / DAYAN_YAO_WIDTH_DEGREES
    return base + d0 * local + slope * local * local / 2

# ---------------------------------------------------------------------------
# C. 只比较“表内坐标”的无量纲函数形状
# ---------------------------------------------------------------------------
def rms(values):
    return sqrt(sum(x * x for x in values) / len(values))

def shape_metrics(step=0.01):
    count = int(round(90.0 / step))
    jy_err, dayan_err, between_err, linear_err = [], [], [], []
    for n in range(count + 1):
        theta = n * step
        expected = sin(radians(theta))
        jy_norm = jy_curve(theta) / JYA_RADIUS
        dayan_norm = dayan_curve(theta) / float(DAYAN_EXACT_NODES[-1])
        linear_norm = theta / 90.0
        jy_err.append(jy_norm - expected)
        dayan_err.append(dayan_norm - expected)
        between_err.append(jy_norm - dayan_norm)
        linear_err.append(linear_norm - expected)
    return {
        "jy_max_abs_vs_sine": max(map(abs, jy_err)),
        "jy_rms_vs_sine": rms(jy_err),
        "dayan_max_abs_vs_sine": max(map(abs, dayan_err)),
        "dayan_rms_vs_sine": rms(dayan_err),
        "jy_dayan_max_abs_difference": max(map(abs, between_err)),
        "jy_dayan_rms_difference": rms(between_err),
        "linear_max_abs_vs_sine": max(map(abs, linear_err)),
        "linear_rms_vs_sine": rms(linear_err),
    }

def main():
    print("=== SOURCE / TEXTUAL WITNESSES ===")
    print("Jya raw segment deltas :", JYA_RAW_DELTAS)
    print("Jya corrected deltas   :", JYA_DELTAS)
    print("Jya raw cumulative text:", JYA_RAW_CUMULATIVE)
    print("Jya corrected cumulative:", tuple(JYA_CUMULATIVE[1:]))
    print("Jya cumulative text anomalies:", JYA_RAW_CUMULATIVE_ANOMALIES)
    print("Jya 15-degree anchors:", JYA_15_DEGREE_ANCHORS)
    print("Dayan New Tang rates:", DAYAN_RATES)
    print("Dayan printed cumulative:", DAYAN_PRINTED_CUMULATIVE)
    print("Dayan input transform 30/19:", DAYAN_INPUT_SCALE)
    print("Dayan small-image correction text:", DAYAN_SMALL_IMAGE_CORRECTION_TEXT)

    print("\\n=== DAYAN INTERPOLATION RECONSTRUCTION ===")
    print("Boundary rates:", tuple(float(x) for x in DAYAN_BOUNDARY_RATES))
    print("Exact cumulative nodes:", tuple(float(x) for x in DAYAN_EXACT_NODES))
    print("Printed nodes:", DAYAN_PRINTED_CUMULATIVE)
    print("Node residuals (exact - printed):",
          tuple(float(DAYAN_EXACT_NODES[i] - DAYAN_PRINTED_CUMULATIVE[i])
                for i in range(7)))

    print("\\n=== COMMON 15-DEGREE TABLE KNOTS ===")
    print("angle | jy normalized | Dayan normalized | difference")
    for i, angle in enumerate(range(0, 91, 15)):
        jy = JYA_15_DEGREE_ANCHORS[i] / JYA_RADIUS
        dy = float(DAYAN_EXACT_NODES[i] / DAYAN_EXACT_NODES[-1])
        print(f"{angle:2d} | {jy:.9f} | {dy:.9f} | {jy-dy:+.9f}")

    jy_increments = [
        JYA_15_DEGREE_ANCHORS[i + 1] - JYA_15_DEGREE_ANCHORS[i]
        for i in range(6)
    ]
    scale = float(DAYAN_EXACT_NODES[-1]) / JYA_RADIUS
    scaled_jya = [x * scale for x in jy_increments]
    residuals = [DAYAN_RATES[i] - scaled_jya[i] for i in range(6)]
    print("\\nJyā 15-degree increments:", jy_increments)
    print("Jyā increments scaled to Dayan amplitude:",
          tuple(round(x, 6) for x in scaled_jya))
    print("Dayan rate minus scaled Jyā increment:",
          tuple(round(x, 6) for x in residuals))

    print("\\n=== NORMALIZED SHAPE METRICS (0.01-degree grid) ===")
    metrics = shape_metrics()
    for key, value in metrics.items():
        print(f"{key:36s} {value:.9f}")

    # Conditional scale check. 月域 is day-to-day change in 定月 and the source
    # gloss says solar motion is included. Use mean synodic motion only as a
    # sensitivity anchor, not as a reconstruction of a specific historical day.
    mean_synodic_month = 29.53058
    mean_relative_daily_motion_deg = 360.0 / mean_synodic_month
    month_domain_arcmin = mean_relative_daily_motion_deg * 60
    jy_gap_amplitude_arcmin = (
        JYA_TO_MONTH_GAP_NUMERATOR * JYA_RADIUS * month_domain_arcmin
        / JYA_TO_MONTH_GAP_DENOMINATOR
    )
    jy_gap_amplitude_deg = jy_gap_amplitude_arcmin / 60
    dayan_circle = 365.256414  # project-verified Da Yan full-circle scale
    dayan_amplitude_native_deg = float(DAYAN_EXACT_NODES[-1]) / 120
    dayan_amplitude_modern_deg = dayan_amplitude_native_deg * 360 / dayan_circle
    required_month_domain_arcmin = (
        dayan_amplitude_modern_deg * 60 * JYA_TO_MONTH_GAP_DENOMINATOR
        / (JYA_TO_MONTH_GAP_NUMERATOR * JYA_RADIUS)
    )
    print("\\n=== CONDITIONAL AMPLITUDE CHECK ===")
    print(f"mean synodic daily motion: {mean_relative_daily_motion_deg:.9f} deg/day")
    print(f"Jyā->month-gap amplitude: {jy_gap_amplitude_arcmin:.6f} arcmin "
          f"= {jy_gap_amplitude_deg:.6f} deg")
    print(f"Dayan maximum: {dayan_amplitude_native_deg:.9f} Da Yan deg "
          f"= {dayan_amplitude_modern_deg:.6f} modern deg")
    print(f"Month-domain needed to match Dayan: {required_month_domain_arcmin:.6f} arcmin/day "
          f"= {required_month_domain_arcmin/60:.6f} deg/day")
    print("CAUTION: this uses mean synodic motion as a conditional scale anchor; "
          "it is not a date-specific reconstruction of the original 九执 月域.")

    # Regression tests.
    assert JYA_CUMULATIVE[-1] == 3438
    assert JYA_15_DEGREE_ANCHORS == (0, 890, 1719, 2431, 2978, 3321, 3438)
    assert tuple(DAYAN_EXACT_NODES[:5]) == tuple(F(x) for x in (0, 187, 358, 505, 620))
    assert round(float(DAYAN_EXACT_NODES[5])) == 695
    assert round(float(DAYAN_EXACT_NODES[6])) == 722
    assert DAYAN_INPUT_SCALE == F(30, 19)
    assert metrics["jy_rms_vs_sine"] < metrics["dayan_rms_vs_sine"]
    assert metrics["dayan_rms_vs_sine"] < metrics["linear_rms_vs_sine"]
    assert jy_gap_amplitude_deg < dayan_amplitude_modern_deg
    print("\\nPASS: table anchors, interpolation, shape comparison and conditional scale check.")
    print("LIMIT: table-axis similarity is not same-input/same-output algorithm identity.")

if __name__ == "__main__":
    main()
