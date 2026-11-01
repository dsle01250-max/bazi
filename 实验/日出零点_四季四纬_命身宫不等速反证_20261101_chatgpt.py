#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""四季×四纬：几何日出零点、黄道不等速上升和三种古法离散投影。
依赖 pyswisseph==2.10.03。传统宫支->黄经固定：戌=白羊、酉=金牛……
农历月份用于紫微对照；2025日期按 korean_lunar_calendar 0.3.1 先行核定，
仍须以中国农历官方历表独立复核。此程序不判定古法历史传承。
"""
from collections import defaultdict
import json
import math
import swisseph as swe

LON = 120.0
UTC_OFFSET_H = 8
LATITUDES = (0.0, 20.0, 40.0, 55.0)
# 四至二分之后的日期，避免恰逢太阳黄经30度分界。
DATES = (
    ("春分后", (2025, 3, 21), 2),
    ("夏至后", (2025, 6, 22), 5),
    ("秋分后", (2025, 9, 23), 8),
    ("冬至后", (2025, 12, 22), 11),
)
STEP_MINUTES = 10
BRANCH = "子丑寅卯辰巳午未申酉戌亥"
MODEL_NAMES = (
    "宋太阳实际30宫_固定卯时",
    "宋太阳实际30宫_日出时支修正_新假设",
    "日出连续15度每小时_新假设",
    "紫微命宫_传统黄经映射",
    "紫微身宫_传统黄经映射",
)


def error_deg(x, y):
    return abs((x - y + 180.0) % 360.0 - 180.0)


def zodiac_midpoint(branch):
    return ((10 - branch) % 12) * 30.0 + 15.0


def local_hour(jd_ut):
    return swe.revjul(jd_ut + UTC_OFFSET_H / 24.0)[3] % 24.0


def hour_branch(jd_ut):
    return int(math.floor((local_hour(jd_ut) + 1.0) / 2.0)) % 12


def sun_deg(jd_ut):
    return swe.calc_ut(jd_ut, swe.SUN, swe.FLG_SWIEPH)[0][0] % 360.0


def asc_deg(jd_ut, latitude):
    return swe.houses_ex(jd_ut, latitude, LON, b"P")[1][0] % 360.0


def geometric_sunrise(ymd, latitude):
    start_ut = swe.julday(*ymd, 0.0) - UTC_OFFSET_H / 24.0
    flags = swe.CALC_RISE | swe.BIT_DISC_CENTER | swe.BIT_NO_REFRACTION
    status, times = swe.rise_trans(start_ut, swe.SUN, flags, (LON, latitude, 0.0), 0.0, 0.0)
    assert status == 0
    return times[0]


def time_for_asc_plus30(jd_rise, latitude):
    initial = asc_deg(jd_rise, latitude)
    lo, hi = 0.0, 8.0
    assert (asc_deg(jd_rise + hi / 24.0, latitude) - initial) % 360.0 > 30.0
    for _ in range(45):
        mid = (lo + hi) / 2.0
        delta = (asc_deg(jd_rise + mid / 24.0, latitude) - initial) % 360.0
        if delta >= 30.0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2.0


def run():
    accum = defaultdict(lambda: defaultdict(list))
    rows = []
    for season, ymd, lunar_m in DATES:
        for latitude in LATITUDES:
            jd_rise = geometric_sunrise(ymd, latitude)
            solar = sun_deg(jd_rise)
            asc_at_rise = asc_deg(jd_rise, latitude)
            residual = error_deg(solar, asc_at_rise)
            assert residual < 0.10, (season, latitude, residual)
            h_rise = hour_branch(jd_rise)
            sun_palace = (10 - int(solar // 30)) % 12
            errors = defaultdict(list)
            same_sign = defaultdict(int)
            for minute in range(0, 1441, STEP_MINUTES):
                instant = jd_rise + minute / 1440.0
                h = hour_branch(instant)
                asc = asc_deg(instant, latitude)
                # 宋太阳安命Q=J+3-h，J取太阳实际回归黄经30度宫。
                q = (sun_palace + 3 - h) % 12
                # 仅为反事实实验：将固定卯时锚移到日出时支。
                q_rise = (sun_palace + h_rise - h) % 12
                # 紫微全书Z=m+1-h、S=m+1+h（两者采用相同农历月份）。
                z = (lunar_m + 1 - h) % 12
                s = (lunar_m + 1 + h) % 12
                predictions = (
                    zodiac_midpoint(q),
                    zodiac_midpoint(q_rise),
                    (solar + 15.0 * minute / 60.0) % 360.0,
                    zodiac_midpoint(z),
                    zodiac_midpoint(s),
                )
                for name, pred in zip(MODEL_NAMES, predictions):
                    errors[name].append(error_deg(pred, asc))
                    accum[latitude][name].append(errors[name][-1])
                    same_sign[name] += int(int(pred // 30) == int(asc // 30))
            rows.append({
                "season": season, "date": "-".join(map(str, ymd)),
                "latitude": latitude, "lunar_month_candidate": lunar_m,
                "sunrise_BJT_hour": round(local_hour(jd_rise), 5),
                "sunrise_branch": BRANCH[h_rise],
                "sunrise_solar_tropical_deg": round(solar, 5),
                "sunrise_asc_tropical_deg": round(asc_at_rise, 5),
                "sunrise_residual_deg": round(residual, 5),
                "first_plus30_hours": round(time_for_asc_plus30(jd_rise, latitude), 5),
                "sample_count": 145,
                "mae_deg": {n: round(sum(v) / len(v), 3) for n, v in errors.items()},
                "same_sign_count": dict(same_sign),
            })
    assert len(rows) == 16
    assert all(r["sample_count"] == 145 for r in rows)
    summary = {str(lat): {n: round(sum(v) / len(v), 3)
                          for n, v in accum[lat].items()} for lat in LATITUDES}
    print(json.dumps({"engine": "pyswisseph " + swe.version,
                      "coordinate": "tropical ecliptic, longitude 120E, UTC+8",
                      "sunrise_definition": "solar center, geometric, no refraction",
                      "step_minutes": STEP_MINUTES,
                      "total_samples": 16 * 145,
                      "mae_by_latitude": summary, "rows": rows},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    run()
