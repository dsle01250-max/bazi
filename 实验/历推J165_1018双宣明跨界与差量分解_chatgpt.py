#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J165 strict frozen-model sensitivity, no rerouting of historical clock.
The code reads existing J126 and J127 modules WITHOUT changing coefficients.
Ogawa 1942 p94 .743 is modern published reconstructed fraction, NOT 1018 manuscript.
Soma's 1644/1654 discrepancy is a version warning, NOT assigned as cause of gap.
"""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json

BASE=Path(__file__).resolve().parent
def load(label,filename):
    spec=importlib.util.spec_from_file_location(label, BASE/filename)
    if not spec or not spec.loader:
        raise RuntimeError("Module not available: "+filename)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
X=load("j165_xuanming_frozen","历推J126_1942小余双样与四大反事实固定模型_chatgpt.py")
FUT=load("j165_futian_frozen","历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py")

T=Q(3,4)
OGAWA=Q(743,1000)
x = X.raw_moon(1018,12)
f = FUT.futian(1018,10)
xfrac=x["fraction"]
ffrac=f["fraction"]
assert OGAWA<T<xfrac<ffrac
assert f["normal_advance_index"]==26
gap=(xfrac-OGAWA)*1440
# Recorded J126 prior result, ensure no accidental underlying parameter change.
assert abs(float(gap)-13.4074268542)<1e-7
assert gap>(T-OGAWA)*1440
assert (T-OGAWA)*1440==Q(252,25)    # 10.08min
assert (OGAWA+Q(1,2000))<T
assert (OGAWA-Q(1,2000))<T
# Only Ogawa to 3dp can mean +/- .0005d rounding = +/- 0.72 min.
assert Q(1,2000)*1440==Q(18,25)
# Re-express J126 components but do not re-fit the original 1942 manuscript.
n=X.N_822+1018-822
winter=X.winter(1018)
leap=((n%248057)*91371)%248057
mean=winter-Q(leap,X.T)+12*X.M
phase=((Q(n*3068055-leap)%(X.P*X.T))/X.T+12*(X.M-X.P))%X.P
up=phase<=X.P/2
elapsed=phase if up else phase-X.P/2
lunar_counts=X.short_moon_counts(X.ADV if up else X.RET,elapsed)
lunar_correction=lunar_counts/X.T*(1 if up else -1)
solar_correction=X.interp(X.SOLAR,((mean-winter)%X.Y)/(X.Y/24))/X.T
assert (mean+lunar_correction+solar_correction)%1==xfrac

result={
 "check":"J165_1018_TWO_XUANMING_RECONSTRUCTIONS_STRADDLE_THRESHOLD",
 "source_ogawa_1942_pdf_p94":"https://www.asj.or.jp/geppou/archive_open/1942/pdf/194208.pdf",
 "source_soma_2024":"https://www2.nao.ac.jp/~mitsurusoma/gendai4/soma.pdf",
 "fraction_ogawa":float(OGAWA),
 "fraction_j126_simplified":float(xfrac),
 "fraction_j127_reconstructed_futian":float(ffrac),
 "threshold":float(T),
 "ogawa_margin_minutes":float((OGAWA-T)*1440),
 "j126_margin_minutes":float((xfrac-T)*1440),
 "j127_margin_minutes":float((ffrac-T)*1440),
 "two_xuanming_difference_minutes":float(gap),
 "three_decimal_ogawa_half_ulp_minutes":float(Q(1,2000)*1440),
 "j126_decomposition":{
    "mean_fraction":float(mean%1),
    "solar_correction_minutes":float(solar_correction*1440),
    "lunar_correction_minutes":float(lunar_correction*1440),
    "lunar_phase_elapsed_days":float(elapsed),
    "first_half":up,
    "moon_table_simplified_14_days":True,
    "historical_original_53_lunar_method_implemented":False
 },
 "ancient_1018_original_lunar_remaining_fraction_found":False,
 "ogawa_1942_I_full_method_and_clock_basis_verified":False,
 "jokyo_original_7koku_ink_read":False,
 "soma_specific_cause_of_13_minute_gap_proven":False,
 "historical_futian_adoption_proven":False,
 "remote_ci":"NOT_RUN"
}
if __name__=="__main__":
    print(json.dumps(result,ensure_ascii=False,indent=2))
