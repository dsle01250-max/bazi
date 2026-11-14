#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J125 original fourteenth lunar-day short-method special case and
Japan 1018/1026 advancement versus Four-Big administrative exceptions.
Inherits *values*, not module imports, from frozen J124. Uses Fraction.
Not a reconstruction of the complex 53-rate long lunar method, eclipses,
Japan's exact official time, seasonal adjusted limits, or Goryeo 1287 law.
"""
from fractions import Fraction as F
import json

T=8400
ORIGIN=7070138
U=44055
PERIOD=60*T
Y=F(3068055,T)
M=F(248057,T)
P=F(27)+(F(4658)+F(19,100))/T
SOLAR=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
       -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
NAOJ_1018=((1018,1,20),(1018,2,19),(1018,3,20),(1018,4,19),
           (1018,5,18),(1018,6,16),(1018,7,16),(1018,8,14),
           (1018,9,12),(1018,10,12),(1018,11,11),(1018,12,10),(1019,1,9))
NAOJ_1026=((1026,1,22),(1026,2,20),(1026,3,22),(1026,4,20),
           (1026,5,19),(1026,6,18),(1026,7,17),(1026,8,15),
           (1026,9,14),(1026,10,14),(1026,11,12),(1026,12,12),(1027,1,11))
MONTHS_1018=("正月","二月","三月","四月","閏四月","五月","六月",
             "七月","八月","九月","十月","十一月","十二月")
MONTHS_1026=("正月","二月","三月","四月","五月","閏五月","六月",
             "七月","八月","九月","十月","十一月","十二月")
SPECIAL_SOURCE={(1018,12):"四大回避 (NAOJ confirmed)",
                (1026,11):"四大回避 (NAOJ confirmed)"}

def jul_jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jul_date(j):
    c=j+32082; d=(4*c+3)//1461; e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

JIAZI_MOD=(jul_jdn(1287,1,15)-58)%60
assert JIAZI_MOD==11

def winter(y):
    n=ORIGIN+y-822
    x=((n%PERIOD)*U)%PERIOD
    day,rem=divmod(x,T)
    mid=jul_jdn(y-1,12,15)
    found=[j for j in range(mid-15,mid+16)
           if (j-JIAZI_MOD)%60==day]
    assert len(found)==1
    return F(found[0])+F(rem,T)

def interp(tab,x):
    k=int(x//1)
    if not 0 <= k < len(tab)-1:
        raise ValueError("normal branch out of source table")
    return F(tab[k])+(tab[k+1]-tab[k])*(x-k)

def round_half_up_positive(x):
    assert x>=0
    return (2*x.numerator+x.denominator)//(2*x.denominator)

def lunar_counts(tab,x):
    if x<13:
        return interp(tab,x),"regular"
    u=(x-13)*T
    # The historical day 14 initial interval is 6529/8400,
    # slightly shorter than theoretical half-period 6529.095/8400.
    if not 0 <= u <= 6529:
        raise ValueError("day14 exceeds source first interval; no extrapolation")
    lost=round_half_up_positive(F(646)*u/6529)
    return F(646-lost),"day14_special"

def lunar_moon(y,k):
    n=ORIGIN+y-822
    w=winter(y)
    leap=((n%248057)*91371)%248057
    mean=w-F(leap,T)+k*M
    phase=((F(n*3068055-leap)%(P*T))/T+k*(M-P))%P
    first=phase<=P/2
    elapsed=phase if first else phase-P/2
    counts,mode=lunar_counts(ADV if first else RET,elapsed)
    moon=counts/T if first else -counts/T
    sun=interp(SOLAR,((mean-w)%Y)/(Y/24))/T
    result=mean+moon+sun
    day=int(result//1)
    return {"julian":jul_date(day),"jdn":day,"fraction":result%1,
            "lunar_elapsed":elapsed,"moon_counts":counts,"mode":mode}

def year_compare(y,actuals,names):
    rows=[]
    for k,(dt,label) in enumerate(zip(actuals,names),2):
        item=lunar_moon(y,k)
        rawdelta=item["jdn"]-jul_jdn(*dt)
        progress=item["fraction"]>=F(3,4)
        afterdelta=rawdelta+(1 if progress else 0)
        assert rawdelta in (0,-1)
        rows.append({
            "year":y,"k":k,"month_name":label,
            "historical_start_julian":dt,"raw_model_julian":item["julian"],
            "raw_delta_days":rawdelta,"fraction":float(item["fraction"]),
            "lunar_phase_elapsed_days":float(item["lunar_elapsed"]),
            "moon_counts":float(item["moon_counts"]),
            "normal_3_over_4_advance":progress,
            "advance_minus_historical_day":afterdelta,
            "source_administrative_exception":SPECIAL_SOURCE.get((y,k)),
            "lunar_short_method":item["mode"]})
    return {"historical_months":len(rows),
            "raw_same":sum(x["raw_delta_days"]==0 for x in rows),
            "raw_one_day_early":sum(x["raw_delta_days"]==-1 for x in rows),
            "ordinary_3_over_4_same":sum(x["advance_minus_historical_day"]==0 for x in rows),
            "tail14_implemented":sum(x["lunar_short_method"]=="day14_special" for x in rows),
            "rows":rows}

def run():
    assert (P/2-13)*T==F("6529.095")
    a=year_compare(1018,NAOJ_1018,MONTHS_1018)
    b=year_compare(1026,NAOJ_1026,MONTHS_1026)
    assert (a["raw_same"],a["raw_one_day_early"],a["tail14_implemented"])==(10,3,0)
    assert (b["raw_same"],b["raw_one_day_early"],b["tail14_implemented"])==(10,3,2)
    assert (a["ordinary_3_over_4_same"],b["ordinary_3_over_4_same"])==(13,12)
    ta=[r for r in b["rows"] if r["lunar_short_method"]=="day14_special"]
    assert [r["k"] for r in ta]==[6,13]
    assert [r["moon_counts"] for r in ta]==[277.,231.]
    assert [r["raw_delta_days"] for r in ta]==[0,0]
    shifted=[r for r in a["rows"]+b["rows"] if r["raw_delta_days"]==-1]
    assert len(shifted)==6
    assert sum(r["normal_3_over_4_advance"] for r in shifted)==5
    j1018=[r for r in a["rows"] if r["k"]==12][0]
    j1026=[r for r in b["rows"] if r["k"]==11][0]
    assert j1018["source_administrative_exception"] and j1026["source_administrative_exception"]
    assert j1018["normal_3_over_4_advance"] and not j1026["normal_3_over_4_advance"]
    # J115 two-stage, more refined solar phase remains separate from J114.
    goryeo=lunar_moon(1287,5)
    assert goryeo["julian"]==(1287,4,14)
    return {
       "check":"J125_DAY14_AND_FOUR_BIG_SEPARATION_PASS",
       "period_half_tail_theoretical_unit":float((P/2-13)*T),
       "day14_historical_initial_unit":6529,
       "1018":a,"1026":b,
       "total":{"historical_month_starts":26,"computable":26,"raw_same":20,
                "raw_one_day_early":6,"simple_three_quarter_same":25,
                "simple_three_quarter_not_same":1,
                "day14_original_exceptions_now_computed":2},
       "six_one_day_early_months":[{"year":r["year"],"month":r["month_name"],
             "model_fraction":r["fraction"],"normal_limit_pass":r["normal_3_over_4_advance"],
             "source_exception":r["source_administrative_exception"]} for r in shifted],
       "1018_tenth_month_margin_above_three_quarters_minutes":(j1018["fraction"]-.75)*1440,
       "1026_ninth_month_margin_below_three_quarters_minutes":(.75-j1026["fraction"])*1440,
       "goryeo_1287_march_J114":{"raw_date_julian":goryeo["julian"],
          "model_fraction":float(goryeo["fraction"]),"historical_month_start_julian":(1287,4,15),
          "unresolved":True},
       "warnings":["1018 tenth month historically Four-Big avoidance, even though the simplified model crosses 3/4 by only ~3.33 min",
                   "the ancient seasonal dawn/dusk advancement window and eclipse exception are not implemented",
                   "NAOJ historical civil starts are not independent astronomical conjunction times",
                   "year 1287 administrative cause still OPEN",
                   "complex lunar 53-rate/old facsimile/remote CI not verified"]
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
