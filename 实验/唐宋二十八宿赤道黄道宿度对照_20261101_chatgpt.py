#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""唐宋二十八宿历史宿度恢复与赤道/黄道对照。

Run from any working directory:
  python 实验/唐宋二十八宿赤道黄道宿度对照_20261101_chatgpt.py

Input:
  ../数据/唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json

Method:
- Preserve the historical du values exactly as transcribed.
- Each table has its own circle_total_historical_du. Normalize to 360 degrees
  ONLY for cross-table angular comparison.
- Mansion order begins at 角, proceeding in the traditional order.
- Boundary offsets are cumulative and anchored at 角=0 in each comparison.
- The script does not infer missing distance-star identities or combine the
  separate Song Two Dynasties star catalogue with the Chongning calendar table.
- No modern star identifiers are assigned. No historical epoch is fabricated.

This is a source transcription / arithmetic validation tool, not a modern
astrometric reconstruction. See the paired memo for evidence limits.
"""
from __future__ import annotations
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "数据" / "唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json"


def normalize_widths(table: dict, order: list[str]) -> list[float]:
    widths = table["widths_historical_du"]
    total = float(table["circle_total_historical_du"])
    assert list(widths) == order, "JSON mansion order mismatch"
    vals = [float(widths[name]) for name in order]
    assert all(v > 0 for v in vals)
    assert abs(sum(vals) - total) < 1e-7, (sum(vals), total)
    return [v * 360.0 / total for v in vals]


def cumulative(values: list[float]) -> list[float]:
    out, acc = [], 0.0
    for v in values:
        acc += v
        out.append(acc)
    # The final boundary is 360°, but use modulo-safe assertion.
    assert abs(acc - 360.0) < 1e-7
    return out


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    order = data["mansion_order"]
    assert len(order) == 28 and len(set(order)) == 28

    tang = data["tables"]["tang_kaiyuan"]
    song_eq = data["tables"]["song_chongning_equatorial"]
    song_ecl = data["tables"]["song_chongning_ecliptic"]

    tang_w = normalize_widths(tang, order)
    song_eq_w = normalize_widths(song_eq, order)
    song_ecl_w = normalize_widths(song_ecl, order)

    tang_b = cumulative(tang_w)
    song_eq_b = cumulative(song_eq_w)
    song_ecl_b = cumulative(song_ecl_w)

    # Compare boundary positions with the first mansion origin fixed at 角=0.
    tang_song_boundary_delta = [
        song_eq_b[i] - tang_b[i] for i in range(27)
    ]
    eq_ecl_boundary_delta = [
        song_ecl_b[i] - song_eq_b[i] for i in range(27)
    ]

    # Width deltas (per mansion).
    tang_song_width_delta = [song_eq_w[i] - tang_w[i] for i in range(28)]
    eq_ecl_width_delta = [song_ecl_w[i] - song_eq_w[i] for i in range(28)]

    # Invariants: the source tables have their own historical full-circle units.
    assert abs(sum(tang["widths_historical_du"].values()) - 365.25) < 1e-8
    assert abs(sum(song_eq["widths_historical_du"].values()) - 365.2572) < 1e-8
    assert abs(sum(song_ecl["widths_historical_du"].values()) - 365.2572) < 1e-8

    max_tang_song_boundary = max(abs(x) for x in tang_song_boundary_delta)
    max_eq_ecl_boundary = max(abs(x) for x in eq_ecl_boundary_delta)
    max_tang_song_width = max(abs(x) for x in tang_song_width_delta)
    max_eq_ecl_width = max(abs(x) for x in eq_ecl_width_delta)

    # Regression guards for the currently transcribed source values.
    assert abs(max_tang_song_boundary - 4.4339874) < 0.002
    assert abs(max_eq_ecl_boundary - 3.2032223) < 0.002
    assert abs(max_tang_song_width - 1.4787406) < 0.002
    assert abs(max_eq_ecl_width - 2.7104189) < 0.002

    print("SOURCE DATA VALIDATED")
    print("Mansions:", len(order))
    print("Circle totals (historical du):",
          tang["circle_total_historical_du"],
          song_eq["circle_total_historical_du"],
          song_ecl["circle_total_historical_du"])
    print()
    print("Normalized angular widths and differences (degrees):")
    print("宿 | 唐赤道 | 宋赤道 | 宋黄道 | 唐→宋赤道 | 宋赤道→黄道")
    for i, name in enumerate(order):
        print(f"{name:2s} | {tang_w[i]:8.4f} | {song_eq_w[i]:8.4f} | "
              f"{song_ecl_w[i]:8.4f} | {tang_song_width_delta[i]:+9.4f} | "
              f"{eq_ecl_width_delta[i]:+9.4f}")
    print()
    print("Cumulative boundary displacement from 角 origin:")
    print("唐赤道→宋赤道 max abs:", round(max_tang_song_boundary, 4), "deg")
    print("宋赤道→宋黄道 max abs:", round(max_eq_ecl_boundary, 4), "deg")
    print("Mean absolute width change, Tang→Song equatorial:",
          round(mean(abs(x) for x in tang_song_width_delta), 4), "deg")
    print("Mean absolute width change, Song equatorial→ecliptic:",
          round(mean(abs(x) for x in eq_ecl_width_delta), 4), "deg")
    print()
    print("Extremes:")
    print("Song equatorial narrowest/widest:",
          order[min(range(28), key=lambda i: song_eq_w[i])],
          round(min(song_eq_w), 4),
          order[max(range(28), key=lambda i: song_eq_w[i])],
          round(max(song_eq_w), 4))
    print("Song ecliptic narrowest/widest:",
          order[min(range(28), key=lambda i: song_ecl_w[i])],
          round(min(song_ecl_w), 4),
          order[max(range(28), key=lambda i: song_ecl_w[i])],
          round(max(song_ecl_w), 4))
    print()
    print("Tang Kaiyuan distance-star rows:",
          len(tang["distance_star_notes"]),
          "of 28; missing entries remain explicit nulls.")
    print("Song Two Dynasties catalogue rows:",
          len(data["tables"]["song_two_dynasties_distance_star_catalog"]
              ["polar_distance_notes"]),
          "(kept separate from Chongning calendar tables).")
    print("PASS: arithmetic and source-table consistency checks passed.")


if __name__ == "__main__":
    main()
