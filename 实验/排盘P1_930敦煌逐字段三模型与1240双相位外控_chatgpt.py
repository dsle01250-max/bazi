#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P1: historical field-level comparison for Dunhuang P.Ch.4071.
pyswisseph >= 2.10.3; FLG_MOSEPH; no JPL ephemeris data.
HISTORICAL TEXT/ALGORITHMIC INFERENCE/MODERN SKY are disjoint registers.
This is retrospective testing, not a pre-registered blind validation.
"""
import json
from math import floor
import swisseph as swe

LON,LAT=94.66,40.14
S=swe.FLG_MOSEPH
STEM="甲乙丙丁戊己庚辛壬癸"
ZHI="子丑寅卯辰巳午未申酉戌亥"
SIGNS=("白羊","金牛","双子","巨蟹","狮子","室女","天秤","天蝎","人马","摩羯","宝瓶","双鱼")
BODIES=(("太阳",swe.SUN,6),("月亮",swe.MOON,5),
        ("水星",swe.MERCURY,5),("金星",swe.VENUS,6),
        ("火星",swe.MARS,5),("木星",swe.JUPITER,10),
        ("土星",swe.SATURN,9))
def JDN(y,m,d): return floor(swe.julday(y,m,d,12,swe.JUL_CAL))
def GZ(i): return STEM[i%10]+ZHI[i%12]
def JD_UT(hour):
    # 930-10-03 Julian, using HYPOTHETICAL Dunhuang LOCAL MEAN solar time.
    return swe.julday(930,10,3,hour-LON/15,swe.JUL_CAL)
def sky(hour,lat=LAT):
    jd=JD_UT(hour)
    v={n:swe.calc_ut(jd,p,S)[0][0]%360 for n,p,_ in BODIES}
    asc=swe.houses_ex(jd,lat,LON,b"P")[1][0]%360
    return v,asc
def sign(deg): return SIGNS[floor((deg%360)/30)]
def wuxu_month(year_stem,month):
    # 五虎遁: 庚(6) -> 正月戊寅; months begin at 寅.
    first=((year_stem%5)*2+2)%10
    return STEM[(first+month-1)%10]+ZHI[(month+1)%12]
def wushu_hour(day_stem,hour_branch):
    # 五鼠遁: 己(5) -> 子时甲; advancing one step per 时支.
    n=ZHI.index(hour_branch)
    return STEM[((day_stem%5)*2+n)%10]+ZHI[n]
def crossing(f,bound,lo,hi):
    assert f(lo)<bound<f(hi)
    for _ in range(45):
        x=(lo+hi)/2
        if f(x)<bound:lo=x
        else:hi=x
    return (lo+hi)/2
def hms(h):
    s=round(h*3600)
    return "%02d:%02d:%02d"%(s//3600,s//60%60,s%60)
def audit():
    a,b=JDN(930,10,3),JDN(1240,11,1)
    assert (a,b)==(2061016,2174273)
    # 1240 independent written date: 丙午 index 42, 木曜 Thursday index 3.
    # No 930-based absolute-cycle phase is fitted.
    assert GZ(42+a-b)=="己巳"
    assert (a%7,b%7)==(6,3) # Sunday / Thursday (Mon=0)
    assert wuxu_month(6,9)=="丙戌"
    assert wuxu_month(6,8)=="乙酉"
    assert wushu_hour(5,"申")=="壬申"
    assert wushu_hour(5,"辰")=="戊辰"
    p,asc=sky(16)
    seven={n:floor(p[n]/30)==historic for n,planet,historic in BODIES}
    assert (sum(seven.values()),seven["月亮"])==(6,False)
    assert abs(p["太阳"]-194.716194)<0.02
    assert abs(p["月亮"]-295.215085)<0.02
    assert abs(asc-337.223666)<0.02
    asc_threshold=crossing(lambda h:sky(h)[1],210,7,8)
    sun_threshold=crossing(lambda h:sky(h)[0]["太阳"],195,16,24)
    assert hms(asc_threshold)=="07:26:24"
    assert hms(sun_threshold)=="22:49:38"
    assert all(sign(sky(15+i/60)[1])!="天蝎" for i in range(121))
    assert any(sign(sky(7+i/60)[1])=="天蝎" for i in range(121))
    assert all(sky(h)[0]["太阳"]<195 for h in (7,8,9,15,16,17))
    elong=(p["月亮"]-p["太阳"])%360
    assert (floor(elong/12)+1,elong<180)==(9,True)
    windows={key:[{"LMT":hms(h),"asc":round(sky(h)[1],6),"sign":sign(sky(h)[1])}
            for h in hours] for key,hours in (("辰",(7,8,9)),("申",(15,16,17)))}
    out={
      "test":"P1 retrospective field-level, not blind E3",
      "software":swe.version,"date_calendar":"Julian","site":"assumed Dunhuang",
      "latitude":LAT,"longitude":LON,"clock":"local mean solar time, NOT modern UTC+8",
      "jdn":{"930":a,"1240":b,"delta":b-a},
      "cross_witness":{
        "1240_text":"丙午 木曜",
        "930_predicted_from_1240":"己巳 日曜",
        "930_text":"己巳 房日兔",
        "note":"房日兔 has a 28-animal Sun label correlated with weekday; not 2 independent checks"},
      "month_models":{
        "text":"丙戌","ninth_lunar_month_plus_five_tiger":wuxu_month(6,9),
        "modern_true_solar_jie":wuxu_month(6,8),
        "historical_pingqi_switch":"unknown"},
      "hour_models":{"literal_申":wushu_hour(5,"申"),"emend_辰":wushu_hour(5,"辰")},
      "asc_windows":windows,"scorpio_chen_after_LMT":hms(asc_threshold),
      "shen_asc_scorpio":False,
      "modern_195deg_jie_LMT":hms(sun_threshold),
      "sun_at_shen16":round(p["太阳"],6),
      "moon":{
        "true_tropical_deg":round(p["月亮"],6),
        "true_sign":sign(p["月亮"]), "textual_翼_sign":"室女",
        "different_duty_lodge":"房",
        "elongation_deg":round(elong,6),"modern_geometric_tithi":9,
        "dark_fortnight_claim_requires_separate_explanation":True},
      "seven_planets_sign_only":{"matched":6,"total":7,"per_field":seven},
      "competing_ming_models":{
        "ASC_申":"No Scorpio, conditional on assumed site/clock",
        "ASC_辰":"Scorpio after 07:26:24 but 申/申时酉前 must be explained",
        "DUTY_LODGE":"房日兔 -> 氐房/天蝎: internally consistent, circular within this manuscript"},
      "limits":["not an original 10th-century full calculator",
                "not exact zodiac-degree fitting",
                "no historical source page facsimile inspected this run",
                "no independent blinded natal horoscope holdout",
                "modern astronomy cannot replace ancient 平气/宿度 tables"]
    }
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return out
if __name__=="__main__":
    audit()
