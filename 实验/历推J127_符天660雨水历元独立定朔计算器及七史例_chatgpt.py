#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J127: standalone second calendrical computation module:
Takesako Shinobu's *reconstructed* Futian lunar calendar from 660 rainwater.
Implement solar rate table 2 and lunar rate table 4 (2016 study).
This is NOT the independently preserved original lunar table: the study
constructed it from Hsuan-ming lunar coefficients using 1164 data.
Inputs/outputs are sexagenary day index 0..59 + fractional day,
not civil Julian dates. Source paper: kotenmon.com/dld/papers/223.pdf.
E1 exact Fractions; E2 published historical-algorithm reconstruction.
"""
from fractions import Fraction as F
import json

DAY=F(10000)
YEAR=F(3652450,10000)
SYN=F(295306,10000)
ANOM=F(275544,10000)
RAINWATER_RESPONSE=F(398535,10000)
LEAP_RESPONSE=F(-8257,10000)
ROTATION_RESPONSE=F(32568,10000)
QI_NAMES=("冬至","小寒","大寒","立春","雨水","啓蟄","春分","清明",
"穀雨","立夏","小満","芒種","夏至","小暑","大暑","立秋",
"処暑","白露","秋分","寒露","霜降","立冬","小雪","大雪")
QI_LENGTHS=tuple(map(F,(
"14.47498","14.58134","14.72230","14.86326","15.00422","15.14518",
"15.28614","15.42710","15.56806","15.70902","15.84998","15.99094",
"15.99094","15.84998","15.70902","15.56806","15.42710","15.28614",
"15.14518","15.00422","14.86326","14.72230","14.58134","14.47498")))
SOLAR_BASE=(0,552,1012,1377,1647,1816,1884,1846,1700,1443,1071,583,
0,-583,-1071,-1443,-1700,-1846,-1884,-1816,-1647,-1377,-1012,-552)
SOLAR_RATE=tuple(map(F,(
"41.1898","34.6778","27.8659","21.3693","14.4098","7.6362",".7599",
"-6.1850","-13.1674","-20.3678","-28.1446","-33.8140","-39.1274",
"-34.1334","-27.0538","-19.8191","-12.7417","-5.7637","1.3119",
"8.0273","15.0604","21.6292","28.4680","35.0556")))
SOLAR_STEP=tuple(map(F,(
"-.4534","-.4610","-.4480","-.4622","-.4493","-.4493","-.4544",
"-.4545","-.4586","-.4505","-.3561","-.3561",".3561",".4505",
".4586",".4545",".4544",".4544",".4493",".4622",".4480",".4610",
".4534",".4534")))
# Table4: at lunar day i (1-indexed), cumulative 1/10000d and daily rate.
# Day7/14/21/28 have deliberately separately sourced split intervals.
LUNAR=(
(0,-1019),(-1019,-890),(-1909,-734),(-2643,-569),(-3212,-404),
(-3616,-239),(-3855,-65),(-3912,101),(-3811,276),(-3535,449),
(-3086,615),(-2471,770),(-1701,908),(-793,793),(234,984),
(1218,853),(2071,702),(2773,539),(3312,370),(3682,201),
(3883,39),(3913,-141),(3772,-314),(3458,-486),(2972,-655),
(2317,-811),(1506,-943),(563,-563))
BOUND=[F(0)]
for q in QI_LENGTHS:
    BOUND.append(BOUND[-1]+q)
assert BOUND[-1]-YEAR==F("0.00004")  # 24 published 5-decimal rounded segments

def origin_registers(year):
    n=year-660
    total=n*YEAR
    rain=(total+RAINWATER_RESPONSE)%60
    leap=total%SYN
    jan_mean=(rain-leap+LEAP_RESPONSE)%60
    jan_rotation=((total-leap)%ANOM+ROTATION_RESPONSE)%ANOM
    previous_winter=(rain-YEAR/6)%60
    return dict(year=year, n=n, total=total, rain=rain, leap=leap,
                jan_mean=jan_mean, jan_rotation=jan_rotation,
                previous_winter=previous_winter)

def solar_units(days_after_previous_winter):
    t=days_after_previous_winter%YEAR
    i=next(i for i in range(24) if BOUND[i]<=t<BOUND[i+1])
    x=t-BOUND[i]
    n=int(x)
    remainder=x-n
    accumulated=F(SOLAR_BASE[i])+SOLAR_RATE[i]*n+F(n*(n-1),2)*SOLAR_STEP[i]
    day_rate=SOLAR_RATE[i]+SOLAR_STEP[i]*n
    return int(accumulated)+int(day_rate)*remainder, QI_NAMES[i]

def lunar_units(rotation):
    t=rotation%ANOM
    i=int(t)
    u=t-i
    if i==6:
        if u<=F("0.8886"):
            return F(-3855)+F(-65)*u/F("0.8886")
        return F(-3920)+F(8)*(u-F("0.8886"))/F("0.1114")
    if i==13:
        if u<=F("0.7773"):
            return F(-793)+F(793)*u/F("0.7773")
        return F(0)+F(234)*(u-F("0.7773"))/F("0.2227")
    if i==20:
        if u<=F("0.6660"):
            return F(3883)+F(39)*u/F("0.6660")
        return F(3922)+F(-9)*(u-F("0.6660"))/F("0.3340")
    if i==27:
        assert u<F("0.5544")
        return F(563)+F(-563)*u/F("0.5544")
    assert 0<=i<27
    accumulation,rate=LUNAR[i]
    return F(accumulation)+F(rate)*u

def futian(year,month_index):
    """0=year's first lunar month; +1 each subsequent lunation incl leap."""
    b=origin_registers(year)
    mean=(b["jan_mean"]+month_index*SYN)%60
    solar_days=(b["jan_mean"]-b["previous_winter"])%60+month_index*SYN
    su,sector=solar_units(solar_days)
    rotation=(b["jan_rotation"]+month_index*SYN)%ANOM
    mu=lunar_units(rotation)
    true=(mean+(su+mu)/DAY)%60
    return {"year":year,"month_index":month_index,"mean":mean,
            "rotation":rotation,"solar_units":su,"solar_term":sector,
            "moon_units":mu,"true":true,
            "sexagenary_index":int(true),
            "fraction":true-int(true),
            "normal_advance_index":(int(true)+(true-int(true)>=F(3,4)))%60}

