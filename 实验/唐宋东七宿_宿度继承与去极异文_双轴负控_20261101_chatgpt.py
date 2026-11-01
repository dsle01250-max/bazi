#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理21：唐宋东七宿继承的赤道宽 vs 唐两本去极异文。
Run: python 实验/唐宋东七宿_宿度继承与去极异文_双轴负控_20261101_chatgpt.py
Needs: Python >=3.9; pyswisseph 2.10.x; existing factual ICRS JSON input in 数据/.
No network, no fitting; source tables deliberately remain distinct.
"""
from __future__ import annotations
import json
import tempfile
from pathlib import Path
import swisseph as swe

ROOT = Path(__file__).resolve().parents[1]
CAT = ROOT/"数据"/"东七宿_唐宋距星身份_现代恒星候选与原文出处_20261101_chatgpt.json"
LABELS = list("角亢氐房心尾箕")
DU_TANG = 365.25
DU_SONG = 365.2572
WIDTHS = {
    "OldTang": ([12, 9, 16, 5, 5, 18, 11], DU_TANG),
    "SongRetoldOld": ([12, 9, 15, 5, 5, 18, 11], DU_TANG),
    "SongHuangyou": ([12, 9, 16, 5, 6, 19, 10], DU_TANG),
    "SongChongning": ([12, 9.25, 16, 5.75, 6.25, 19.25, 10.5], DU_SONG),
}
PD_OLD_TANG = [93.5, 91.5, 98, 110.5, 111, 124, 120]
PD_NEW_TANG = [93.5, 91.5, 98, 110.5, 110, 124, 120]


def star_positions(year: int, names: list[str]) -> list[tuple[float, float]]:
    jd = swe.julday(year, 7, 1, 0, swe.JUL_CAL)
    out = []
    for name in names:
        value, _, flags = swe.fixstar_ut(name, jd, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)
        assert flags & swe.FLG_EQUATORIAL and flags & swe.FLG_MOSEPH
        out.append((value[0], value[1]))
    return out


def degree_widths(points: list[tuple[float, float]]) -> list[float]:
    return [(points[i+1][0] - points[i][0]) % 360 for i in range(7)]


def errors(actual: list[float], recorded: list[float], total: float) -> list[float]:
    assert len(actual) == len(recorded)
    return [a - b * 360.0/total for a, b in zip(actual, recorded)]


def mae(values: list[float]) -> float:
    return sum(abs(x) for x in values)/len(values)


def main() -> None:
    catalog = json.loads(CAT.read_text(encoding="utf-8"))["star_candidates"]
    assert len(catalog) >= 8
    assert [x["mansion"] for x in catalog[:7]] == LABELS
    with tempfile.TemporaryDirectory(prefix="tang_song_lineage21_") as temp:
        Path(temp, "sefstars.txt").write_text(
            "\n".join(x["icrs"] for x in catalog[:8])+"\n",encoding="ascii"
        )
        swe.set_ephe_path(temp)
        print("Swiss Ephemeris", swe.version, "MOSEPH; equator of date; Julian July 1")
        out={}
        for year in (723, 724, 725, 1050, 1106):
            points = star_positions(year, [x["common"] for x in catalog[:8]])
            actual_w = degree_widths(points)
            scores = {
                key:mae(errors(actual_w, records, total))
                for key,(records,total) in WIDTHS.items()
            }
            out[year] = {"positions":points,"widths":actual_w,"scores":scores}
            print("YEAR",year,"7 widths:",[round(x,4) for x in actual_w])
            print("  table-MAE:",{x:round(v,4) for x,v in scores.items()})

        for version, records in (("OldTang",PD_OLD_TANG),("NewTang",PD_NEW_TANG)):
            actual_pd = [90 - p[1] for p in out[724]["positions"][:7]]
            err = errors(actual_pd,records,DU_TANG)
            print(version,"724 polar residual:",[round(x,4) for x in err],
                  "MAE",round(mae(err),4))
            if version == "OldTang": old_err = err
            else: new_err = err
        print("heart text variant changes residual by:",
              round(new_err[4]-old_err[4],6),"modern degrees")
        assert abs((new_err[4]-old_err[4])-360/365.25)<1e-9
        assert abs(mae(old_err)-2.5356016)<0.002
        assert abs(mae(new_err)-2.6764054)<0.002
        assert abs(out[724]["scores"]["OldTang"]-0.5097)<0.002
        assert abs(out[1050]["scores"]["SongHuangyou"]-0.2546)<0.002
        assert abs(out[1106]["scores"]["SongChongning"]-0.0727)<0.002
        assert abs(out[725]["scores"]["OldTang"]-out[723]["scores"]["OldTang"]) < 0.001
        print("PASS: column-lineage control and 723/725 sensitivity are distinct.")
if __name__ == "__main__":
    main()
