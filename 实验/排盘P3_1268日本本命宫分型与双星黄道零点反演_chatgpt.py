#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P3: 1268 Japanese horoscope, conditional inversion of zodiac-origin offset.
Source historical signs: Mercury Leo and Venus Virgo reported by Kotyk 2018
p.71, citing Momo 1990 pp.146-147. NOT an inspected 1268 facsimile.
1268 natal-house glyph is UNKNOWN: never score an observed Moon sign.
Swiss Ephemeris Moshier = MODERN control, not historic original algorithm.
"""
import json
from math import floor
import swisseph as swe

Y,M,D=1268,8,6
LAT,LON=35.0116,135.7681
F=swe.FLG_MOSEPH
SIGNS=("白羊","金牛","双子","巨蟹","狮子","室女","天秤","天蝎","人马","摩羯","宝瓶","双鱼")
def jd_local(h,day=D):
    return swe.julday(Y,M,day,h-LON/15,swe.JUL_CAL)
def position(body,h,day=D):
    return swe.calc_ut(jd_local(h,day),body,F)[0][0]%360
def ascendant(h,lat=LAT,day=D):
    return swe.houses_ex(jd_local(h,day),lat,LON,b"P")[1][0]%360
def zodiac(x,delta=0):
    return SIGNS[floor(((x-delta)%360)/30)]
def band_for_sign(x,sign_index):
    # delta interval open-left / closed-right around offset zero.
    return x-30*(sign_index+1),x-30*sign_index
def intersection(*bands):
    return max(x[0] for x in bands),min(x[1] for x in bands)
def find_asc_taurus():
    lo,hi=21.,22.
    assert ascendant(lo)<30<ascendant(hi)
    for _ in range(42):
        m=(lo+hi)/2
        if ascendant(m)<30: lo=m
        else:hi=m
    s=round(((lo+hi)/2)*3600)
    return f"{s//3600:02d}:{s//60%60:02d}:{s%60:02d}"
def main():
    assert (int(swe.julday(1268,8,6,12,swe.JUL_CAL)),
            int(swe.julday(660,2,16,12,swe.JUL_CAL)))==(2184413,1962169)
    assert 2184413-1962169+1==222245
    rows,bands=[],[]
    for h in (21,22,23):
        moon=position(swe.MOON,h)
        mercury=position(swe.MERCURY,h)
        venus=position(swe.VENUS,h)
        asc=ascendant(h)
        assert [zodiac(mercury),zodiac(venus)]==["狮子","室女"]
        assert zodiac(moon)=="巨蟹"
        assert zodiac(asc)==("白羊" if h==21 else "金牛")
        b=intersection(band_for_sign(mercury,4),band_for_sign(venus,5))
        bands.append(b)
        rows.append({"LMT_hour":h,"asc_deg":round(asc,6),"asc_sign":zodiac(asc),
                     "moon_tropical_deg":round(moon,6),
                     "mercury_tropical_deg":round(mercury,6),
                     "venus_tropical_deg":round(venus,6),
                     "allowed_delta_open_left_closed_right_deg":[round(x,6) for x in b]})
    possible=intersection(*bands)
    assert -2.9<possible[0]<-2.8 and 8.9<possible[1]<9.0
    mid_moon=position(swe.MOON,22)
    threshold=mid_moon-90
    assert possible[0]<threshold<possible[1]
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    lahiri=swe.get_ayanamsa_ut(jd_local(22))
    sid_moon=swe.calc_ut(jd_local(22),swe.MOON,F|swe.FLG_SIDEREAL)[0][0]
    assert 13.6<lahiri<13.7 and zodiac(sid_moon)=="双子"
    assert lahiri>possible[1] # Cannot fit both old planet labels if ONE rigid shift.
    assert find_asc_taurus()=="21:48:29"
    assert zodiac(ascendant(23,lat=45))=="双子" # Latitude negative control
    adjacent={d:{"moon_deg":round(position(swe.MOON,22,d),6),
                 "moon_tropical":zodiac(position(swe.MOON,22,d)),
                 "mercury_tropical":zodiac(position(swe.MERCURY,22,d)),
                 "venus_tropical":zodiac(position(swe.VENUS,22,d))}
              for d in (5,6,7)}
    assert [adjacent[d]["moon_tropical"] for d in (5,6,7)]==["双子","巨蟹","巨蟹"]
    assert all(adjacent[d]["mercury_tropical"]=="狮子" and
               adjacent[d]["venus_tropical"]=="室女" for d in adjacent)
    result={
       "status":"E1 conditional, E3 ancient natal-house glyph NOT VERIFIED",
       "astronomy":"swisseph "+swe.version+" FLG_MOSEPH modern tropical",
       "source_referent":"Kotyk2018 p71 secondary witness to Momo1990 pp146-47",
       "date":"1268-08-06 JULIAN","jdn":2184413,
       "Futian_civil_epoch_660_02_16_inclusive_day":222245,
       "geography":"Kyoto lat35.0116N lon135.7681E assumed NOT evidenced birthplace",
       "hour_basis":"local mean solar time 21-23, NOT UTC+9",
       "observed_1268_planet_signs":{"Mercury":"狮子","Venus":"室女"},
       "observed_1268_natal_palace":"UNAVAILABLE: cannot score predictions",
       "samples":rows,
       "uniform_zodiac_origin_delta_allowed_all_hours":[round(x,6) for x in possible],
       "LMT22_delta_boundary_moon_gemini_or_cancer_deg":round(threshold,6),
       "under_allowed_delta_moon_LMT22":{
          "delta_at_or_below_threshold":"巨蟹","delta_above_threshold":"双子"},
       "modern_Lahiri":{"ayanamsa":round(lahiri,6),"moon_sid_lon":round(sid_moon,6),
                        "moon_sid_sign":"双子","cannot_fit_both_planets_with_rigid_delta":True},
       "asc_Aries_to_Taurus_LMT":find_asc_taurus(),
       "latitude_negative_control":"45N 23:00 modern ASC 双子 not 35N 金牛",
       "date_minus_plus_one_negative_control":adjacent,
       "historical_named_operator_conflict":"T2536_.79.0554b05-b16",
       "warnings":["one old chart: two labels not independent witnesses",
                   "rigid delta cannot stand for nonuniform ancient mansion tables",
                   "historic ephemeris errors and time system unknown",
                   "no original 1268 natal house glyph or blind validation"]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
