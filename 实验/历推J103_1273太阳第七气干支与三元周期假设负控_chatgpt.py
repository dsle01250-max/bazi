#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J103 calendar source function-typing / sexagenary-year register controls.
Source: Isahaya, SCIAMVS 14 (2013), pp.191–203, especially p.192,195,203.
E1 tests scholar-translated historical sample without new free parameters.
This is NOT a new full-year Qitai/Hijri manuscript leap-month blind test.
"""
import math
import json
from fractions import Fraction as Q

QITAI_EPOCH=1264
QITAI_YEAR=Q(3652436,10000)   # physical calendrical mean solar year DAYS
EPOCH_LICHUN=Q(117660,10000)  # historical register DAYS mod60
SUI_YU=Q(52436,10000)        # physical year minus 360 DAYS
SOLAR_EQUATION_AXIS=364      # computational argument subdivisions, not DAYS
HISTORICAL_COSMIC_1180=88639656
HISTORICAL_COSMIC_1203=88639679

def sun_correction_in_funks(n):
    n%=SOLAR_EQUATION_AXIS
    if n<182:
        x=Q(2,9)*n*(182-n)
        return x.numerator//x.denominator
    x=Q(2,9)*(n-182)*(364-n)
    return -(x.numerator//x.denominator)

def numbered_sexagenary_day(noninteger_elapsed):
    rest=noninteger_elapsed%60
    assert rest.denominator!=1  # examples not exactly day boundary
    return int(rest)+1

def main():
    assert all((1984-y)%60==0 for y in (604,784,1264))
    assert 784-604==180
    assert 1264-784==480 and (1264-784)%180==120
    assert 1264-604==660 and (1264-604)%180==120
    assert math.lcm(180,28)==1260
    assert HISTORICAL_COSMIC_1203-HISTORICAL_COSMIC_1180==1203-1180==23

    t=1273-QITAI_EPOCH
    assert t==9 # 10th year counting first year inclusively
    lichun=(EPOCH_LICHUN+SUI_YU*t)%60
    quarter=QITAI_YEAR/4
    seventh=(lichun+quarter)%60
    bad_quarter=Q(SOLAR_EQUATION_AXIS,4)
    wrong=(lichun+bad_quarter)%60
    assert lichun==Q(589584,10000)
    assert quarter==Q(913109,10000)
    assert seventh==Q(302693,10000)
    assert wrong==Q(299584,10000)
    assert numbered_sexagenary_day(lichun)==59  # 壬戌
    assert numbered_sexagenary_day(seventh)==31 # 甲午
    assert numbered_sexagenary_day(wrong)==30   # 癸巳
    assert quarter-bad_quarter==Q(3109,10000)

    assert sun_correction_in_funks(91)==1840
    assert sun_correction_in_funks(273)==-1840
    assert all(sun_correction_in_funks(n+182)==-sun_correction_in_funks(n) for n in range(364))
    futian_old_degree_max=Q(91*(182-91),3300)
    modern_degree=float(futian_old_degree_max*360/QITAI_YEAR)
    assert 2.47<modern_degree<2.48
    assert futian_old_degree_max!=Q(1840,10000) # incompatible output types
    return {
        "test":"E1_PASS",
        "year_甲子_604_784_1264":True,
        "784_to_1264_mod180":(1264-784)%180,
        "grand_period_lcm_180_28":math.lcm(180,28),
        "金1180_to_Qitai1203_cosmic_year_difference":23,
        "Qitai_1273_T":t,
        "1273_lichun_elapsed_day_fraction":float(lichun),
        "1273_lichun_sexagenary_index_1based":59,
        "correct_quarter_year_days":float(quarter),
        "correct_7th_solar_term_mod60":float(seventh),
        "correct_7th_term_ordinal_day":31,
        "incorrect_364_argument_as_annual_days_quarter":float(bad_quarter),
        "incorrect_7th_term_mod60":float(wrong),
        "incorrect_7th_term_ordinal_day":30,
        "quarter_confusion_error_days":float(quarter-bad_quarter),
        "Qitai_solar_equation_quarter_extreme_funks":sun_correction_in_funks(91),
        "Qitai_halfcycle_antisymmetry_all364":True,
        "Fu_tian_same_integer_kernel_max_old_degree":float(futian_old_degree_max),
        "Fu_tian_max_modern_degree_converted":modern_degree,
        "original_Qitai_203_claim_2point24_modern_degree_not_independently_derived":True,
        "historical_third_year_intercalary_full_ephemeris_not_claimed":True,
        "no_direct_784_to_1264_same_180cycle_superior_epoch_proven":True
    }

if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
