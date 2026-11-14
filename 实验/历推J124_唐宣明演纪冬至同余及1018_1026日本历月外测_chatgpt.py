#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J124: register Julian/Gregorian provenance, restore Xuānming winter modulo,
then compare frozen J114 raw new-moon dates with 1018 and 1026 NAOJ
historical civil month starts. No tuning to these external year/month dates.
Only E1 exact arithmetic and E2 NAOJ historical dates. Not a full calendar
adoption, intercalation, late-day advancement or local-time reconstruction.
"""
from fractions import Fraction as F
import json

T=8400
PERIOD=60*T
U=44055
Y=F(3068055,T)
M=F(248057,T)
P=F(27)+(F(4658)+F(19,100))/T
ORIGIN_TANG=7070138
SOLAR=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
       -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)

def jul_jdn(y,m,d):
    a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def greg_jdn(y,m,d):
    a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def julian_date(j):
    c=j+32082;d=(4*c+3)//1461;e=c-(1461*d)//4;m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

def gregorian_date(j):
    a=j+32044;b=(4*a+3)//146097;c=a-(146097*b)//4
    d=(4*c+3)//1461;e=c-(1461*d)//4;m=(5*e+2)//153
    return (100*b+d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

# Calendar and sexagenary bridge independently checks J114's traditional
# 1287-01-15 壬戌 (cycle index 58) against NAOJ 1018-11-10 己丑 (index 25).
JIAZI_JDN_MOD60=(jul_jdn(1287,1,15)-58)%60
assert (jul_jdn(1018,11,10)-25)%60==JIAZI_JDN_MOD60==11
assert jul_jdn(1018,11,10)==greg_jdn(1018,11,16)

def winter(y, origin=ORIGIN_TANG):
    n=origin+y-822
    x=((n%PERIOD)*U)%PERIOD
    day, rem=divmod(x,T)
    mid=jul_jdn(y-1,12,15)
    allowed=[j for j in range(mid-15,mid+16)
             if (j-JIAZI_JDN_MOD60)%60==day]
    if len(allowed)!=1:
        return None
    return F(allowed[0])+F(rem,T)

def interpolate(table,t):
    idx=int(t//1)
    if not 0<=idx<len(table)-1:
        raise ValueError("LUNAR_TABLE_EDGE index=%d supported=0..%d"%(idx,len(table)-2))
    return F(table[idx])+(table[idx+1]-table[idx])*(t-idx)

def raw_moon(y,k):
    n=ORIGIN_TANG+y-822
    w=winter(y)
    assert w is not None
    leap=((n%248057)*91371)%248057
    mean=w-F(leap,T)+k*M
    phase=((F(n*3068055-leap)%(P*T))/T+k*(M-P))%P
    first=phase<=P/2
    elapsed=phase if first else phase-P/2
    moon=interpolate(ADV if first else RET,elapsed)/T*(1 if first else -1)
    sun=interpolate(SOLAR,((mean-w)%Y)/(Y/24))/T
    true=mean+moon+sun
    j=int(true//1)
    return {"julian":julian_date(j),"gregorian_proleptic":gregorian_date(j),
            "jdn_day_index":j,"model_fraction":float(true%1),
            "lunar_phase":float(phase)}

# Literal NAOJ table date labels as Julian dates; dates are not
# astronomical conjunction instants. 1018 has leap month 4, 1026 leap 5.
NAOJ_1018=((1018,1,20),(1018,2,19),(1018,3,20),(1018,4,19),
           (1018,5,18),(1018,6,16),(1018,7,16),(1018,8,14),
           (1018,9,12),(1018,10,12),(1018,11,11),(1018,12,10),
           (1019,1,9))
NAOJ_1026=((1026,1,22),(1026,2,20),(1026,3,22),(1026,4,20),
           (1026,5,19),(1026,6,18),(1026,7,17),(1026,8,15),
           (1026,9,14),(1026,10,14),(1026,11,12),(1026,12,12),
           (1027,1,11))

def verify_historical_months(y, calendar_dates):
    rows=[]
    for k,actual in enumerate(calendar_dates,2):
        try:
            prediction=raw_moon(y,k)
            day_delta=prediction["jdn_day_index"]-jul_jdn(*actual)
            assert day_delta in (0,-1),(y,k,day_delta)
            rows.append({"index":k,"historical_month_start_julian":actual,
                         "model_raw_date_julian":prediction["julian"],
                         "delta_days":day_delta,"fraction":prediction["model_fraction"],
                         "status":"COMPUTED"})
        except ValueError as ex:
            assert "LUNAR_TABLE_EDGE" in str(ex)
            rows.append({"index":k,"historical_month_start_julian":actual,
                         "status":"UNSUPPORTED","reason":str(ex)})
    valid=[r for r in rows if r["status"]=="COMPUTED"]
    return {"historical_month_starts":len(rows),"computable":len(valid),
            "same_day":sum(r["delta_days"]==0 for r in valid),
            "one_day_before":sum(r["delta_days"]==-1 for r in valid),
            "unsupported":len(rows)-len(valid),"rows":rows}

def run():
    anchor=winter(1287)
    assert anchor is not None and julian_date(anchor//1)==(1286,12,15)
    winter_check={}
    for year in (822,1018,1026,1287,1290):
        w=winter(year)
        assert w is not None
        legacy=anchor+(year-1287)*Y
        assert legacy==w
        winter_check[str(year)]={"julian":julian_date(w//1),
                                 "fraction":float(w%1),
                                 "linear_legacy_minus_source_modulo_days":float(legacy-w)}
    assert julian_date(winter(1018)//1)==(1017,12,16)
    assert winter(1018,7070130) is None
    assert winter(1287,7070130) is None
    old_j123=raw_moon(1018,12)
    assert old_j123["julian"]==(1018,11,10)
    assert old_j123["gregorian_proleptic"]==(1018,11,16)
    jan=verify_historical_months(1018,NAOJ_1018)
    later=verify_historical_months(1026,NAOJ_1026)
    assert (jan["same_day"],jan["one_day_before"],jan["unsupported"])==(10,3,0)
    assert (later["same_day"],later["one_day_before"],later["unsupported"])==(8,3,2)
    assert [r["index"] for r in later["rows"] if r["status"]=="UNSUPPORTED"]==[6,13]
    assert raw_moon(1287,5)["julian"]==(1287,4,14)
    return {"check":"J124_JULIAN_CORRECTION_MODULAR_EPOCH_1018_1026_HOLDOUT_PASS",
      "source_calendar":"NAOJ 1018/1026 dates use Julian calendar before 1582-10-15",
      "J123_6_day_claim":"RETRACTED_WRONG_CALENDAR_COMPARISON",
      "J123_1018_month10_model_raw_julian":old_j123["julian"],
      "J123_1018_month10_NAOJ_xuanming_lunar_conjunction_julian":(1018,11,10),
      "J123_1018_month10_NAOJ_historical_start_julian":(1018,11,11),
      "1018_model_fraction_if_midnight_based_hours":old_j123["model_fraction"]*24,
      "winter_qa":winter_check,
      "NAOJ_1018":jan,"NAOJ_1026":later,
      "total":{"historical":26,"computable":24,"same_day":18,"one_day_before":6,"unsupported":2},
      "caveats":["historical month starts are not independent astronomical conjunction instants",
        "absolute time reference / civil midnight not fully calibrated",
        "simplified lunar-table last segment undefined for two 1026 phases",
        "not preregistered independent blind test, E3 pending",
        "1287 March and historical local administration OPEN"],
      "remote_CI":"NOT_RUN"}

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
