#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历代二十八宿宿度版本控制、赤道/黄道分离与“宿名-only”量化误差。

Run:
  python 实验/唐宋二十八宿赤道黄道宿度对照_20261101_chatgpt.py

Reads:
  ../数据/唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json

Source hierarchy:
- 元史卷52 provides six survey columns: Han Luo Xia-hong, Tang Yixing,
  Song Huangyou, Song Yuanfeng, Song Chongning, Yuan Zhiyuan.
- Yuan Shi colophon note 9 explicitly says blank cells carry forward the
  previous column. It corrects Chongning east total 78->79.
- Yuan Shi note 10 corrects Chongning north total 94.75 to Song Shi 79's
  94.0072. Note 11 supplies Huangyou Jing 34-degree correction.
- Song Shi 79 gives Chongning equatorial and ecliptic mansion widths.
- Yuan Shi 54 gives Zhiyuan equatorial and ecliptic mansion widths plus
  the formula pipeline and the Moon's separate white-path calculations.
- Huainanzi, Kaiyuan juan60 Shishi, Kaiyuan juan106, Song Two Dynasties
  star catalogue remain separate source layers; never splice them into
  a complete table unless an explicit source rule justifies it.

Historical du is normalized by each survey's own full-circle total to
360 degrees only for comparison. Mansion-name-only quantization assumes
uniform position within the relevant coordinate circle and uses the bin
midpoint as the estimator. It is an information-loss bound, NOT historical
instrument precision. Equatorial宿度 gives an equatorial coordinate; it does
not by itself provide lunar ecliptic longitude without lunar declination /
polar distance and the epoch-specific equator-ecliptic transform.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "数据" / "唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json"


def normalize(table: dict, order: list[str]) -> list[float]:
    widths = table["widths_historical_du"]
    total = float(table["circle_total_historical_du"])
    assert list(widths) == order
    vals = [float(widths[n]) for n in order]
    assert all(v > 0 for v in vals)
    assert abs(sum(vals) - total) < 1e-7, (sum(vals), total)
    return [v * 360.0 / total for v in vals]


def cumulative(xs: list[float]) -> list[float]:
    out, acc = [], 0.0
    for x in xs:
        acc += x
        out.append(acc)
    assert abs(acc - 360.0) < 1e-7
    return out


