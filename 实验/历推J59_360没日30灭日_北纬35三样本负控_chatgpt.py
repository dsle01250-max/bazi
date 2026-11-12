#!/usr/bin/env python3
# coding: utf-8
"""J59: ideal sphere day lengths + omitted/doubled FORMAL units (NOT historical absolute ephemerides)."""
import json
from math import sin, cos, tan, asin, acos, atan, degrees, radians, pi, sqrt
YEAR=3068055/8400
MONTH=248057/8400
EPS=23.56
SAMPLES=[("spring_equ_3",93,50),("mangzhong_13",178,60),("daxue_13",358,40)]
def hundred_koku(formal_day,lat,h0=0):
    lam=radians((270+formal_day-1)%360)
    dec=asin(sin(radians(EPS))*sin(lam))
    ph=radians(lat);h=radians(h0)
    x=(sin(h)-sin(ph)*sin(dec))/(cos(ph)*cos(dec))
    return 100/pi*acos(max(-1.0,min(1.0,x)))
def rmse(lat):
    return sqrt(sum((hundred_koku(d,lat)-k)**2 for _,d,k in SAMPLES)/len(SAMPLES))
def inferred_latitude(frac):
    return degrees(atan(-cos(pi*frac)/tan(radians(EPS))))
def synthetic_controls():
    # NOT actual Japanese dated omissions: hypothetical omission at day index 3,
    # and nominal month double count at day index 4.
    physical=list(range(7));solar=[];moon=[];s=m=0
    for i in physical:
        s += int(i!=3); m += 2 if i==4 else 1
        solar.append(s);moon.append(m)
    assert solar==[1,2,3,3,4,5,6]
    assert moon==[1,2,3,4,6,7,8]
    return {"actual_day_indices":physical,"formal_360_season_counts":solar,
            "formal_30_lunar_segments":moon,"weekday_mod7":physical}
def main():
    assert abs((60/100)-(18/30))<1e-12
    assert 12*(4+1/6)==50
    assert abs(rmse(35)-0.21279572197220742)<1e-8
    assert rmse(20)>4 and rmse(55)>9
    assert 35.2<inferred_latitude(.6)<35.5
    assert 48<inferred_latitude(2/3)<50
    assert abs(YEAR/(YEAR-360)-69.64147088866163)<1e-7
    assert abs(MONTH/(30-MONTH)-62.910727872178484)<1e-7
    sensitivity=hundred_koku(178,35,-.833)-hundred_koku(178,35,0)
    assert .6<sensitivity<.7
    result={"status":"E1_IDEAL_SPHERE_NOT_ANCIENT_EPHEMERIS",
        "source":"NAOJ 2019 historical calendar Table2/3 screenshot P7 P8",
        "assumptions":{"obliquity_deg":EPS,"h0":0,"solar_year_formal_days":360},
        "samples":[{"label":s,"formal_day":d,"reported":old,
                    "pred_20":round(hundred_koku(d,20),3),
                    "pred_35":round(hundred_koku(d,35),3),
                    "pred_55":round(hundred_koku(d,55),3)}for s,d,old in SAMPLES],
        "RMSE_100koku":{str(lat):round(rmse(lat),6)for lat in [20,35,55]},
        "three_to_two_endpoint_lat_deg":round(inferred_latitude(.6),6),
        "two_to_one_wrong_endpoint_lat_deg":round(inferred_latitude(2/3),6),
        "negative_horizon_sensitivity_100koku":round(sensitivity,6),
        "year_days":YEAR,"month_days":MONTH,
        "mean_real_days_per_omitted_formal_season_day":YEAR/(YEAR-360),
        "mean_real_days_per_double_formal_lunar_segment":MONTH/(30-MONTH),
        "synthetic_date_layer_control":synthetic_controls(),
        "limits":["No historical dates of omission/doubling computed",
                  "No 1007 red lunar mansion ink verified",
                  "No Song 1044 omen/Aries border tested",
                  "Mean lunar thirty segments do NOT imply the true astronomical Indian tithi"]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
