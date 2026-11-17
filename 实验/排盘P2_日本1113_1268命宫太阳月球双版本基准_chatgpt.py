#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P2: Two historical Japanese horoscopes as independent archival witnesses.
1113: natal ASC Scorpio, lunar zodiac Sagittarius, weekday Mercury (Wednesday).
1268: scholarly description says "natal sign" keyed to Moon, actual sign text
      NOT yet audited; DO NOT score a historical exact-sign match for 1268.
Source: Isahaya & Lin (2017) pp.164-165; Niu (2016) pp.544-545;
Kotyk (2018) pp.63-66; various conflicting date transcriptions.
Astronomy: modern SWISS Moshier retrospection in local mean solar time at a
HYPOTHETICAL Kyoto site; no historical ephemeris/latitude inference.
"""
import json
from math import floor
import swisseph as swe

LAT,LON=35.0116,135.7681
F=swe.FLG_MOSEPH
SIGNS=("白羊","金牛","双子","巨蟹","狮子","室女","天秤","天蝎","人马","摩羯","宝瓶","双鱼")
EPOCH_660_CIVIL_JDN=1962169    # 660-02-16 Julian: inclusive count convention
def jdn(y,m,d): return int(swe.julday(y,m,d,12,swe.JUL_CAL))
def jd_at_local_hour(y,m,d,h):
    return swe.julday(y,m,d,h-LON/15,swe.JUL_CAL)
def sky(y,m,d,h,lat=LAT):
    jd=jd_at_local_hour(y,m,d,h)
    asc=swe.houses_ex(jd,lat,LON,b"P")[1][0]%360
    moon=swe.calc_ut(jd,swe.MOON,F)[0][0]%360
    sun=swe.calc_ut(jd,swe.SUN,F)[0][0]%360
    return asc,moon,sun
def zodiac(lon): return SIGNS[floor((lon%360)/30)]
def crossing(y,m,d,lo,hi,coord,target):
    # Asc longitude is continuous in these selected windows; no 360 wrap.
    get=lambda hour: sky(y,m,d,hour)[coord]
    assert get(lo)<target<get(hi),(lo,hi,get(lo),get(hi))
    for _ in range(50):
        mid=(lo+hi)/2
        if get(mid)<target: lo=mid
        else:hi=mid
    return (lo+hi)/2
def hhmmss(hour):
    sec=round(hour*3600)
    return "%02d:%02d:%02d"%(sec//3600,sec//60%60,sec%60)
def hour_window(y,m,d,a,b):
    return [{"LMT":hhmmss(t),"asc_deg":round(sky(y,m,d,t)[0],4),
             "asc_sign":zodiac(sky(y,m,d,t)[0]),
             "moon_deg":round(sky(y,m,d,t)[1],4),
             "moon_sign":zodiac(sky(y,m,d,t)[1])}
             for t in (a,(a+b)/2,b)]
def main():
    assert [jdn(1113,1,d) for d in (14,15)]==[2127595,2127596]
    assert jdn(1268,8,6)==2184413
    assert [jdn(1113,1,d)%7 for d in (14,15)]==[1,2] # Tue / Wed, Monday=0
    assert jdn(1113,1,15)-EPOCH_660_CIVIL_JDN+1==165428
    assert jdn(1268,8,6)-EPOCH_660_CIVIL_JDN+1==222245
    # 1113 original record reports Mercury weekday and Scorpio ASC,
    # lunar Sagittarius per Kotyk/Niu; a Jan14 date conversion competes.
    jan14=hour_window(1113,1,14,1,3)
    jan15=hour_window(1113,1,15,1,3)
    assert zodiac(sky(1113,1,14,2)[1])=="天蝎"
    assert zodiac(sky(1113,1,15,2)[1])=="人马"
    assert zodiac(sky(1113,1,15,2)[0])=="天蝎"
    scorpio_end=crossing(1113,1,15,2,3,0,240)
    assert 2.75<scorpio_end<3.0
    # 1268 birth clock 21-23: candidate true asc varies within hour range;
    # candidate tropical Moon remains Cancer, original 1268 lunar sign is UNREAD.
    aug=hour_window(1268,8,6,21,23)
    assert {x["moon_sign"] for x in aug}=={"巨蟹"}
    assert {x["asc_sign"] for x in aug}=={"白羊","金牛"}
    taurus_start=crossing(1268,8,6,21,22,0,30)
    report={
      "method":"modern geocentric tropical/Moshier, LOCAL MEAN SOLAR time (not historical algorithm)",
      "swiss_version":swe.version,"place_status":"Kyoto assumed not attested birthplace",
      "place":{"lat":LAT,"lon_east":LON},
      "date_variants_1113":[
        {"Julian_date":"1113-01-14","JDN":2127595,"weekday":"Tuesday","inclusive_from_660":165427,
         "at_02_LMT":jan14[1],"text_Mercury_weekday":"mismatch","text_lunar_Sagittarius":"mismatch"},
        {"Julian_date":"1113-01-15","JDN":2127596,"weekday":"Wednesday","inclusive_from_660":165428,
         "at_02_LMT":jan15[1],"text_Mercury_weekday":"match","text_lunar_Sagittarius":"match"}
      ],
      "historical_1113_fields":{"natal_lodge":"尾宿","natal_asc_sign":"蝎虫宮/天蝎",
                                "natal_moon_sign":"本主宮人馬/人马","natal_weekday":"水曜",
                                "original_civil_date_戊申":"not yet reconciled with 1113-01-15 己酉"},
      "ascendant_1113_Jan15":{"window":jan15,"Scorpio_to_Sagittarius_LMT":hhmmss(scorpio_end)},
      "historical_1268_fields":{"natal_sign_rule":"per Kotyk 2018, keyed to Moon",
                               "exact_original_natal_sign":"NOT TRANSCRIBED",
                               "day_and_hour":"1268-08-06 Julian 21-23 LMT, hypothetical Kyoto",
                               "recorded_accumulated_days":222245},
      "1268_modern_control":{"window":aug,"Aries_to_Taurus_LMT":hhmmss(taurus_start),
                              "Moon_tropical_sign":"巨蟹",
                              "no_actual_historical_sign_match_scored":True},
      "grading":{"calendar_alignment":"E1 retrospective, records correlated within each witness",
                 "1113_ASC":"conditioned on Kyoto+clock+true tropical not E3",
                 "1268_moon_as_natal_sign":"secondary-source semantic witness; actual glyph UNTESTED",
                 "E3_blind_independent":"NOT ACHIEVED","E5_transmission":"NOT ACHIEVED"}
    }
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
