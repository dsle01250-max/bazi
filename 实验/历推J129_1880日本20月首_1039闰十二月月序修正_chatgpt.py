#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J129: compare frozen J126/J127 with 20 Japan historical calendar starts.
Historical dates: W. Bramsen, Japanese Chronological Tables (Tokyo, 1880).
All 20 Western dates here are JULIAN, not proleptic Gregorian.
One external leap-month control: Japanese Choryaku 3 (1039) leap month 12,
which increases BOTH frozen lunation indices by one for early 1040.
The original J128 k-bridge remains unchanged and is explicitly corrected
for the specified historical calendar leap; never silently fit a shift
using outcome dates. This is retrospective E1/E2 validation, NOT E3 blind.
"""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as F

BASE=Path(__file__).resolve().parent

def load(module_name, filename):
    spec=importlib.util.spec_from_file_location(module_name, BASE/filename)
    if spec is None or spec.loader is None:
        raise RuntimeError(filename)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

# Read-only import. Does NOT change or monkeypatch earlier modules.
J128=load("frozen_j128", "历推J128_双历元月序对齐_20月分歧盲控_chatgpt.py")
X=J128.X
FUT=J128.FUT

HISTORICAL_JULIAN={
    950: ((950,1,21),(950,2,20)),
    968: ((968,2,2),(968,3,2)),
    986: ((986,2,12),(986,3,13)),
    1004: ((1004,1,25),(1004,2,23)),
    1022: ((1022,2,4),(1022,3,6)),
    1040: ((1040,2,15),(1040,3,16)),
    1058: ((1058,1,27),(1058,2,26)),
    1076: ((1076,2,8),(1076,3,8)),
    1094: ((1094,1,19),(1094,2,18)),
    1112: ((1112,1,31),(1112,2,29))
}
YEARS=tuple(range(950,1113,18))
assert tuple(HISTORICAL_JULIAN)==YEARS

# Independent cited calendar evidence, not a correction selected by model fit:
# Japanese Choryaku 3 / 1039 has intercalary 12th month.
# As J128's module indices start from a different winter/year position,
# J128 xuan(k+2)/fut(k) hits the PREVIOUS lunation in 1040.
# Do NOT mechanically generalize this single audited year to later years.
LEAP_INDEX_CORRECTION={1040:1}

def test_calendar_data_only():
    lengths={}
    for year,(first,second) in HISTORICAL_JULIAN.items():
        span=X.jul_jdn(*second)-X.jul_jdn(*first)
        assert span in (29,30), (year,span)
        lengths[year]=span
    assert lengths=={950:30,968:29,986:29,1004:29,1022:30,
                     1040:30,1058:30,1076:29,1094:30,1112:29}
    assert X.jul_date(X.jul_jdn(1112,2,29))==(1112,2,29)
    return lengths

def model_one(year,month_zero_based):
    delta=LEAP_INDEX_CORRECTION.get(year,0)
    k_xuan=month_zero_based+2+delta
    k_fut=month_zero_based+delta
    x=X.raw_moon(year,k_xuan)
    x_advance=int(x["fraction"]>=F(3,4))
    x_jdn=x["jd"]+x_advance
    x_idx=(x_jdn-X.JIAZI_MOD)%60
    f=FUT.futian(year,k_fut)
    f_idx=f["normal_advance_index"]
    jump=(f_idx-x_idx)%60
    # Same lunation after externally grounded leap index alignment.
    assert jump in (0,1,59), (year,month_zero_based,jump)
    fut_offset={0:0,1:1,59:-1}[jump]
    return {
        "xuan_index":k_xuan, "futian_index":k_fut,
        "xuan_jdn":x_jdn, "futian_jdn":x_jdn+fut_offset,
        "xuan_julian":X.jul_date(x_jdn),
        "futian_julian":X.jul_date(x_jdn+fut_offset),
        "xuan_fraction":float(x["fraction"]),
        "futian_fraction":float(f["fraction"]),
        "futian_minus_xuan_days":fut_offset,
    }

def run():
    lengths=test_calendar_data_only()
    old=J128.run()
    assert old["count"]==20 and old["model_disagreements"]==2
    assert old["historical_validation_all_20"]=="NOT_DONE"
    # A non-negotiable regression for the ERRONEOUS fixed k bridge:
    assert X.jul_date(X.raw_moon(1040,2)["jd"])==(1040,1,17)
    assert X.jul_date(X.raw_moon(1040,3)["jd"])==(1040,2,15)
    rows=[]
    for year in YEARS:
        for k,actual in enumerate(HISTORICAL_JULIAN[year]):
            v=model_one(year,k)
            target=X.jul_jdn(*actual)
            v.update(year=year, lunar_month=k+1, historical_julian=actual,
                     historical_month_first_jdn=target,
                     xuan_residual_days=v["xuan_jdn"]-target,
                     futian_residual_days=v["futian_jdn"]-target)
            rows.append(v)
    assert len(rows)==20
    # These expected counts are a deterministic regression against the frozen
    # published models and the cited 1880 table, not a claim of blind success.
    assert sum(r["xuan_residual_days"]==0 for r in rows)==20
    assert sum(r["futian_residual_days"]==0 for r in rows)==18
    splits=[(r["year"],r["lunar_month"],r["futian_residual_days"])
            for r in rows if r["futian_residual_days"]!=0]
    assert splits==[(986,2,1),(1094,1,1)]
    assert [(r["year"],r["xuan_index"],r["futian_index"]) for r in rows
            if r["year"]==1040]==[(1040,3,1),(1040,4,2)]
    return {
      "check":"J129_1880_JAPAN_20_HISTORIC_MONTHS_WITH_1039_LEAP12",
      "calendar":"JULIAN, before 1582; do not silently read Gregorian",
      "reference":"W. Bramsen 1880 Japanese Chronological Tables, original scans",
      "historical_record_type":"19th-century compiled civil-calendar table; not medieval original",
      "calendar_month_lengths":lengths,
      "leap_source":"Japanese Choryaku 3 (1039) intercalary month 12",
      "leap_index_correction":LEAP_INDEX_CORRECTION,
      "historical_count":len(rows),
      "xuanming_historical_match":20,
      "futian_historical_match":18,
      "distinctive_futian_plus_one_months":splits,
      "evidence":"E1 exact fractional arithmetic + E2 scanned 1880 calendar compilation",
      "remote_CI":"NOT_EXECUTED",
      "original_ancient_document":"NOT_VERIFIED",
      "NAOJ_direct_20_calendar_correction_flags":"NOT_VERIFIED",
      "independent_E3_prespecified_blind_trial":"NOT_DONE",
      "1240_Futian_eclipse_error_minutes_from_J127_source":154.656,
      "1039_official_judgment":"Xuanming used in cited Japanese dispute; not universal",
      "historical_calendar_adoption_or_genealogy":"NOT_INFERRED",
      "rows":rows
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
