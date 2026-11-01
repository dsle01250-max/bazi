#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""东七宿：宋崇宁1106年宿度是否与候选历史距星真实赤经差吻合？

Run:
  python 实验/东七宿_1106历元_真实恒星赤经差_宋崇宁宿度反证_20261101_chatgpt.py

Dependencies: Python 3, pyswisseph 2.10.x. No network at execution time.

Source: ../数据/东七宿_唐宋距星身份_现代恒星候选与原文出处_20261101_chatgpt.json
        ../数据/唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json

The eight ICRS fixed-star rows come from the factual catalog
Swiss Ephemeris sefstars.txt (2018, mivion/swisseph GitHub mirror),
including proper motion, radial velocity and parallax; only eight records
are temporarily materialized to avoid a large external download.
For the 8th record 斗宿(φ Sgr) is a *candidate* and the paper 西望梵天
also has ψ Sgr in a star table. Preserve this unresolved source conflict.

The simulated historical instant is July 1, 1106 in the **Julian calendar**.
This choice is only a reference epoch close to Song Chongning 1106, not an
exact historical measurement date. Historic du is 365.2572 du / full circle;
modern 360° angle comparison requires multiplying by 360/365.2572.

East seven widths depend on 8 successive distance stars:
角→亢, 亢→氐, 氐→房, 房→心, 心→尾, 尾→箕, 箕→斗.
The script validates the modern candidate IDs through consecutive RA
differences; it also checks independent 'polar distance' records but does
NOT equate two separate Song source surveys or extrapolate Tang notes
to year 724 without flagging unknown historical observation epochs.
"""
from __future__ import annotations

import json
import math
import tempfile
from pathlib import Path

import swisseph as swe

ROOT=Path(__file__).resolve().parents[1]
CAT=ROOT/"数据"/"东七宿_唐宋距星身份_现代恒星候选与原文出处_20261101_chatgpt.json"
HIST=ROOT/"数据"/"唐宋二十八宿宿度_原始转录与来源_20261101_chatgpt.json"
FLAG=swe.FLG_MOSEPH|swe.FLG_EQUATORIAL
LABELS=["角","亢","氐","房","心","尾","箕"]
EPOCHS=(724,960,1106,1280,2000,2026)


def absolute_angular_difference(a:float,b:float)->float:
    return (b-a)%360


def position_at_year(year:int, stars:list[dict])->list[tuple[float,float]]:
    # Fixed date in Julian calendar; precession follows date, not epoch J2000.
    jd=swe.julday(year,7,1,0,swe.JUL_CAL)
    result=[]
    for s in stars:
        values,name,flags=swe.fixstar_ut(s["common"],jd,FLAG)
        assert flags&swe.FLG_EQUATORIAL
        assert flags&swe.FLG_MOSEPH
        assert s["bayer"] in name, (s["bayer"],name)
        result.append((values[0],values[1]))
    return result


def compare_year(year:int,stars:list[dict],hist_du:list[float],du_total:float)->dict:
    pairs=position_at_year(year,stars)
    angular=[absolute_angular_difference(pairs[i][0],pairs[i+1][0])
             for i in range(7)]
    expected=[x*360.0/du_total for x in hist_du]
    residual=[x-y for x,y in zip(angular,expected)]
    return dict(
       year=year,positions=pairs,angular=angular,expected=expected,
       residual=residual,MAE=sum(abs(v) for v in residual)/7,
       max_abs=max(abs(v) for v in residual))


def main():
    cat=json.loads(CAT.read_text(encoding="utf-8"))
    hist=json.loads(HIST.read_text(encoding="utf-8"))
    stars=cat["star_candidates"]
    assert len(stars)==8
    assert [x["mansion"] for x in stars[:7]]==LABELS
    song=hist["tables"]["song_chongning_equatorial"]
    total=float(song["circle_total_historical_du"])
    vals=[float(song["widths_historical_du"][x]) for x in LABELS]
    assert vals==[12,9.25,16,5.75,6.25,19.25,10.5]

    # Swiss Ephemeris requires the fixed-star catalog at ephemeris path.
    # Only this run's 8 source-defined factual records are written.
    with tempfile.TemporaryDirectory(prefix="sefixed_east7_") as temp:
        p=Path(temp)/"sefstars.txt"
        p.write_text("\n".join(s["icrs"] for s in stars)+"\n",encoding="ascii")
        swe.set_ephe_path(temp)

        print("Swiss Ephemeris",swe.version,"MOSEPH, equatorial of date.")
        print("Sung Chongning historical circle:",total,"du -> 360 modern degrees")
        all_results={}
        for year in EPOCHS:
            r=compare_year(year,stars,vals,total)
            all_results[year]=r
            print("YEAR",year,"MAE:",round(r["MAE"],5),
                  "maxAbs:",round(r["max_abs"],5))
            if year in (1106,2026):
                for i,lab in enumerate(LABELS):
                    print(lab,stars[i]["bayer"],"->",stars[i+1]["bayer"],
                          "hist",round(r["expected"][i],4),
                          "astro",round(r["angular"][i],4),
                          "delta",round(r["residual"][i],4))
        r=all_results[1106]
        assert abs(r["MAE"]-.073)<.002,r["MAE"]
        assert r["max_abs"]<.19,r["max_abs"]
        assert all_results[2026]["MAE"]>.60
        assert all_results[724]["MAE"]>.20

        print("\nSEPARATE SONG TWO DYNASTIES POLAR-DISTANCE CHECK:")
        for i,lab in enumerate(LABELS):
            if stars[i]["song_polar_du"] is None:continue
            measured=90-r["positions"][i][1]
            histpd=float(stars[i]["song_polar_du"])*360/total
            print(lab,"modern1106_polar_deg",round(measured,4),
                  "recorded_song_polar_deg",round(histpd,4),
                  "difference",round(measured-histpd,4))
        print("These polar distances come from a separate text layer"
              " and cannot be silently treated as Chongning-era simultaneous observations.")

        # Strong negative control: the Tang texts mix older and newer sources.
        # The quoted ancient (Tang compilation) 亢去极80 du cannot be
        # assigned to this same κ Vir at Tang year724.
        tang_Kang_record=80.0*360/365.25
        tang_Kang_724=90-all_results[724]["positions"][1][1]
        delta_tang=tang_Kang_724-tang_Kang_record
        print("\nTANG 亢: original polar 80du ->",round(tang_Kang_record,3),
              "modern candidate at724 ->",round(tang_Kang_724,3),
              "difference ->",round(delta_tang,3))
        assert abs(delta_tang)>10
        print("Do NOT automatically label the Tang text as a 724 instrument measurement;"
              " investigate text version, original date, identifier, and reference system.")
    print("PASS: source-anchored star identities, ephemeris run,")
    print("      epoch sensitivity, independent polar-distance negative control.")


if __name__=="__main__":
    main()
