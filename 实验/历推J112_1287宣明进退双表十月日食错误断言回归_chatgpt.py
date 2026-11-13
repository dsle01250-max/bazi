#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J112 independent test of the J111 result and two distinct lunar half-cycle
tables. Historical text: Goryeosa 50, 30/47; Xin Tang Shu 30a.
E1 Fraction computation, E2 printed source. E3 manuscript-level and full
ancient interpolation/rounding are NOT certified. This is a regression,
NOT an independently fitted ephemeris or a premodern actual eclipse calculation.
"""
import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
PARENT=ROOT / "历推J111_1287高丽宣明_唐八历元朓朒与十月日食负控_chatgpt.py"
spec=importlib.util.spec_from_file_location("xu_j111",str(PARENT))
j=importlib.util.module_from_spec(spec)
spec.loader.exec_module(j)

# E2 source: Goryeosa 50, "歷日 進 ... 朒積" and "歷日 退 ... 脁積".
# Zero-based array index 0 corresponds to source's 第一日 ("初").
# Entries 0..13 here only; special 第十四日 646->zero beyond the
# last day and the primary 53x rate correction are NOT implemented.
ADVANCING_NU=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RETREATING_TIAO=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
# Sources themselves give first retreating rate 益830 and next accumulation
# 脁820. Preserve the discrepancy; no silent re-normalization.
def source_moon(phase):
    first=phase<=j.LUNAR_HALF
    p=phase if first else phase-j.LUNAR_HALF
    assert p//1 < 13, "special day14 method not implemented"
    array=ADVANCING_NU if first else RETREATING_TIAO
    magnitude=j.interp(array,p)/j.TONG
    return (magnitude if first else -magnitude),("进/朒" if first else "退/朓"),p

def run():
    # J111 original actually computed Oct Nov07 with the same first-half
    # table incorrectly mirrored to the latter half. The historical
    # NOV06 assertion caused its main() to fail; this run fixes it.
    j.main()
    ctx=j.source_epoch(j.YUAN_TANG_822,(1286,12,15))
    assert ctx["winter_register"]==Q(231165,8400)
    expected={5:((1287,4,15),"壬辰"),7:((1287,6,13),"辛卯"),
              12:((1287,11,7),"戊午")}
    rows=[]
    for k,(date,ganzhi) in expected.items():
        t=ctx["mean0"]+k*j.SYNODIC
        phase=(ctx["phase0"]+k*(j.SYNODIC-j.LUNAR_ORBIT))%j.LUNAR_ORBIT
        lunar,label,phase_half=source_moon(phase)
        solar=j.solar_correction(t,ctx["winter"])
        corrected=t+solar+lunar
        old=j.predict(ctx,k)
        d=j.from_jdn(corrected//1)
        assert d==date
        assert j.gz(corrected//1)==ganzhi
        assert old["approx_julian"]==date
        assert old["ganzhi"]==ganzhi
        if k==12:
            assert label=="退/朓"
            assert Q(3,4)>corrected%1
            assert 31<float((corrected%1)*1440)<32
            assert 4<float((corrected%1-old["approx_fraction"])*1440)<5
        rows.append({"k":k,"julian":d,"ganzhi":ganzhi,
                     "moon_half":label,
                     "phase_day":float(phase),
                     "phase_within_half":float(phase_half),
                     "solar_eq_days":float(solar),
                     "lunar_eq_days":float(lunar),
                     "new_moon_day_fraction":float(corrected%1),
                     "old_J111_day_fraction":float(old["approx_fraction"]),
                     "date_unchanged":True})
    return {"test":"J112_XUANMING_J111_ASSERTION_REPAIRED_LOCAL_PASS",
        "pass_count":len(rows),
        "critical_october_source_table":"retreating half (脁) differs from advancing half (朒)",
        "october_advance_rule":"after autumn equinox only if computed fraction >=0.75; not triggered",
        "historical_eclipse":"Goryeosa 30/47 1287 tenth month 戊午朔; NASA confirms event date, not Kaesong visibility",
        "scope":"only 3 source chronicle dates; solar uses mean-qi interpolation; no 53x refined method/day14 branch",
        "remote_CI":"NOT_RUN","E3_early_print_facsimile":"NOT_CHECKED","rows":rows}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
