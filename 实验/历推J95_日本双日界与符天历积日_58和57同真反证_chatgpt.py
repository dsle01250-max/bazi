#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J95: two date registers in Japanese Sukuyodo documents.
Requires pip install pyswisseph==2.10.3.2.
Julian calendar all medieval dates, modern 2000-01-01 Gregorian civil anchor
戊午 zero-based sexagenary index54. Traditional around 03h day boundary is
a hypothesis supported by Kobayashi2002, not yet read from original charts.
"""
import json
import swisseph as swe
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
FLAGS=swe.FLG_MOSEPH
def jdn(y,m,d):
    return int(swe.julday(y,m,d,12,swe.JUL_CAL))
ANCHOR=int(swe.julday(2000,1,1,12,swe.GREG_CAL))
def gz(j):
    i=(j-ANCHOR+54)%60
    return {"index0":i,"label":STEMS[i%10]+BRANCHES[i%12]}
def birth_day_label(civil_jdn,hour,traditional_change_hour):
    return civil_jdn-int(hour<traditional_change_hour)
def zodiac_longitude(y,m,d,body=swe.MEAN_APOG):
    jd=swe.julday(y,m,d,12,swe.JUL_CAL)
    v,flags=swe.calc_ut(jd,body,FLAGS)
    assert flags&FLAGS
    return v[0]%360
def d360(a,b):return (a-b+180)%360-180
def true_rainwater_660():
    a=swe.julday(660,2,15,12,swe.JUL_CAL)
    b=a+2
    for _ in range(55):
        x=(a+b)/2
        lon,fl=swe.calc_ut(x,swe.SUN,FLAGS)
        assert fl&FLAGS
        if lon[0]<330:a=x
        else:b=x
    y,m,d,h=swe.revjul((a+b)/2,swe.JUL_CAL)
    return {"julian_date":(y,m,d),"UT_hour":round(h,6)}
def run():
    old1113=jdn(1113,1,14)
    civil1113=jdn(1113,1,15)
    civil1268=jdn(1268,8,6)
    assert (old1113,civil1113,civil1268)==(2127595,2127596,2184413)
    assert gz(old1113)["label"]=="戊申"
    assert gz(civil1113)["label"]=="己酉"
    assert gz(civil1268)["label"]=="丙午"
    assert (civil1268-old1113)%60==58
    assert (civil1268-civil1113)%60==57
    assert 222245-165428==56817
    assert (civil1113-165428)==(civil1268-222245)==1962168
    assert old1113-165428==1962167
    # Half-open clock times approximate 丑 [1,3), 亥 [21,23).
    boundaries={}
    for cutoff in (0,1,2,3,5,6,12,18,21,22,23):
        a=gz(birth_day_label(civil1113,2,cutoff))["label"]
        b=gz(birth_day_label(civil1268,22,cutoff))["label"]
        boundaries[cutoff]={"1113":a,"1268":b,
            "matches_both":a=="戊申" and b=="丙午"}
    assert boundaries[0]["matches_both"] is False
    assert boundaries[3]["matches_both"] is True
    assert boundaries[6]["matches_both"] is True
    assert boundaries[12]["matches_both"] is True
    assert boundaries[23]["matches_both"] is False
    # Entire two-hour birth windows stay on one traditional day at 03h.
    for h in (1,2,2.999):
        assert gz(birth_day_label(civil1113,h,3))["label"]=="戊申"
    for h in (21,22,22.999):
        assert gz(birth_day_label(civil1268,h,3))["label"]=="丙午"
    post=zodiac_longitude(1268,8,6)
    ancient_motion=(30.3-181.16)%360
    sensitivities={}
    for day in (14,15):
        before=zodiac_longitude(1113,1,day)
        modern=(post-before)%360
        sensitivities[str(day)]={"mean_apse_1113":round(before,8),
            "mean_apse_1268":round(post,8),
            "modern_delta":round(modern,8),
            "ancient_Ketu_delta":round(ancient_motion,8),
            "ancient_minus_modern":round(d360(ancient_motion,modern),8)}
    assert abs(sensitivities["15"]["ancient_minus_modern"]+0.80330261)<1e-7
    assert abs(sensitivities["14"]["ancient_minus_modern"]+0.91409426)<1e-7
    return {"status":"LOCAL_E1_PASS","Swiss_version":swe.version,
      "old_japanese_day_and_day_stem":{"1113":{ "JDN":old1113,"gz":gz(old1113)},
         "1268":{"JDN":civil1268,"gz":gz(civil1268)},
         "difference_days":civil1268-old1113,"mod60":(civil1268-old1113)%60},
      "modern_civil_dates":{"1113":{"JDN":civil1113,"gz":gz(civil1113)},
         "1268":{"JDN":civil1268,"gz":gz(civil1268)},
         "difference_days":civil1268-civil1113,
         "mod60":(civil1268-civil1113)%60},
      "original_accumulations":{"first":165428,"second":222245,
         "difference":222245-165428,"mod60":(222245-165428)%60},
      "civil_date_minus_accumulation_JDN_epoch":1962168,
      "implied_epoch_Julian_civil_date":"660-02-15",
      "old_day_label_minus_first_accumulation_epoch":1962167,
      "mean_jie_not_identified_from_these_counts":True,
      "modern_true_solar_330_660":true_rainwater_660(),
      "birthday_local_hour_examples":{"Tenei_1113":2,"Bunei_1268":22},
      "day_change_hour_controls":boundaries,
      "independent_historical_candidate":"Heian 丑末-to-寅初 ≈03:00, Kobayashi2002",
      "apogee_155yr_one_day_sensitivity":sensitivities,
      "strict_limits":["two samples do not uniquely identify cutoff 03 versus sunrise",
         "sexagenary ancient labels are E2 transcriptions not original E3 autopsy",
         "Yano day integer is calendar NOON label not natal UT fractional JD",
         "shared epoch JDN arithmetic does not prove historical means for Futianli",
         "657 Jiu-zhi and 660 Futian-li epochs must not be conflated",
         "traditional date labels are not shifts in actual instant astronomy",
         "E4/E5 and remote GitHub CI remain OPEN"]}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