def close(x,target,tol=F(1,100000)):
    assert abs(x-F(target))<tol,(str(x),target)

def run():
    b=origin_registers(1164)
    assert b["n"]==504 and b["total"]*DAY==1840834800
    assert b["rain"]==F("43.3335")
    assert b["leap"]==F("19.2502")
    assert b["jan_mean"]==F("23.2576")
    assert b["jan_rotation"]==F("4.0946")
    jan=futian(1164,0)
    nov=futian(1164,11)
    assert nov["mean"]==F("48.0942") and nov["rotation"]==F("25.8328")
    close(jan["true"],"23.0635")
    close(nov["true"],"48.2600")
    assert 1309<jan["solar_units"]<1310 and -3251<jan["moon_units"]<-3250
    test_1039=futian(1039,9)
    assert test_1039["sexagenary_index"]==54
    close(test_1039["fraction"],"0.7771")
    assert test_1039["normal_advance_index"]==55
    # Source 2024 slide58: cases deliberately published because their
    # historical civil start agrees with Futian, not an unbiased blind set.
    documented=(
      (1018,"十月",10,26,"庚寅"),
      (1026,"九月",9,40,"甲辰"),
      (1030,"正月",0,51,"乙卯"),
      (1034,"八月",8,54,"戊午"),
      (1037,"四月",3,40,"甲辰"),
      (1063,"十月",9,5,"己巳"),
      (1082,"五月",4,18,"壬午"))
    actual=[]
    for y,month,k,expected,stem_branch in documented:
        v=futian(y,k)
        assert v["sexagenary_index"]==(expected-1)%60
        assert v["normal_advance_index"]==expected
        assert v["fraction"]>=F(3,4)
        actual.append({"year":y,"month":month,"lunation_index":k,
                       "source_historical_ganzhi":stem_branch,
                       "source_historical_day_index":expected,
                       "computed_unadvanced_index":v["sexagenary_index"],
                       "computed_fraction":float(v["fraction"]),
                       "computed_advanced_index":v["normal_advance_index"],
                       "minutes_above_three_quarters":float((v["fraction"]-F(3,4))*1440),
                       "solar_term":v["solar_term"]})
    # Source article's published 1240 *failed* comparison, not recomputed
    # from the 1240 local eclipse witness in this J127 code.
    assert F("42.8163")-F("42.7089")==F("0.1074")
    assert F("42.7089")-F("42.6995")==F("0.0094")
    return {
      "check":"J127_FUTIAN_660_RECONSTRUCTED_MODEL_1164_1039_SEVEN_CASES_PASS",
      "source":"Takesako Shinobu 223 paper tables2,4,5,7,2024 slide58",
      "origin":"660 rainwater, NOT 657 Jiuzhi; 1240 separate Jan1 variant",
      "unit_per_day":10000,
      "solar_year_days":float(YEAR),
      "synodic_month_days":float(SYN),
      "anomalistic_month_days":float(ANOM),
      "response_units":{"qi":398535,"leap":-8257,"rotation":32568},
      "rounded_24_solar_terms_overhang_days":float(BOUND[-1]-YEAR),
      "year1164":{"rainwater_phase":float(b["rain"]),
          "mean_january":float(jan["mean"]),
          "jan_rotation":float(jan["rotation"]),
          "january_solar_units":float(jan["solar_units"]),
          "january_moon_units":float(jan["moon_units"]),
          "january_true":float(jan["true"]),
          "november_mean":float(nov["mean"]),
          "november_rotation":float(nov["rotation"]),
          "november_true":float(nov["true"]),
          "published_november_original_before_emendation":48.2800},
      "year1039_october":{
          "futian_true":float(test_1039["true"]),
          "published_futian_fraction":0.7771,
          "published_xuanming": "54 + 6143/8400",
          "source_historical_outcome":"Xuanming official, Futian monk disputed"},
      "seven_documentary_selected_cases":actual,
      "selected_cases_matched":7,
      "1240_E2_external_negative_control":{
         "futian_reconstructed_eclipse_time":42.8163,
         "historical_eclipse_time":42.7089,
         "futian_error_minutes":float(F("0.1074")*1440),
         "xuanming_reconstructed_time":42.6995,
         "xuanming_error_minutes":float(F("0.0094")*1440),
         "1240_initial_epoch_in_source":"660 Jan1 instead of 1164 rainwater",
         "independently_computed_1240_eclipse":False},
      "warnings":["Lunar table4 is modern reconstruction scaled from Xuanming, not independent ancient lunar table",
         "1164 November raw witness 48.2800 was emended to 48.2600 by scholar",
         "seven historical cases were originally selected by same reconstruction author",
         "1039 cross-year test validates implementation of published model, not original lost Futian",
         "period/longitude/local midnight of ancient civil calendar may differ",
         "no true E3 preregistered blind prediction; no E5 administrative selection proven",
         "1287 Goryeo March still OPEN","remote CI NOT RUN"]}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
