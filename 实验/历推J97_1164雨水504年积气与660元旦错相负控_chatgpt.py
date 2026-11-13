#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J97 historical mean-solar 気積 vs inclusive ordinary-day 積日.
Stdlib is required. Optional pyswisseph 2.10.03 repeats historical true
solar 330° crossings (Moshier, geocentric tropical longitude); never use
those true solar crossings as ancient documented 平氣 by default.
"""
from math import floor
import json

ST="甲乙丙丁戊己庚辛壬癸"
BR="子丑寅卯辰巳午未申酉戌亥"
def jdn_jul(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083
def rev_jdn_jul(J):
    c=J+32082; d=(4*c+3)//1461; e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10, m+3-12*(m//10), e-(153*m+2)//5+1)
def jdn_greg(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045
def gz(J):
    k=(J-jdn_greg(2000,1,1)+54)%60
    return ST[k%10]+BR[k%12],k
def true_rainwater(y):
    try: import swisseph as swe
    except ImportError: return None
    a=swe.julday(y,2,10,0,swe.JUL_CAL)
    b=swe.julday(y,2,25,0,swe.JUL_CAL)
    for _ in range(55):
        m=(a+b)/2
        v,fl=swe.calc_ut(m,swe.SUN,swe.FLG_MOSEPH)
        assert fl&swe.FLG_MOSEPH
        if v[0]<330: a=m
        else: b=m
    jd=(a+b)/2
    yr,mo,d,utc=swe.revjul(jd,swe.JUL_CAL)
    assert (yr,mo)==(y,2)
    return {"JD":jd,"julian_date":[yr,mo,d],"hour_UT":utc}
def run():
    new_year_epoch=jdn_jul(660,2,16)
    rain_epoch=jdn_jul(660,2,18)
    assert new_year_epoch==1962169 and rain_epoch==1962171
    assert rain_epoch-new_year_epoch==2
    # 1164: directly transcribed "氣積分18408348分", 100分/day.
    elapsed_years=504
    total_fen=18408348
    mean_year=total_fen/(100*elapsed_years)
    assert mean_year==365.245
    total_days=total_fen/100
    assert total_days==184083.48
    ancient_elapsed=floor(total_days)
    assert ancient_elapsed==184083
    target=rain_epoch+ancient_elapsed
    assert target==2146254 and rev_jdn_jul(target)==(1164,2,15)
    assert gz(target)==("丁未",43)
    # Inclusive counting from 660 lunar first day gives three-larger index.
    inclusive_from_newyear=target-new_year_epoch+1
    assert inclusive_from_newyear==184086
    assert inclusive_from_newyear-ancient_elapsed==3
    assert 3==(rain_epoch-new_year_epoch)+1
    wrong_newyear_application=new_year_epoch+ancient_elapsed-1
    assert rev_jdn_jul(wrong_newyear_application)==(1164,2,12)
    assert gz(wrong_newyear_application)==("甲辰",40)
    # Rebase 1240 date incorrectly to 660 rainwater (inclusive) -> -2.
    j_1240=jdn_jul(1240,11,1)
    assert j_1240==2174273
    assert j_1240-new_year_epoch+1==212105
    assert j_1240-rain_epoch+1==212103
    assert 504*365.25-total_days>2.5
    data={"status":"LOCAL_E1_PASS","solar_epoch_jdn":rain_epoch,
          "lunar_first_jdn":new_year_epoch,"year_count":elapsed_years,
          "fen":total_fen,"ancient_fen_per_day":100,
          "annual_mean_days":mean_year,"solar_total_days":total_days,
          "solar_whole_days":ancient_elapsed,
          "1164_rainwater_document_jdn":target,
          "1164_document_day_gz":gz(target)[0],
          "same_date_inclusive_day_count":inclusive_from_newyear,
          "same_date_index_difference":3,
          "bad_shared_register_jdn":wrong_newyear_application,
          "bad_shared_register_gz":gz(wrong_newyear_application)[0],
          "bad_1240_epoch_count":212103}
    x=true_rainwater(660)
    y=true_rainwater(1164)
    if x is not None and y is not None:
        actual=y["JD"]-x["JD"]
        assert abs(actual-184082.272739)<0.00001
        data["swiss_ephemeris_2_10_03_moshier"]={"660":x,"1164":y,
          "true_solar_504year_diff_days":actual,
          "ancient_rate_minus_true_diff_days":total_days-actual,
          "observed_true_solar_1164_day_gz":gz(jdn_jul(1164,2,12))[0]}
        assert data["swiss_ephemeris_2_10_03_moshier"]["observed_true_solar_1164_day_gz"]=="甲辰"
    return data

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
