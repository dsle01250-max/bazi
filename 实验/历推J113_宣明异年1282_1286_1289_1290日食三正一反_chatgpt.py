#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J113 cross-year holdout of J112 fixed Tang Xuānming approximate algorithm.
E1 old rational epoch + Goryeosa lunar two-half tables, independent dates 1282,
1286, 1289, 1290 E2 Goryeosa annal and NASA historical eclipses.
Three correct, one FAIL (1290 Sep 05 historical vs Sep 06 predicted).
No month-date fit; not a strict preregistered blind cohort (chronicles used
to choose the samples), nor exact Tang clerkly rules, E3 facsimile outstanding.
"""
from pathlib import Path
from fractions import Fraction as Q
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
PARENT=ROOT/"历推J112_1287宣明进退双表十月日食错误断言回归_chatgpt.py"
spec=importlib.util.spec_from_file_location("j112_xuanming",str(PARENT))
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
j=mod.j

def extended_context(year):
    # Freeze absolute winter anchor to J111's independent 1286-12-15
    # season and the Tang-822=7070138 epoch. Never fit winter to an eclipse.
    fixed=j.source_epoch(j.YUAN_TANG_822,(1286,12,15))
    winter=fixed["winter"]+(year-1287)*j.SUN_YEAR
    N=j.YUAN_TANG_822+(year-822)
    winter_reg=Q((N*j.TONGYU)%j.XIUNZHOU,j.TONG)
    assert winter%1==winter_reg%1
    runraw=((N%j.CHAPMOON)*j.CHAPRUN)%j.CHAPMOON
    run=Q(runraw,j.TONG)
    phase0=(Q(N*j.SUI-runraw)%(j.LUNAR_ORBIT*j.TONG))/j.TONG
    return {"year":year,"N":N,"winter":winter,
            "mean0":winter-run,"phase0":phase0}

def estimate(ctx,k):
    mean=ctx["mean0"]+k*j.SYNODIC
    ph=(ctx["phase0"]+k*(j.SYNODIC-j.LUNAR_ORBIT))%j.LUNAR_ORBIT
    lunar,half,inside=mod.source_moon(ph)
    solar=j.solar_correction(mean,ctx["winter"])
    true=mean+solar+lunar
    return {"year":ctx["year"],"k":k,
            "julian_date":j.from_jdn(true//1),
            "ganzhi":j.gz(true//1),"fraction":float(true%1),
            "mean_julian":j.from_jdn(mean//1),
            "mean_fraction":float(mean%1),
            "lunar_phase":float(ph),"lunar_half":half,
            "lunar_correction":float(lunar),
            "solar_correction":float(solar),
            "day14_special_not_used":bool(inside//1<13),
            "night_midnight_margin_minutes":float((true%1)*1440)}

def main():
    # Historical anchor values were located independently of the J112
    # parameters. Model tested without any fit, yet sample selection was
    # retrospective, thus not a formal blinded experiment.
    trials=[
      (1282,8,(1282,8,5),"戊午","Goryeosa 29/47 8th year lunar 7th; NASA HYBRID"),
      (1286,6,(1286,5,25),"丁卯","Goryeosa 30/47 12th year lunar 5th; NASA PARTIAL"),
      (1289,4,(1289,3,23),"庚辰","Goryeosa 30/47 15th year lunar 3rd; NASA TOTAL"),
      (1290,9,(1290,9,5),"辛未","Goryeosa 30/47 16th year lunar 8th; NASA ANNULAR")
    ]
    tested=[]
    for year,k,historical,stem,source in trials:
        x=estimate(extended_context(year),k)
        offset=j.julian_jdn(*x["julian_date"])-j.julian_jdn(*historical)
        ok=(x["julian_date"]==historical and x["ganzhi"]==stem)
        x.update({"historical_julian":historical,"historical_ganzhi":stem,
                  "historical_source":source,"date_offset_days":offset,
                  "pass":ok})
        tested.append(x)
        assert x["day14_special_not_used"]
    assert [x["pass"] for x in tested]==[True,True,True,False]
    assert [x["date_offset_days"] for x in tested]==[0,0,0,1]
    assert tested[-1]["julian_date"]==(1290,9,6)
    assert tested[-1]["ganzhi"]=="壬申"
    assert tested[0]["fraction"]>0.75  # ordinary advancement candidate
    assert 385.9<tested[-1]["night_midnight_margin_minutes"]<386.1  # J114 correction: actual 385.9997725
    print(json.dumps({
       "test":"J113_FROZEN_TANG_XUANMING_CROSS_YEAR_3_PASS_1_FAIL",
       "sources":"Goryeosa historical annals and NASA event dates; no local-visibility claim",
       "year_anchor":"J111 1287 winter fixed and extended by mean Xuānming year",
       "not_preregistered":"retrospectively chosen four historical eclipse months, no refit",
       "historical_calendar":"Julian (NASA pre-1582); not Gregorian",
       "progress_rules":"D=historical dusk-dawn small remainder difference, candidate thresholds Goryeo .75-D/3 vs Tang .75-D/5; D not yet computed",
       "1282_eclipse_veto":"possible exception to advancement; actual local eclipse visibility not established",
       "1290_fail":"model Sep06, annal and NASA event Sep05; advance-new-moon alone cannot shift backwards",
       "uncertainties":"source moon interpolation, 53x refined rule, day14 special branch, solar fixed vs corrected qi, historical 朔进 prohibition",
       "remote_CI":"NOT_RUN","E3_facsimile":"NOT_CHECKED","results":tested
    },ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
