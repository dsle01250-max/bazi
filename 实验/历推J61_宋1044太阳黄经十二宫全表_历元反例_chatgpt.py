#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J61: Song 1044 conditional solar ingresses vs one rigid 30-degree zodiac offset.
Standard library only. Historical Song mansion boundaries NOT assumed equal.
Meeus short Sun apparent longitude with NASA 500-1600 DeltaT; no ancient E3.
"""
import json
from math import sin, radians, sqrt
from fractions import Fraction

F=10590;YEAR=3867940
NAMES="雨水 春分 谷雨 小满 夏至 大暑 处暑 秋分 霜降 小雪 冬至 大寒".split()
CUSP=[330,0,30,60,90,120,150,180,210,240,270,300]
DELAYS=[1,3,5,5,6,3,4,8,10,8,4,1]

def julian_jd(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083-0.5

def julian_date(jd):
    j=int(jd+0.5);b=j+1524;c=int((b-122.1)/365.25)
    d=int(365.25*c);e=int((b-d)/30.6001)
    day=b-d-int(30.6001*e);month=e-1 if e<14 else e-13
    year=c-4716 if month>2 else c-4715
    return {"year":year,"month":month,"day":day,"utc_hours":24*((jd+0.5)-j)}

def delta_t_days(jd_ut):
    y=julian_date(jd_ut)["year"];u=(y-1000)/100
    return (1574.2-556.01*u+71.23472*u*u+0.319781*u**3-0.8503463*u**4
            -0.005050998*u**5+0.0083572073*u**6)/86400

def sun_tropical_apparent(jd_ut):
    t=(jd_ut+delta_t_days(jd_ut)-2451545)/36525
    L=280.46646+t*(36000.76983+0.0003032*t)
    M=357.52911+t*(35999.05029-0.0001537*t)
    C=(1.914602-t*(0.004817+0.000014*t))*sin(radians(M))
    C+=(0.019993-0.000101*t)*sin(radians(2*M))+0.000289*sin(radians(3*M))
    return (L+C-0.00569-0.00478*sin(radians(125.04-1934.136*t)))%360

def wrap(x):
    return ((x+180)%360)-180

def true_equinox_jd():
    lo=julian_jd(1044,3,14);hi=lo+4
    for _ in range(45):
        mid=(lo+hi)/2
        if wrap(sun_tropical_apparent(mid))>0:hi=mid
        else:lo=mid
    return (lo+hi)/2

def run():
    assert Fraction(YEAR,24)==15*F+2314+Fraction(6,36)
    assert 2*(2314+Fraction(6,36))==4628+Fraction(12,36)
    assert 2*(5314+Fraction(6,36))!=4628+Fraction(12,36)
    assert (15*F+5314+Fraction(6,36))*24-YEAR==72000
    equinox=true_equinox_jd()
    assert julian_jd(1044,3,14)<equinox<julian_jd(1044,3,15)
    kaifeng_qi_utc=julian_jd(1044,3,17)+3825/F-114.3/360
    assert 2.3<kaifeng_qi_utc-equinox<2.6
    two_qi=YEAR/F/24
    offsets=[];rows=[]
    for i,name in enumerate(NAMES):
        qi=kaifeng_qi_utc+(4+2*i-6)*two_qi
        ingress=qi+DELAYS[i]
        lam=sun_tropical_apparent(ingress)
        offset=wrap(lam-CUSP[i])
        offsets.append(offset)
        rows.append({"term":name,"mean_qi_index":4+2*i,"post_qi_days":DELAYS[i],
                     "tropical_solar_longitude_deg":round(lam,5),
                     "hypothesis_equal_30deg_cusp":CUSP[i],
                     "implied_rigid_offset_deg":round(offset,5)})
    mean=sum(offsets)/12;rmse=sqrt(sum((v-mean)**2 for v in offsets)/12)
    assert round(offsets[1],2)==5.32
    assert 2.1<min(offsets)<2.4 and 8.7<max(offsets)<9
    assert max(offsets)-min(offsets)>6.5
    assert 1.9<rmse<2.3
    assert max(v-1.05 for v in offsets)>min(v+1.05 for v in offsets)
    year_by_only_spring=1044-offsets[1]/(50.29/3600)
    assert 655<year_by_only_spring<670
    result={"status":"E1_CONDITIONAL_1044_TEST_NOT_HISTORICAL_CHART_E3",
       "true_spring_equinox_1044_julian_UTC":julian_date(equinox),
       "J60_song_mean_qi_date_1044_UTC_assuming_kaifeng":julian_date(kaifeng_qi_utc),
       "days_between_true_equ_and_old_qi":round(kaifeng_qi_utc-equinox,6),
       "zodiac_spring_only_offset":round(offsets[1],5),
       "spring_only_hypothetical_alignment_year":round(year_by_only_spring,1),
       "twelve_signs":rows,
       "fixed_rigid_30deg_zodiac_hypothesis":{"best_shift":round(mean,5),
             "RMSE":round(rmse,5),"min":round(min(offsets),5),
             "max":round(max(offsets),5),"range":round(max(offsets)-min(offsets),5),
             "single_shift_exists_with_each_calendar_date_pm_1d":False},
       "qice_check":{"derived":"15d 2314 units seconds6","printed":"15d 5314 units seconds6",
                     "two_qi_zhongying":"4628 units seconds12","printed_year_surplus_units":72000},
       "warnings":["Absolute Song civil date and time anchors conditional on J60 reconstruction",
          "Kaifeng assumed 114.3E local mean time; day counting may be inclusive",
          "Tested H is 12 equal modern tropical 30 degree cusps + a single offset",
          "Chinese historical 12 stellar divisions may differ from H",
          "657/660 and spring-only inferred ~663 is an unsupported epoch coincidence",
          "Not independently inspected Yuan 1346 Songshi manuscript or actual 1044 original Sun chart",
          "No remote GitHub Actions CI run; NASA ΔT only approximate"]}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    run()
