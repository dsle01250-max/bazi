#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J126: compare fixed J125 Xuānming lunar fractions with independent
Ogawa (1942) original printed page 94, reconstruct a counterfactual
Four-Big sequence for 1018 and 1026, and register Futian competing
calendar results without claiming independent Futian calculation.

E1 Fraction; E2 Ogawa p94, NAOJ, Takesako 2016/2024.
The historical target month is forced *unadvanced* by the independently
published Ogawa small fraction (<.75); all later month starts use J125's
fixed simple 3/4 rule. Does not reproduce ancient exact lunar53/dinglou
nor prove historical Japanese bureaucrats adopted Futian in these years.
"""
from fractions import Fraction as F
import json

T=8400
N_822=7070138
PERIOD=60*T
U=44055
Y=F(3068055,T)
M=F(248057,T)
P=F(27)+(F(4658)+F(19,100))/T
SOLAR=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
       -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
OGAWA={(1018,12):F(743,1000),(1026,11):F(721,1000)}
FUTIAN_SECONDARY={
    (1018,12):{"xuanming":"己丑","futian":"庚寅","historical":"庚寅"},
    (1026,11):{"xuanming":"癸卯","futian":"甲辰","historical":"甲辰"},
    (1034,10):{"xuanming":"丁巳","futian":"戊午","historical":"戊午"}}
# The 1034 index k=10 above is a documentary-only label placeholder,
# not a calculation-index assignment; never call raw_moon for it.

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
    n=N_822+y-822
    q=((n%PERIOD)*U)%PERIOD
    r,rem=divmod(q,T)
    mid=jul_jdn(y-1,12,15)
    ds=[j for j in range(mid-15,mid+16) if (j-JIAZI_MOD)%60==r]
    assert len(ds)==1
    return F(ds[0])+F(rem,T)

def interp(arr,elapsed):
    i=int(elapsed//1)
    if i<0 or i>=len(arr)-1:
        raise ValueError("INTERPOLATION_OUTSIDE_SOURCE_TABLE")
    return F(arr[i])+(arr[i+1]-arr[i])*(elapsed-i)

def nearest_half_up_positive(v):
    assert v>=0
    return (2*v.numerator+v.denominator)//(2*v.denominator)

def short_moon_counts(arr,elapsed):
    if elapsed<13:
        return interp(arr,elapsed)
    u=(elapsed-13)*T
    if not 0<=u<=6529:
        raise ValueError("DAY14_OUTSIDE_HISTORIC_FIRST_INTERVAL")
    return F(646-nearest_half_up_positive(F(646)*u/6529))

def raw_moon(y,k):
    n=N_822+y-822
    w=winter(y)
    leap=((n%248057)*91371)%248057
    mean=w-F(leap,T)+k*M
    phase=((F(n*3068055-leap)%(P*T))/T+k*(M-P))%P
    first=phase<=P/2
    elapsed=phase if first else phase-P/2
    moon=short_moon_counts(ADV if first else RET,elapsed)/T*(1 if first else -1)
    sun=interp(SOLAR,((mean-w)%Y)/(Y/24))/T
    true=mean+moon+sun
    return {"jd":int(true//1),"fraction":true%1,"julian":jul_date(true//1)}

def evaluate(y,k):
    raw=raw_moon(y,k)
    published=OGAWA[(y,k)]
    assert raw["fraction"]>published
    assert published<F(3,4)
    rounded_1942_minutes_uncertainty=F(72,100)
    distance=(raw["fraction"]-published)*1440
    assert distance>rounded_1942_minutes_uncertainty
    # A one-time published-original no-advance overrides the *frozen
    # simplified* model's mistaken advancement at 1018's boundary.
    starts_no=[raw["jd"]]
    for n in range(k+1,k+5):
        m=raw_moon(y,n)
        starts_no.append(m["jd"]+(1 if m["fraction"]>=F(3,4) else 0))
    starts_adjusted=[starts_no[0]+1]+starts_no[1:]
    lengths_no=[starts_no[i+1]-starts_no[i] for i in range(4)]
    lengths_adj=[starts_adjusted[i+1]-starts_adjusted[i] for i in range(4)]
    assert lengths_no==[30,30,30,30]
    assert lengths_adj==[29,30,30,30]
    return {
       "historical_target_year":y,"month_model_index":k,
       "frozen_fraction":float(raw["fraction"]),
       "1942_original_published_fraction":float(published),
       "minute_difference_model_later":float(distance),
       "1942_rounded_fraction_error_minutes_plus_minus":float(rounded_1942_minutes_uncertainty),
       "frozen_fraction_relative_to_three_quarters_minutes":float((raw["fraction"]-F(3,4))*1440),
       "1942_fraction_relative_to_three_quarters_minutes":float((published-F(3,4))*1440),
       "source_original_month_start_julian":raw["julian"],
       "unadjusted_counterfactual_month_starts_julian":[jul_date(d) for d in starts_no],
       "unadjusted_month_lengths_days":lengths_no,
       "adjusted_counterfactual_month_starts_julian":[jul_date(d) for d in starts_adjusted],
       "adjusted_month_lengths_days":lengths_adj,
       "four_big_removed":True,
       "four_big_source_classification":"NAOJ calendar correction / Ogawa 1942",
       "future_months_are_historical_documents":"NO; conditional frozen model plus ordinary 3/4 progression"
    }

def run():
    a=evaluate(1018,12)
    b=evaluate(1026,11)
    assert a["source_original_month_start_julian"]==(1018,11,10)
    assert b["source_original_month_start_julian"]==(1026,10,13)
    assert abs(a["minute_difference_model_later"]-13.4074268542)<1e-7
    assert abs(b["minute_difference_model_later"]-9.5675444969)<1e-7
    assert a["unadjusted_counterfactual_month_starts_julian"][-1]==(1019,3,10)
    assert b["unadjusted_counterfactual_month_starts_julian"][-1]==(1027,2,10)
    return {
      "check":"J126_OGAWA_FRACTION_FOUR_BIG_CAUSAL_CANARY_PASS",
      "inputs":"J125 frozen fractions, 1942 original printed p94, NAOJ Julian data",
      "cases":[a,b],
      "competing_futian_claim":{
        "source":"Takesako 2016/2024 secondary reconstruction, NOT independently computed here",
        "period_950_to_1300_different_lunar_starts_claimed":404,
        "historical_months_matching_futian_claimed":7,
        "of_which_four_big_claimed":3,
        "three_examples":[dict(year=y,month=("十月" if y==1018 else "九月" if y==1026 else "八月"),
                               **d) for (y,_),d in FUTIAN_SECONDARY.items()],
        "historical_selection_proven":False
      },
      "E3_strict_prespecified_blind_test":"NOT_PERFORMED",
      "1942_source_facsimile":"WEB_SCREENSHOT_PAGE_2_VERIFIED",
      "2024_presentation_slide58":"WEB_SCREENSHOT_PAGE_57_VERIFIED",
      "full_ancient_53_lunar_method":"NOT_IMPLEMENTED",
      "goryeo_1287_march":"OPEN",
      "remote_CI":"NOT_RUN"
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