def quantization_stats(widths: list[float]) -> dict:
    """Uniform-circle expected midpoint reconstruction error."""
    # For a bin of width w: integral |x| dx = w²/4; integral x² dx = w³/12.
    mean_abs = sum(w*w/4.0 for w in widths) / 360.0
    rms = math.sqrt(sum(w*w*w/12.0 for w in widths) / 360.0)
    return {
        "mean_abs_deg": mean_abs,
        "rms_deg": rms,
        "max_abs_deg": max(widths)/2.0,
        "min_bin_deg": min(widths),
        "max_bin_deg": max(widths),
    }


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    order = data["mansion_order"]
    assert len(order) == 28

    survey = data["tables"]["historical_survey_series"]
    labels = ["汉洛下闳", "唐一行", "宋皇祐", "宋元丰", "宋崇宁", "元至元"]
    widths, bounds = {}, {}
    for label in labels:
        widths[label] = normalize(survey[label], order)
        bounds[label] = cumulative(widths[label])

    # Source-specific checks. These are deliberate guards against accidental
    # mixing of the Han/Stone/Kaiyuan/Song/Yuan source layers.
    expected_totals = {
        "汉洛下闳":365.25, "唐一行":365.25, "宋皇祐":365.25,
        "宋元丰":365.25, "宋崇宁":365.2572, "元至元":365.2575
    }
    for label, total in expected_totals.items():
        assert abs(survey[label]["circle_total_historical_du"]-total)<1e-8
        assert len(survey[label]["widths_historical_du"])==28

    # The source's sparse table is expanded with blanks carrying forward.
    assert survey["唐一行"]["widths_historical_du"]["虚"] == 10.25
    assert survey["宋皇祐"]["widths_historical_du"]["虚"] == 10.25
    assert survey["宋元丰"]["widths_historical_du"]["虚"] == 9.25
    assert survey["宋崇宁"]["widths_historical_du"]["虚"] == 9.2572

    print("SIX HISTORICAL SURVEYS: normalized widths and boundary drift")
    base = bounds["汉洛下闳"]
    for label in labels:
        bdelta = [bounds[label][i]-base[i] for i in range(27)]
        wdelta = [widths[label][i]-widths["汉洛下闳"][i] for i in range(28)]
        q = quantization_stats(widths[label])
        print(
            f"{label}: total={expected_totals[label]}, "
            f"max_boundary_shift_vs_Han={max(abs(x) for x in bdelta):.4f}°, "
            f"max_single_width_change={max(abs(x) for x in wdelta):.4f}°, "
            f"name_only_MAE={q['mean_abs_deg']:.4f}°, "
            f"name_only_RMSE={q['rms_deg']:.4f}°, "
            f"max_midpoint_error={q['max_abs_deg']:.4f}°"
        )

    print()
    print("ADJACENT SURVEY CHANGES (circular coordinate normalized to 360°)")
    for a, b in zip(labels, labels[1:]):
        bd = [bounds[b][i]-bounds[a][i] for i in range(27)]
        print(f"{a} -> {b}: max_abs_boundary_shift={max(abs(x) for x in bd):.4f}°")

    # Huainanzi and Han Luo Xia-hong are distinct source versions.
    huainan = data["tables"]["huainanzi_early"]
    hwidth = normalize(huainan, order)
    han_width = widths["汉洛下闳"]
    hbd = cumulative(hwidth)
    hanbd = bounds["汉洛下闳"]
    diff = [hanbd[i]-hbd[i] for i in range(27)]
    print()
    print("HUAINANZI vs HAN LUO XIA-HONG:")
    print("max boundary difference =", round(max(abs(x) for x in diff), 4), "deg")
    print("Only the 箕/斗 division is displaced in this transcription; keep the"
          " two historical source records separate.")

    # Coordinate-frame control: equatorial vs ecliptic mansion widths.
    frame_pairs = [
        ("宋崇宁", "song_chongning_equatorial", "song_chongning_ecliptic"),
        ("元至元", "yuan_zhiyuan_equatorial", "yuan_zhiyuan_ecliptic"),
    ]
    print()
    print("EQUATORIAL vs ECLIPTIC MANSION PARTITIONS:")
    for label, eq_key, ecl_key in frame_pairs:
        eq = normalize(data["tables"][eq_key], order)
        ecl = normalize(data["tables"][ecl_key], order)
        eq_b, ecl_b = cumulative(eq), cumulative(ecl)
        boundary = [ecl_b[i]-eq_b[i] for i in range(27)]
        width = [ecl[i]-eq[i] for i in range(28)]
        q_eq, q_ecl = quantization_stats(eq), quantization_stats(ecl)
        print(
            f"{label}: max_boundary_shift={max(abs(x) for x in boundary):.4f}°, "
            f"max_mansion_width_change={max(abs(x) for x in width):.4f}°, "
            f"equatorial_name_only_MAE/RMSE={q_eq['mean_abs_deg']:.4f}/"
            f"{q_eq['rms_deg']:.4f}°, "
            f"ecliptic_name_only_MAE/RMSE={q_ecl['mean_abs_deg']:.4f}/"
            f"{q_ecl['rms_deg']:.4f}°"
        )

    # Do not merge distinct source tables into a false complete Tang table.
    k106 = data["tables"]["kaiyuan_juan106_partial"]
    assert sum(v is None for v in k106["widths_historical_du"].values()) == 2
    k60 = data["tables"]["kaiyuan_juan60_shishi_partial"]
    assert k60["circle_total_historical_du"] is None
    assert len(k60["widths_historical_du"]) == 7

    print()
    print("MOON-COORDINATE LIMIT:")
    print("The historical lunar algorithm is not just mansion label + ecliptic"
          " longitude. Yuan Shi 54 computes the Moon's Huangdao position, maps"
          " it to the equator, then calculates its separate Bai-dao path and"
          " polar distance. A宿名 or even宿名+宿内度 alone is insufficient to"
          " recover lunar ecliptic longitude unless the lunar declination/"
          "polar-distance component is also known.")
    print("PASS: all historical table totals, carry-forward rules, and"
          " coordinate-frame regression checks passed.")


if __name__ == "__main__":
    main()
