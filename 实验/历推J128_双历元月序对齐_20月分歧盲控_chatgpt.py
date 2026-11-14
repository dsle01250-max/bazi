#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J128: FIXED 20-month comparability/discriminability audit.
Read-only imports of frozen J126 Xuanming and J127 Futian.
This is not a complete NAOJ historical calendar validation / E3 blind trial.
Japanese lunisolar months 1 and 2 each year; do not infer a shared k=0.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

BASE=Path(__file__).resolve().parent
def load(name, filename):
    spec=importlib.util.spec_from_file_location(name, BASE/filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(filename)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

X=load("frozen_j126", "历推J126_1942小余双样与四大反事实固定模型_chatgpt.py")
FUT=load("frozen_j127", "历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py")
YEARS=tuple(range(950,1113,18))  # 950,968,...,1112, 10 years
MONTH_INDICES=(0,1)  # lunar 正月/二月 only, avoid leap-month reindexing
SAMPLE=tuple((year,k) for year in YEARS for k in MONTH_INDICES)
assert len(SAMPLE)==20
# Two historical lookups made AFTER the preselected calculator comparison;
# source levels must remain "secondary transcribed calendar", not originals.
HIST_JAPAN={
    (986,1): {"date_julian": (986,3,13), "ganzhi":"己亥",
        "source":"https://reki.gozaaru.com/wareki/寛和/2/2"},
    (1094,0): {"date_julian": (1094,1,19), "ganzhi":"癸酉",
        "source":"https://reki.gozaaru.com/wareki/嘉保"},
}

def run():
    assert FUT.run()["selected_cases_matched"]==7
    rows=[]
    for year,k in SAMPLE:
        x=X.raw_moon(year,k+2)  # J126 starts at preceding winter, J127 at January.
        advance=x["fraction"]>=F(3,4)
        xday=(int(x["jd"])-X.JIAZI_MOD+int(advance))%60
        xdate=X.jul_date(int(x["jd"])+int(advance))
        f=FUT.futian(year,k)
        fday=f["normal_advance_index"]
        delta=(fday-xday)%60
        # A 60-day alias must never be mistaken for the same lunation.
        assert delta in (0,1,59), (year,k,delta)
        fdate=X.jul_date(int(x["jd"])+int(advance)+(1 if delta==1 else -1 if delta==59 else 0))
        record={"year":year,"lunar_month":k+1,"xuanming_index":k+2,
            "futian_index":k, "xuanming_day_index":xday,
            "futian_day_index":fday, "xuanming_date_julian":xdate,
            "futian_date_julian":fdate, "xuanming_fraction":float(x["fraction"]),
            "futian_fraction":float(f["fraction"]),
            "different":fday!=xday, "historical_japan":HIST_JAPAN.get((year,k))}
        rows.append(record)
    disagree=[r for r in rows if r["different"]]
    assert [(r["year"],r["lunar_month"]) for r in disagree]==[(986,2),(1094,1)]
    assert [r["xuanming_date_julian"] for r in disagree]==[(986,3,13),(1094,1,19)]
    assert [r["futian_date_julian"] for r in disagree]==[(986,3,14),(1094,1,20)]
    assert all(tuple(r["historical_japan"]["date_julian"])==r["xuanming_date_julian"] for r in disagree)
    return {"study":"J128_FROZEN_20_MONTH_MODEL_DISCRIMINATION",
        "assumptions":"20 prechosen monthly indices; k_xuanming=k_futian+2 validated for this window only",
        "years":YEARS, "months_per_year":MONTH_INDICES,
        "count":len(rows), "model_agreements":len(rows)-len(disagree),
        "model_disagreements":len(disagree), "discrimination_rate":len(disagree)/len(rows),
        "historically_checked_discriminating_cases":2,
        "historical_matches_xuanming":2, "historical_matches_futian":0,
        "historical_validation_all_20":"NOT_DONE",
        "historic_sources":"modern reconstructed/transcribed, not original documents",
        "evidence_level":"E1 model math + E2 secondary historical concordances; NOT E3/E5",
        "negative_control":"1039 official Xuanming choice and 1240 Futian eclipse failure retained from J127",
        "limitations":["J126 is a simplified Xuanming solar/lunar model, not full ancient 53-day long method",
            "J127 Futian lunar table is a modern reconstruction from other model and 1164 calibration",
            "J128 lunar month offset not proven for leap/other centuries",
            "Do not equate identical lunar month start with historical adoption or diffusion"],
        "rows":rows}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
