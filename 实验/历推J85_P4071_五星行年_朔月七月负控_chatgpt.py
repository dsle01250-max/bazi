#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J85 P.4071 next-year ephemeris hypothesis; pip install pyswisseph==2.10.3.2
All dates are Julian and UTC. Lunar month windows are independently frozen from
new moon / principal-term lookup; true new-moon residuals are checked here,
but this standalone file does NOT implement the entire leap-month ledger.
E1 planetary zodiac tests are NOT ancient Fang-lodge / house autopsy (E3).
"""
import json
import swisseph as swe

def jd(y,m,d,h=0):
    return swe.julday(y,m,d,h,swe.JUL_CAL)

def lon(t,obj):
    coords,flags=swe.calc_ut(t,obj,swe.FLG_MOSEPH)
    assert flags&swe.FLG_MOSEPH
    return coords[0]

def phase(t):
    return (lon(t,swe.MOON)-lon(t,swe.SUN)+180)%360-180

def conjunction_around(date):
    mid=jd(*date); a,b=mid-2,mid+2
    assert phase(a)<0<phase(b), (date,phase(a),phase(b))
    for _ in range(45):
        c=(a+b)/2
        if phase(c)>0:b=c
        else:a=c
    return (a+b)/2-mid

def in_sign(a,b,obj,s):
    t=jd(*a)+.5; stop=jd(*b); n=hits=0
    while t+n<stop:
        hits += s<=lon(t+n,obj)<s+30
        n+=1
    return [hits,n]

CASES=[
 ("969/970 火星 九十月 人马",swe.MARS,240,(969,10,14),(969,12,12),(970,10,3),(970,12,1)),
 ("979/980 木星 全年 金牛",swe.JUPITER,30,(979,1,1),(980,1,1),(980,1,1),(981,1,1)),
 ("982/983 金星 三月 双鱼",swe.VENUS,330,(982,3,28),(982,4,26),(983,3,17),(983,4,16)),
 ("984/985 火星 四月 金牛",swe.MARS,30,(984,5,3),(984,6,2),(985,4,22),(985,5,22)),
 ("987/988 火星 七月 天蝎",swe.MARS,210,(987,7,28),(987,8,27),(988,8,15),(988,9,13))
]
STARTS=[(969,10,14),(970,10,3),(982,3,28),(983,3,17),
        (984,5,3),(985,4,22),(987,7,28),(988,8,15)]

def report():
    rows=[dict(test=name,source_year=in_sign(a,b,obj,s),
               plus_one_year=in_sign(c,d,obj,s))
          for name,obj,s,a,b,c,d in CASES]
    assert [(x["plus_one_year"][0]>x["source_year"][0]) for x in rows]==[True,True,True,False,False]
    checks={"Saturn_984_Scorpio":in_sign((984,1,1),(985,1,1),swe.SATURN,210),
            "Mars_987_Julian_Aug20_deg":round(lon(jd(987,8,20,12),swe.MARS),4),
            "Mars_988_Julian_Aug20_deg":round(lon(jd(988,8,20,12),swe.MARS),4)}
    assert checks["Saturn_984_Scorpio"]==[366,366]
    assert 210<checks["Mars_987_Julian_Aug20_deg"]<240
    assert 90<checks["Mars_988_Julian_Aug20_deg"]<150
    return {"ephemeris":swe.version,"planet_longitude":"Moshier, geocentric tropical-of-date",
            "calendar":"Julian, UTC","rows":rows,"no_shift_controls":checks,
            "true_new_moon_offsets_from_midnight_UT_days":
               {str(x):round(conjunction_around(x),3) for x in STARTS},
            "cautions":["month windows fixed with independent leap-month ledger, not derived in this script",
               "sign is not ancient 28-lodge Fang or unverified chart house",
               "E1 computed; E2 modern scholarship; E3 manuscript original glyph unread",
               "remote GitHub CI not run"]}
if __name__=="__main__":
    print(json.dumps(report(),ensure_ascii=False,indent=2))
