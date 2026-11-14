#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J123: verify 24-qi annual closure, J114 regression, and independent 1018
Japanese lunar-month holdout. Source: Goryeosa 50, Gujin Tushu Jicheng vol 15,
Li Yong & Zhang Peiyu (1996), NAOJ Koyomi.
E1 exact Fraction; E2 historical electronic source / modern reconstruction.
J124 correction: 1018 holdout matches Julian date after fixing NAOJ label. Neither the
ancient Xuānming original nor a full official Japanese model was reconstructed.
"""
from fractions import Fraction as F
import json

T=8400
Y=F(3068055,T)
M=F(248057,T)
YEAR0=822
ORIGIN=7070138
# Goryeosa 50, 24 terms starting winter solstice.
DATES=(14,14,14,14,15,15,15,15,15,15,15,15,
       15,15,15,15,15,15,15,15,14,14,14,14)
REMAINDERS=(4235,5235,6235,7235,35,1235,2435,3635,4835,5835,6835,7835,
            7835,6835,5835,4835,3635,1335,1235,35,7235,6235,5235,4235)
YING_SUO=(60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,
          -60,-50,-40,-30,-18,-6,6,18,30,40,50,60)
SUN=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
     -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)

def jdn_jul(y,m,d):
    a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jdn_greg(y,m,d):
    a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def jul_date(j):
    c=j+32082;d=(4*c+3)//1461;e=c-(1461*d)//4;m=(5*e+2)//153
    return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

def greg_date(j):
    a=j+32044;b=(4*a+3)//146097;c=a-(146097*b)//4
    d=(4*c+3)//1461;e=c-(1461*d)//4;m=(5*e+2)//153
    return 100*b+d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

def intr(arr,x):
    n=int(x//1);u=x-n
    # J114 previously hardcoded n<13 for BOTH 13-bin lunar and 24-bin solar.
    assert 0<=n<len(arr)-1,(n,len(arr))
    return F(arr[n])+(arr[n+1]-arr[n])*u

N0=ORIGIN+1287-YEAR0
W0=F(jdn_jul(1286,12,15))+(F((N0*44055)%(60*T),T)%1)

def frozen_model(y,k,den):
    n=ORIGIN+y-YEAR0
    w=W0+(y-1287)*Y
    leap=((n%248057)*91371)%248057
    mean=w-F(leap,T)+k*M
    p=F(27)+(F(4658)+F(19,den))/T
    phase=((F(n*3068055-leap)%(p*T))/T+k*(M-p))%p
    before=phase<=p/2
    x=phase if before else phase-p/2
    moon=intr(ADV if before else RET,x)/T*(1 if before else -1)
    angle=((mean-w)%Y)/(Y/24)
    sun=intr(SUN,angle)/T
    true=mean+moon+sun
    return {"julian":jul_date(true//1),"gregorian":greg_date(true//1),
            "day_fraction":float(true%1),"sun_segment":float(angle),
            "_abs_jdn":int(true//1)}

def annual_closure():
    assert Y/24==F(15)+(F(1835)+F(5,8))/T
    assert sum(YING_SUO)==0
    assert sum(YING_SUO[:6])==204
    assert F(204,84)==F(204*100,T)
    expected=[Y/24-F(v*100,T) for v in YING_SUO]
    raw8=[F(d)+(F(r)+F(5,8))/T for d,r in zip(DATES,REMAINDERS)]
    assert [i for i in range(24) if raw8[i]!=expected[i]]==[17]
    assert (expected[17]-raw8[17])==F(1100,T)
    candidate_r=list(REMAINDERS)
    candidate_r[17]=2435
    def total(secden):
        return sum((F(d)+(F(r)+F(5,secden))/T for d,r in zip(DATES,candidate_r)),F(0))
    raw300=sum((F(d)+(F(r)+F(5,300))/T for d,r in zip(DATES,REMAINDERS)),F(0))
    fixed300=total(300)
    fixed8=total(8)
    assert fixed8==Y
    assert (fixed300-Y)*86400==F(-5256,35)  # -150.171428571...
    assert (raw300-Y)*86400==F(-401256,35) # -11464.457142857...
    return {"xianhou_204_in_days":float(F(204,84)),
            "qi_table_discordant_rows":[{"term":"白露","printed_remainder":1335,"expected_remainder":2435}],
            "annual_error_seconds_raw_with_5_over_300":float((raw300-Y)*86400),
            "annual_error_seconds_fixed_bailu_5_over_300":float((fixed300-Y)*86400),
            "annual_error_seconds_fixed_bailu_5_over_8":float((fixed8-Y)*86400),
            "per_qi_seconds_5_over_300_vs_5_over_8":float((F(5,8)-F(5,300))*F(86400,T))}

def seven_regression():
    src=[(1282,8,(1282,8,5)),(1286,6,(1286,5,25)),
         (1287,5,(1287,4,15)),(1287,7,(1287,6,13)),
         (1287,12,(1287,11,7)),(1289,4,(1289,3,23)),
         (1290,9,(1290,9,5))]
    predictions=[]
    for y,k,hist in src:
        old=frozen_model(y,k,300)
        new=frozen_model(y,k,100)
        predictions.append({"year":y,"index":k,"historical_julian":hist,
                            "P300_julian":old["julian"],"P100_julian":new["julian"],
                            "solar_segment":new["sun_segment"]})
    checks300=[tuple(x["P300_julian"])==x["historical_julian"] for x in predictions]
    checks100=[tuple(x["P100_julian"])==x["historical_julian"] for x in predictions]
    assert checks300==[True,True,True,True,True,True,False]
    assert checks100==[True,True,False,False,True,True,True]
    assert predictions[0]["solar_segment"]>13
    return {"legacy_original_first_case_would_assert":True,
            "repaired_P300_matches":checks300,"repaired_P100_matches":checks100,
            "predictions":predictions}

def japan_1018_holdout():
    # J124 correction: NAOJ 1018 historical dates are Julian, not
    # proleptic Gregorian; the earlier 6-day negative control was fictitious.
    pred=frozen_model(1018,12,100)
    naoj_new_moon_jul=(1018,11,10)
    official_first_jul=(1018,11,11)
    assert pred["julian"]==naoj_new_moon_jul
    assert pred["gregorian"]==(1018,11,16)
    assert pred["_abs_jdn"]-jdn_jul(*naoj_new_moon_jul)==0
    assert pred["_abs_jdn"]-jdn_jul(*official_first_jul)==-1
    return {"input_mode":"J114 frozen 1018 k12 P100, solar array guard repaired",
            "calendar_convention":"NAOJ before 1582-10-15 = Julian",
            "model_julian":pred["julian"],
            "model_proleptic_gregorian":pred["gregorian"],
            "model_fraction_origin_unverified":pred["day_fraction"],
            "naoj_xuanming_conjunction_julian":naoj_new_moon_jul,
            "japan_historical_month_start_julian":official_first_jul,
            "prediction_minus_naoj_calendar_days":0,
            "prediction_minus_month_start_calendar_days":-1,
            "J123_six_day_negative_control":"RETRACTED_AT_J124_WRONG_CALENDAR",
            "not_claimed":"Not fully restored ancient calendar, not proof of 1287 bureaucracy"}

def run():
    return {"check":"J123_CORRECTED_J124_JULIAN_REGRESSION_AND_1018_HOLDOUT",
            "annual":annual_closure(),
            "J114_regression":seven_regression(),
            "japan_1018":japan_1018_holdout(),
            "historical_BAILU_text_E3":"OPEN",
            "qi_seconds_actual_register":"OPEN",
            "original_J114_legacy_assert":"FIXED_IN_J123_COMMIT",
            "ancient_full_daily_rates":"NOT_RESTORED",
            "J124_ledger_model":"IMPLEMENTED_IN_COMPANION_SCRIPT",
            "remote_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
