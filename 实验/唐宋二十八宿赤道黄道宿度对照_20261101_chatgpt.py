#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""汉—唐文本层—北宋二十八宿历史宿度分层与赤道/黄道对照。

Run:
  python 实验/唐宋二十八宿赤道黄道宿度对照_20261101_chatgpt.py

Data:
  ../数据/唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json

Critical source-control rule:
- The complete 365.25-du table is attributed to 淮南子·天文训, NOT
  mislabeled as a complete Tang Kaiyuan observation table.
- 开元占经卷60石氏宿度 is a distinct partial text layer (e.g. 氐=6).
- 开元占经卷106 contains partial mansion widths and distance-star notes;
  亢/胃 widths are null in this transcription and MUST NOT be imputed.
- 宋两朝天文志 star catalogue is stored separately from the 崇宁历 tables.
- 崇宁纪元历 (1106 label) supplies both equatorial and ecliptic widths.
- Historical "du" is not modern 360° degree. Normalize only by each table's
  own full-circle total for comparative plots. This does not prove a physical
  precession-only shift: star selection, observation, epoch and unit all matter.

This is a transcription and arithmetic regression test, not a modern
astrometric reconstruction. It does not identify historical stars by modern
catalogue IDs or infer an exact observing epoch where the text does not give it.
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
    assert abs(acc - 360.0) < 1e-7
    return out


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    order = data["mansion_order"]
    assert len(order) == 28 and len(set(order)) == 28

    han = data["tables"]["huainanzi_early"]
    song_eq = data["tables"]["song_chongning_equatorial"]
    song_ecl = data["tables"]["song_chongning_ecliptic"]
    kaiyuan60 = data["tables"]["kaiyuan_juan60_shishi_partial"]
    kaiyuan106 = data["tables"]["kaiyuan_juan106_partial"]

    han_w = normalize_widths(han, order)
    song_eq_w = normalize_widths(song_eq, order)
    song_ecl_w = normalize_widths(song_ecl, order)

    han_b = cumulative(han_w)
    song_eq_b = cumulative(song_eq_w)
    song_ecl_b = cumulative(song_ecl_w)

    han_song_boundary_delta = [song_eq_b[i] - han_b[i] for i in range(27)]
    eq_ecl_boundary_delta = [song_ecl_b[i] - song_eq_b[i] for i in range(27)]
    han_song_width_delta = [song_eq_w[i] - han_w[i] for i in range(28)]
    eq_ecl_width_delta = [song_ecl_w[i] - song_eq_w[i] for i in range(28)]

    assert abs(sum(han["widths_historical_du"].values()) - 365.25) < 1e-8
    assert abs(sum(song_eq["widths_historical_du"].values()) - 365.2572) < 1e-8
    assert abs(sum(song_ecl["widths_historical_du"].values()) - 365.2572) < 1e-8

    # The two Kaiyuan source layers remain incomplete / distinct.
    assert kaiyuan60["circle_total_historical_du"] is None
    assert len(kaiyuan60["widths_historical_du"]) == 7
    k106_vals = list(kaiyuan106["widths_historical_du"].values())
    assert len(k106_vals) == 28 and sum(v is None for v in k106_vals) == 2
    assert kaiyuan106["widths_historical_du"]["亢"] is None
    assert kaiyuan106["widths_historical_du"]["胃"] is None
    assert len(kaiyuan106["distance_star_notes"]) == 28

    max_han_song_boundary = max(abs(x) for x in han_song_boundary_delta)
    max_eq_ecl_boundary = max(abs(x) for x in eq_ecl_boundary_delta)
    max_han_song_width = max(abs(x) for x in han_song_width_delta)
    max_eq_ecl_width = max(abs(x) for x in eq_ecl_width_delta)

    assert abs(max_han_song_boundary - 4.4339874) < 0.002
    assert abs(max_eq_ecl_boundary - 3.2032223) < 0.002
    assert abs(max_han_song_width - 1.4787406) < 0.002
    assert abs(max_eq_ecl_width - 2.7104189) < 0.002

    print("SOURCE DATA VALIDATED")
    print("Mansions:", len(order))
    print("Circle totals (historical du):",
          han["circle_total_historical_du"],
          song_eq["circle_total_historical_du"],
          song_ecl["circle_total_historical_du"])
    print("Kaiyuan juan60 Shishi rows:", len(kaiyuan60["widths_historical_du"]))
    print("Kaiyuan juan106 width values:",
          sum(v is not None for v in k106_vals), "/ 28 (two missing, not imputed)")
    print()
    print("宿 | 淮南子 | 宋赤道 | 宋黄道 | 淮南子→宋赤道 | 宋赤道→黄道")
    for i, name in enumerate(order):
        print(f"{name:2s} | {han_w[i]:8.4f} | {song_eq_w[i]:8.4f} | "
              f"{song_ecl_w[i]:8.4f} | {han_song_width_delta[i]:+9.4f} | "
              f"{eq_ecl_width_delta[i]:+9.4f}")
    print()
    print("Cumulative boundary displacement from 角 origin:")
    print("淮南子→宋崇宁赤道宿界 max abs:",
          round(max_han_song_boundary, 4), "deg")
    print("宋崇宁赤道→黄道宿界 max abs:",
          round(max_eq_ecl_boundary, 4), "deg")
    print("Mean absolute width change, 淮南子→宋赤道:",
          round(mean(abs(x) for x in han_song_width_delta), 4), "deg")
    print("Mean absolute width change, 宋赤道→黄道:",
          round(mean(abs(x) for x in eq_ecl_width_delta), 4), "deg")
    print()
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
    print("PASS: source-layer and arithmetic checks passed.")


if __name__ == "__main__":
    main()
