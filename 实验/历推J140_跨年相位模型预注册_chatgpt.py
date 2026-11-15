#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J140 frozen cross-year phase predictions for the Meio 1494/1497/1500 shichiyoreki.

Predictions only. No 1494/1500 manuscript observations are embedded.
Base: 1497-02-04 Julian, paper table 2 day 2:
A=345.5629, D=5.4786, mean longitude=340.0843, anomaly limit=59.
Chinese circle = 365.25 degrees.
"""
from fractions import Fraction

CIRCLE = Fraction(1461, 4)
BASE_MEAN = Fraction(3400843, 10000)
MEAN_SPEED = Fraction(1337, 100)
BASE_LIMIT = Fraction(59)

PERIODS = {
    "local_248_over_9": Fraction(248, 9),
    "qitai_long_27_5546": Fraction(137773, 5000),
    "j127_candidate_27_5544": Fraction(172215, 6250),
}

# 明応宿度 and 黄経初度 from Takesako 2020 p19.
# These are a modern reconstruction, not manuscript-written ecliptic longitudes.
MANSIONS = [
    ("斗", "272.94", "24.0"), ("牛", "296.94", "7.5"),
    ("女", "304.44", "11.0"), ("虚", "315.44", "10.25"),
    ("危", "325.69", "18.0"), ("室", "343.69", "17.0"),
    ("壁", "360.69", "10.0"), ("奎", "5.44", "17.5"),
    ("婁", "22.94", "13.0"), ("胃", "35.94", "14.5"),
    ("昴", "50.44", "11.0"), ("畢", "61.44", "16.0"),
    ("觜", "77.44", "1.0"), ("參", "78.44", "9.0"),
    ("井", "87.44", "30.0"), ("鬼", "117.44", "3.0"),
    ("柳", "120.44", "14.0"), ("星", "134.44", "7.0"),
    ("張", "141.44", "19.0"), ("翼", "160.44", "19.0"),
    ("軫", "179.44", "18.5"), ("角", "197.94", "13.0"),
    ("亢", "210.94", "9.0"), ("氐", "219.94", "16.0"),
    ("房", "235.94", "5.0"), ("心", "240.94", "5.0"),
    ("尾", "245.94", "17.0"), ("箕", "262.94", "10.0"),
]
MANSIONS = [(n, Fraction(s), Fraction(w)) for n, s, w in MANSIONS]
assert sum((w for _, _, w in MANSIONS), Fraction(0)) == CIRCLE

# Julian calendar JDN, integer day count.
def julian_jdn(year: int, month: int, day: int) -> int:
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - 32083

BASE_JDN = julian_jdn(1497, 2, 4)  # 明応6 正月初二

TARGETS = [
    ("1494-02-06_Iwase_year_start", 1494, 2, 6),
    ("1494-05-10_Iwase_last_day", 1494, 5, 10),
    ("1494-05-11_Bishamon_start_candidate", 1494, 5, 11),
    ("1500-01-31_Iwase_year_start", 1500, 1, 31),
    ("1500-07-15_Iwase_last_day", 1500, 7, 15),
]

def correction(phase: Fraction) -> Fraction:
    """Four-quadrant ±m(124-m)/700 correction; phase in 248-limit cycle."""
    x = phase % 248
    half = 0 if x < 124 else 1
    q = x if half == 0 else x - 124
    m = min(q, 124 - q)
    sign = 1 if half == 0 else -1
    return sign * m * (124 - m) / 700

def mansion_position(longitude: Fraction):
    x = longitude % CIRCLE
    for name, start, width in MANSIONS:
        offset = (x - start) % CIRCLE
        if offset < width:
            return name, offset
    raise AssertionError(f"No mansion for longitude {x}")

def predict(days_from_base: int, period: Fraction):
    mean = (BASE_MEAN + MEAN_SPEED * days_from_base) % CIRCLE
    phase = (BASE_LIMIT + Fraction(248 * days_from_base, 1) / period) % 248
    d = correction(phase)
    apparent = (mean + d) % CIRCLE
    return mean, phase, d, apparent, mansion_position(apparent)

def f4(x: Fraction) -> str:
    return f"{float(x):.4f}"

def circular_difference(a: Fraction, b: Fraction) -> Fraction:
    d = (a - b) % CIRCLE
    return min(d, CIRCLE - d)

def main():
    # Internal regression against published 1497 table 2.
    mean, phase, d, a, _ = predict(0, PERIODS["local_248_over_9"])
    assert (f4(mean), f4(phase), f4(d), f4(a)) == (
        "340.0843", "59.0000", "5.4786", "345.5629")
    mean, phase, d, a, _ = predict(1, PERIODS["local_248_over_9"])
    assert (f4(mean), f4(phase), f4(d), f4(a)) == (
        "353.4543", "68.0000", "5.4400", "358.8943")
    mean, phase, d, a, _ = predict(13, PERIODS["local_248_over_9"])
    assert (f4(mean), f4(phase), f4(d), f4(a)) == (
        "148.6443", "176.0000", "-5.3486", "143.2957")

    print("Base: 1497-02-04 Julian; all outputs are frozen predictions, not observations.")
    for label, y, m, day in TARGETS:
        offset = julian_jdn(y, m, day) - BASE_JDN
        print(f"\n{label}: d={offset}")
        outputs = {}
        for pname, period in PERIODS.items():
            mean, phase, d, apparent, (host, within) = predict(offset, period)
            outputs[pname] = apparent
            delta = circular_difference(apparent, predict(offset, PERIODS["local_248_over_9"])[3])
            print(
                pname,
                f"mean={f4(mean)} phase={f4(phase)} D={f4(d)}",
                f"A={f4(apparent)} raw_host={host}{f4(within)}",
                f"delta_vs_local={f4(delta)}",
                f"ticks_at_0.0001={float(delta * 10000):.1f}",
            )
        gap_qj = circular_difference(
            outputs["qitai_long_27_5546"], outputs["j127_candidate_27_5544"])
        gap_sq = circular_difference(
            outputs["local_248_over_9"], outputs["qitai_long_27_5546"])
        print(
            f"gap_short_vs_qitai={f4(gap_sq)}",
            f"gap_qitai_vs_j127={f4(gap_qj)}",
            f"max_abs_mean_speed_error_to_resolve_qitai_vs_j127="
            f"{float(gap_qj / abs(offset)):.9g} deg/day",
        )
    print("PASS: Fraction arithmetic and 1497 day2/day3/day15 regression.")
    print("OPEN: 1494/1500 manuscript image observations; E3 not tested.")

if __name__ == "__main__":
    main()
