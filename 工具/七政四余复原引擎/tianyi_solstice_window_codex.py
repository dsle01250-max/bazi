#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A5: 天乙贵人起点与二至宿区间的数值核。

预注册判据：
- 主检验：冬至点 270 度是否在 [斗起, 女起)，夏至点 90 度是否在 [井起, 柳起)。
- 负对照：同一二至点是否在 [角起, 氐起) 或 [奎起, 胃起)。
- 主表固定为 -1000..1000 每世纪 1 点；逐年扫描只用于细化边界。

坐标口径：几何、平黄道与平春分点 of-date。二至点固定为回归黄经 270/90 度；
距星沿用 qizheng_engine 的 J2000 坐标与 IAU2006 近似岁差。未加章动、光行差、
自行，也未把一行宿宽反推为距星位置。

本件只核窗口与判别力，不判断天乙起源或效力。
"""
from __future__ import annotations

import os
import sys
from dataclasses import dataclass

import ephem

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import qizheng_engine as qz  # noqa: E402
from yixing_728_ecliptic_su import (  # noqa: E402
    BRIGHT_ANCHORS,
    DEG_MODERN_TO_CN,
    YIXING_728_SU,
)

WINTER_LON = 270.0
SUMMER_LON = 90.0
PRIMARY_WINTER = ("斗", "牛")
PRIMARY_SUMMER = ("井", "鬼")
NEGATIVE_PAIRS = (("角", "亢"), ("奎", "娄"))
CENTURY_YEARS = tuple(range(-1000, 1001, 100))

# qizheng_engine.py 明载的六颗 J2000 黄经回归锚；这是回归自检，不是独立星表。
ANCHOR_EXPECTED_J2000 = {
    "角": 203.84,
    "氐": 225.08,
    "心": 249.76,
    "室": 353.49,
    "毕": 69.79,
    "星": 147.28,
}


@dataclass(frozen=True)
class Hit:
    inside: bool
    xiu: str
    inner_modern: float
    inner_cn: float


def ephem_date(year: int, month: int = 6, day: int = 21) -> ephem.Date:
    """PyEphem astronomical year numbering: 0 = 1 BCE."""
    return ephem.Date(f"{year}/{'%d' % month}/{'%d' % day} 00:00:00")


def distars(year: int):
    return qz.distar_lons(ephem_date(year))


def circular_span_contains(lon: float, lo: float, hi: float) -> bool:
    span = (hi - lo) % 360.0
    offset = (lon - lo) % 360.0
    return offset < span


def pair_hit(lon: float, dl, pair: tuple[str, str]) -> Hit:
    """Pair means the union of two consecutive xiu: [first start, next-after-second start)."""
    names = [name for name, _ in dl]
    starts = dict(dl)
    first, second = pair
    i = names.index(second)
    following = names[(i + 1) % len(names)]
    lo, hi = starts[first], starts[following]
    label = qz.xiu(lon, dl)
    name = label[0]
    start = starts[name]
    inner = (lon - start) % 360.0
    return Hit(
        circular_span_contains(lon, lo, hi),
        name,
        inner,
        inner * DEG_MODERN_TO_CN,
    )


def contiguous_ranges(years: list[int]) -> list[tuple[int, int]]:
    if not years:
        return []
    out = []
    start = prev = years[0]
    for year in years[1:]:
        if year != prev + 1:
            out.append((start, prev))
            start = year
        prev = year
    out.append((start, prev))
    return out


def fmt_ranges(ranges: list[tuple[int, int]]) -> str:
    return "、".join(str(a) if a == b else f"{a}..{b}" for a, b in ranges) or "无"


def anchor_check() -> bool:
    dl = dict(qz.distar_lons(ephem.Date("2000/1/1 12:00:00")))
    print("\n[自检1] 六颗亮距星 J2000 回归锚（阈值 <0.5 中国度）")
    ok = True
    for name in BRIGHT_ANCHORS:
        got = dl[name]
        expected = ANCHOR_EXPECTED_J2000[name]
        delta_modern = abs((got - expected + 180.0) % 360.0 - 180.0)
        delta_cn = delta_modern * DEG_MODERN_TO_CN
        passed = delta_cn < 0.5
        ok &= passed
        print(
            f"  {name}: got={got:8.3f} expected={expected:8.3f} "
            f"delta={delta_cn:.3f}中国度 {'PASS' if passed else 'FAIL'}"
        )
    print("  注意：这是 qizheng 已登记坐标的回归检查，不是独立星表交叉验证。")
    return ok


def yixing_check() -> bool:
    count_ok = len(YIXING_728_SU) == 28
    nominal_delta = abs(sum(YIXING_728_SU.values()) - 365.25)
    print("\n[自检2] 一行宿宽输入")
    print(
        f"  宿数={len(YIXING_728_SU)}（应28）；视读和={sum(YIXING_728_SU.values()):.2f}中国度，"
        f"距名义周天差={nominal_delta:.2f}（源文件已登记待终校，不据此调参）"
    )
    return count_ok


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    print("=" * 100)
    print("A5 天乙贵人起点与二至宿区间：预注册数值核")
    print("=" * 100)
    print("口径：几何平黄道/平春分点 of-date；冬至 λ=270°，夏至 λ=90°；岁差沿 qizheng IAU2006 近似。")
    print("主区间：[斗起,女起)=斗+牛；[井起,柳起)=井+鬼。世纪样本固定 21 点。")

    anchors_ok = anchor_check()
    yixing_ok = yixing_check()

    print("\n[主检验] -1000..1000 每世纪")
    print("  年份    冬至落宿/入宿中国度  斗+牛   夏至落宿/入宿中国度  井+鬼   同时")
    century_rows = []
    for year in CENTURY_YEARS:
        dl = distars(year)
        winter = pair_hit(WINTER_LON, dl, PRIMARY_WINTER)
        summer = pair_hit(SUMMER_LON, dl, PRIMARY_SUMMER)
        both = winter.inside and summer.inside
        century_rows.append((year, winter, summer, both))
        print(
            f"  {year:5d}    {winter.xiu}{winter.inner_cn:7.2f}       "
            f"{'Y' if winter.inside else 'N':>3}    {summer.xiu}{summer.inner_cn:7.2f}       "
            f"{'Y' if summer.inside else 'N':>3}    {'Y' if both else 'N':>3}"
        )

    n = len(century_rows)
    nw = sum(r[1].inside for r in century_rows)
    ns = sum(r[2].inside for r in century_rows)
    nb = sum(r[3] for r in century_rows)
    print("\n[成立比例：世纪样本，不把恒真读成发现]")
    print(f"  冬至∈斗+牛：{nw}/{n} = {nw/n:.1%}")
    print(f"  夏至∈井+鬼：{ns}/{n} = {ns/n:.1%}")
    print(f"  两者同时成立：{nb}/{n} = {nb/n:.1%}")

    print("\n[逐年边界细化；仅细化，不替代世纪主样本]")
    winter_years, summer_years, both_years = [], [], []
    for year in range(-1000, 1001):
        dl = distars(year)
        winter = pair_hit(WINTER_LON, dl, PRIMARY_WINTER).inside
        summer = pair_hit(SUMMER_LON, dl, PRIMARY_SUMMER).inside
        if winter:
            winter_years.append(year)
        if summer:
            summer_years.append(year)
        if winter and summer:
            both_years.append(year)
    print(f"  冬至窗口：{fmt_ranges(contiguous_ranges(winter_years))}")
    print(f"  夏至窗口：{fmt_ranges(contiguous_ranges(summer_years))}")
    print(f"  同时窗口：{fmt_ranges(contiguous_ranges(both_years))}")

    print("\n[负对照：固定宿对同一二至点作同样扫描]")
    negative_any = False
    for pair in NEGATIVE_PAIRS:
        for label, lon in (("冬至", WINTER_LON), ("夏至", SUMMER_LON)):
            hits = sum(pair_hit(lon, distars(year), pair).inside for year in CENTURY_YEARS)
            negative_any |= hits > 0
            print(f"  {label}∈{pair[0]}+{pair[1]}：{hits}/{n} = {hits/n:.1%}")
    print("  负对照有命中：%s" % ("是（主检验判别力须降级）" if negative_any else "否"))

    print("\n[外部文本一致性检查：不并入主判据]")
    han_dl = distars(-104)
    han = pair_hit(WINTER_LON, han_dl, PRIMARY_WINTER)
    print(
        f"  -104 冬至实算={han.xiu}{han.inner_cn:.2f}中国度入；《汉书》称“中牵牛初”。"
    )
    han_exact = han.xiu == "牛" and han.inner_cn < 0.5
    print(f"  对“牛初<0.5中国度”的逐字命中：{'PASS' if han_exact else 'FAIL'}。")
    print("  因而主检验的‘斗+牛并集命中’不能冒充《汉书》牛初的度级复现。")

    print("\n[边界]")
    print("  1. 窗口只表示指定宿区间在该岁差模型下容纳二至点，不证明天乙起源或预测效力。")
    print("  2. 约言未给宿内度；‘两宿并集’是本实验的显式操作化，不是原文唯一可能解释。")
    print("  3. 距星模型未含自行、章动和暗距星认定误差；-1000..1000 的精确边界年只作模型内结果。")
    print("  4. 《景祐六壬》的旦暮起例与《命理约言》的冬夏读法分别保留，本件不裁并。")

    mechanical_ok = anchors_ok and yixing_ok
    print(f"\n机械自检总结果：{'PASS' if mechanical_ok else 'FAIL'}")
    return 0 if mechanical_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
