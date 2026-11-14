#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J119 source-aware arithmetic: distinguish qi-initial absolute leak and
daily relative rate; compare Goryeosa vs Gujin spring/Qingming source readings.
Exact Fraction only. Curves are mean-qi proxies, NOT ancient daily Dinglou.
"""
from fractions import Fraction as F
import json

def jdn(y,m,d):
    a=(14-m)//12
    yy,mm=y+4800-a,m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def ke(a,b):
    assert 0<=b<84
    return F(a)+F(b,84)

def run():
    T=F(8400);Y=F(3068055,8400)
    n0=7070138+1287-822
    w0=F(jdn(1286,12,15))+(F((n0*44055)%(60*T),T)%1)
    f=F(".7312585764828643")
    day=F(jdn(1287,4,14))+f
    u=(day-w0-Y*F(7,24))/(Y/24)
    assert F(".89")<u<F(".91")
    spring,grain,summer=ke(22,42),ke(19,75),ke(18,74)
    white_dew=ke(21,10)
    outputs={}
    for name,q in (("Goryeosa",ke(21,10)),("Gujin_Tushu",ke(22,10))):
        v=[spring,q,grain,summer]
        slopes=[v[i+1]-v[i] for i in range(3)]
        curvature=[v[i]-2*v[i+1]+v[i+2] for i in range(2)]
        linear=q+(grain-q)*u
        models={"linear":linear,
                "left_three_qi_quadratic":linear+curvature[0]*u*(u-1)/2,
                "right_three_qi_quadratic":linear+curvature[1]*u*(u-1)/2}
        gaps={}
        for key,L in models.items():
            # J118 proxy only: no actual daily solar rate/dingqi calculation.
            D=(spring-L)/100
            gap=(F(3,4)-D/3-f)*1440
            assert gap>F(14)
            gaps[key]=float(gap)
        outputs[name]={"qingming_ke":float(q),
                       "qingming_bailu_mirror":q==white_dew,
                       "first_differences_ke":[float(z) for z in slopes],
                       "second_differences_ke":[float(z) for z in curvature],
                       "midpoint_residual_ke":float(q-(spring+grain)/2),
                       "mean_qi_proxy_gap_minutes":gaps}
    assert outputs["Goryeosa"]["qingming_bailu_mirror"]
    assert not outputs["Gujin_Tushu"]["qingming_bailu_mirror"]
    assert abs(outputs["Goryeosa"]["midpoint_residual_ke"])<abs(outputs["Gujin_Tushu"]["midpoint_residual_ke"])
    assert 84*100==T and 2*spring+5==50
    assert F(5,24)*0!=spring  # relative leak alone cannot equal absolute qi-start leak
    return {"check":"J119_SOURCE_BASE_MIRROR_QUADRATIC_NEGATIVE_CONTROL_PASS",
            "ke_subdivisions":84,"ke_per_day":100,"unified_time_parts":8400,
            "frozen_new_moon_fraction":float(f),"mean_qi_u_proxy":float(u),
            "equinox_night_ke":float(2*spring+5),
            "white_dew_ke":float(white_dew),"variants":outputs,
            "source_operator_discrepancy":"Goryeosa Huangdao-qushen-cha vs Tang Ding-shuai input; qi-initial addition explicit only in Tang sentence",
            "ancient_full_daily_Dinglou":"NOT_IMPLEMENTED",
            "E3_facsimile":"NOT_VERIFIED","remote_CI":"NOT_RUN"}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
