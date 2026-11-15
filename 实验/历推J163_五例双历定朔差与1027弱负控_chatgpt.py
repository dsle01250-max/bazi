#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J163: Ogawa 1942 p94 vs unchanged J127 Futian reconstitution.
6 rows = five retrospective literature-selected + one WEAK 1027 control.
No independent historical manuscript check or common local clock established.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

path=Path(__file__).resolve().parent/"历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py"
spec=importlib.util.spec_from_file_location("j163_frozen_futian",path)
if not spec or not spec.loader: raise RuntimeError("J127 module not available")
FUT=importlib.util.module_from_spec(spec)
spec.loader.exec_module(FUT)
assert FUT.run()["selected_cases_matched"]==7
T=F(3,4)

# Source: Ogawa Kiyohiko, 1942, Tenmon Geppo 35(8), p94 Table B.
# 0-index Futian lunation numbers frozen by J127/J130, no optimization.
# y, Japanese lunar-month label, k, Xuanming integer ganzhi index,
# Xuanming fractional day (Ogawa modern recalc), expected standard
# Futian advance day index.
CASES=(
 (1018,"十月",10,25,"0.743",26),
 (1026,"九月",9,39,"0.721",40),
 (1030,"正月",0,50,"0.741",51),
 (1034,"八月",8,53,"0.743",54),
 (1037,"四月",3,39,"0.682",40),
 # Ogawa Table B: 1027 'Benran' has +1; other columns unshifted.
 # Not a verified actual official Japanese civil first day!
 (1027,"八月",7,4,"0.572",4),
)
def run():
    table=[]
    for y,month,k,xidx,xfrac,fi in CASES:
        f=FUT.futian(y,k);x=F(xfrac);p=f["fraction"]
        assert f["sexagenary_index"]==xidx,(y,f["sexagenary_index"])
        assert f["normal_advance_index"]==fi,(y,fi)
        assert x<T
        if y==1027:
            assert p<T and (T-p)*1440>100
        else:
            assert p>T
        # Warning: uniform 3/4 is controlled DIAGNOSTIC only.
        # Months after spring equinox use seasonal rules in old books.
        out=dict(year=y,lunar_month=month,futian_k=k,
          ogawa_integer_index=xidx,ogawa_fraction=float(x),
          futian_reconstructed_fraction=float(p),
          ogawa_minus_threshold_minutes=float((x-T)*1440),
          futian_minus_threshold_minutes=float((p-T)*1440),
          unnormalized_fraction_difference_minutes=float((p-x)*1440),
          futian_standard_advance_index=f["normal_advance_index"],
          status="WEAK_HISTORICAL_BENRAN_NEGATIVE" if y==1027
            else "RETROSPECTIVE_SELECTED_PUBLISHED")
        table.append(out)
    # Only a sensitivity experiment, NOT a source-based Japanese local time correction.
    seven_koku=F(7,100)
    assert seven_koku*1440==F("100.8")
    assert FUT.futian(1018,10)["fraction"]-seven_koku>T
    assert F("0.743")+seven_koku>T
    assert FUT.futian(1037,3)["fraction"]-seven_koku<T
    assert FUT.futian(1027,7)["fraction"]+seven_koku<T
    return dict(check="J163_FROZEN_TWO_MODEL_FIVE_PLUS_WEAK_ONE_NEGATIVE",
      modeled_selected_cases=5,weak_contra_case=1,
      source_ogawa_1942="https://www.asj.or.jp/geppou/archive_open/1942/pdf/194208.pdf p94 screenshot",
      source_futian="J127 frozen model / Takesako 223, contemporary reconstruction not old table",
      uniform_threshold_is_not_universal_historical_rule=True,
      local_time_epoch_normalization_done=False,
      seven_koku_is_only_hypothetical_stress_not_historical_correction=True,
      exact_ancient_futian_original_lunar_table_found=False,
      actual_administrative_use_in_1018_proven=False,
      Japan_Kiryaku_137_0185_ancient_page_directly_read=False,
      remote_CI="NOT_RUN",cases=table)
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
