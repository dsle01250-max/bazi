#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J105 absolute-date and 1287 boundary test.
Imports historical Qitai model from sibling J104 script.
No external networks; optional pyswisseph independently checks astronomy.
"""
from math import floor
from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json

path=Path(__file__).with_name("历推J104_1272波斯月朔中气15年闰月双模型冻结复算_chatgpt.py")
spec=importlib.util.spec_from_file_location("j104",path)
assert spec is not None and spec.loader is not None
j104=importlib.util.module_from_spec(spec)
spec.loader.exec_module(j104)

def jdn_jul(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jul_from_jdn(j):
    c=j+32082; d=(4*c+3)//1461; e=c-(1461*d)//4; m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

def day_number(j):
    return (j-2451545+54)%60+1 # Gregorian 2000-01-01 is 戊午

def locate_solar_lichun(y):
    src=j104.source_year(y)
    expected=floor(src["lichun"])+1
    possibilities=[jdn_jul(y,1,d) for d in range(18,32)]
    possibilities += [jdn_jul(y,2,d) for d in range(1,11)]
    found=[j for j in possibilities if day_number(j)==expected]
    assert len(found)==1, (y,expected,found)
    return found[0]-expected,found[0],src

def optional_moshier():
    try: import swisseph as swe
    except ImportError:return {"installed":False}
    def longitude_error(jd,kind,target):
        sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
        moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
        pos=sun if kind=="sun" else (moon-sun)%360
        return (pos-target+180)%360-180
    def solve(y,m,d,kind,target,span):
        a=swe.julday(y,m,d,0,swe.JUL_CAL);b=a+span
        assert longitude_error(a,kind,target)<0<longitude_error(b,kind,target)
        for _ in range(52):
            z=(a+b)/2
            if longitude_error(z,kind,target)>0:b=z
            else:a=z
        return swe.revjul((a+b)/2,swe.JUL_CAL)
    lichun=solve(1273,1,15,"sun",315,23)
    moon=solve(1273,1,20,"moon",0,2)
    equinox=solve(1287,3,8,"sun",0,20)
    assert lichun[:3]==(1273,1,27)
    assert moon[:3]==(1273,1,20)
    assert equinox[:3]==(1287,3,13)
    return {"installed":True,"version":swe.version,
            "1273_solar_315_UT_Julian":lichun,
            "1273_true_lunar_conjunction_UT_Julian":moon,
            "1287_solar_0_UT_Julian":equinox}

def main():
    base73,lichun73,s73=locate_solar_lichun(1273)
    base87,lichun87,s87=locate_solar_lichun(1287)
    assert (base73,lichun73)==(2185990,2186049)
    assert (base87,lichun87)==(2191150,2191163)
    assert jul_from_jdn(base73+s73["months"][0]["civil"])==(1273,1,21)
    assert jul_from_jdn(base73+s73["months"][6]["civil"])==(1273,7,16)
    ordinal87=[x["civil"] for x in s87["months"][:4]]
    assert ordinal87==[0,29,59,88]
    absolute87=[jul_from_jdn(base87+n) for n in ordinal87]
    assert absolute87==[(1287,1,16),(1287,2,14),(1287,3,16),(1287,4,14)]
    term3=s87["terms"][3][2]
    conjunction2=s87["months"][2]["true"]
    assert term3==Q(5802425,100000)
    assert conjunction2==Q(581042,10000)
    delta=conjunction2-term3
    assert delta==Q(1599,20000)
    assert s87["terms"][3][1]==s87["months"][2]["civil"]==59
    assert j104.leap_by_instant(1287)==[2]
    assert j104.leap_by_civil(1287)==[1]
    assert jdn_jul(632,6,16)==1952063
    yaz_years={633,638,642,646,650,654}
    k_AD={y+631 for y in yaz_years}
    q_leap={y for y in range(1264,1289) if j104.leap_by_civil(y)}
    assert k_AD=={1264,1269,1273,1277,1281,1285}
    assert q_leap=={1265,1268,1270,1273,1276,1278,1281,1284,1287}
    assert k_AD & q_leap=={1273,1281}
    shifted={str(i):sum(y+i in q_leap for y in k_AD) for i in (-2,-1,0,1,2)}
    assert max(shifted.values())==3
    yaz633=jul_from_jdn(1952063+632*365)
    yaz642=jul_from_jdn(1952063+641*365)
    assert yaz633==(1264,1,10) and yaz642==(1273,1,7)
    return {"status":"LOCAL_E1_PASS",
            "1273_lichun_julian":(1273,1,28),"1273_lichun_jdn":lichun73,
            "1273_first_lunar_month_julian":(1273,1,21),"1273_first_jdn":2186042,
            "1287_lichun_julian":(1287,1,29),"1287_lichun_jdn":lichun87,
            "1287_month_starts":absolute87,
            "1287_qitai_springterm_relative_days":float(term3),
            "1287_qitai_newmoon_relative_days":float(conjunction2),
            "1287_gap_days":float(delta),"1287_gap_hours":float(delta*24),
            "1287_springterm_and_newmoon_same_civil_day":True,
            "1287_oldA_leap_after_month":j104.leap_by_instant(1287),
            "1287_newB_leap_after_month":j104.leap_by_civil(1287),
            "official_Yuan_not_proven_using_oldA":True,
            "Yaz_633_first_julian_date":yaz633,
            "Yaz_642_first_julian_date":yaz642,
            "section11_k_years_AD_approx":sorted(k_AD),
            "Qitai_13month_years_AD":sorted(q_leap),
            "overlap":sorted(k_AD & q_leap),
            "test_global_year_shifts":shifted,
            "k_label_has_unresolved_year_binding":True,
            "modern_physics_independent_check":optional_moshier(),
            "historic_original_manuscripts_not_independently_verified":True}
if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
