#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J104 reproducible Qitai section 5–10 calendar. Stdlib Fraction only.

Source constants and 1273 in-source example: Isahaya (2013), SCIAMVS 14,
pp. 174–184. External paper benchmark is Suga & Isahaya (2019) p.16.
"External" means mathematical outputs in ANOTHER STUDY, not 15 primary
manuscripts; do not promote to E3 or a proven transmission route.

Output origin: relative sexagenary cycle with an UNWRAPPED continuous
day count (day 1 means residue 0 to 1). It does not establish an
absolute historical Julian Day Number without independent date-anchor.
"""
from fractions import Fraction as Q
from math import floor
import json

Y=Q(3652436,10000)
M=Q(295306,10000)
SOLAR_LICHUN_EPOCH=Q(117660,10000)
SOLAR_LICHUN_YEAR_SHIFT=Q(52436,10000)
SHUNJAN_EPOCH=Q(144676,10000)
SHUNJAN_YEAR_SHIFT=Q(108764,10000)
WUSHI_MINUS_LICHUN_ROUNDED=Q(152185,10000)
ONE_SIXTH_SOLAR_YEAR_ROUNDED=Q(608740,10000)
LUNAR_ANOMALY_EPOCH=Q(783948,10000)
LUNAR_ANOMALY_YEAR_SHIFT=Q(70338,10000)
LUNAR_CONVENIENT_MONTH=Q(275556,10000)
LUNAR_ARGUMENT_MONTH_SHIFT=Q(177754,10000)
SOLAR_EQUATION_AXIS=364
LUNAR_EQUATION_AXIS=248
SOLAR_DIVISIONS=24
THRESHOLD=Q(3,4)

# Fixed from Suga & Isahaya (2019) p16, to test after defining the model.
PAPER_B={1208:4,1213:9,1232:9,1238:4,1243:8,1246:4,1259:11,
         1268:1,1273:6,1276:3,1278:11,1281:8,1287:1,1289:10,1303:5}
PAPER_A={1208:5,1213:10,1232:10,1238:3,1243:9,1246:5,1259:12,
         1268:2,1273:6,1276:4,1278:12,1281:9,1287:2,1289:11,1303:6}

def nearest_positive_fraction(q):
    """Half-up nearest integer for nonnegative Q. 2013 p182 solar table."""
    assert q>=0
    return floor(q+Q(1,2))

def solar_correction(arg):
    n=floor(arg%Y)%SOLAR_EQUATION_AXIS
    if n<182:
        return nearest_positive_fraction(Q(2,9)*n*(182-n))
    return -nearest_positive_fraction(Q(2,9)*(n-182)*(364-n))

def lunar_correction(arg):
    n=floor(arg%LUNAR_EQUATION_AXIS)
    if n<124:return n*(124-n)
    return -(n-124)*(248-n)

def source_year(year):
    T=year-1264
    runying=(SHUNJAN_EPOCH+T*SHUNJAN_YEAR_SHIFT)%M
    lichun=(SOLAR_LICHUN_EPOCH+T*SOLAR_LICHUN_YEAR_SHIFT)%60
    wushi=lichun+WUSHI_MINUS_LICHUN_ROUNDED
    mean_first=wushi-runying
    solar_first=(ONE_SIXTH_SOLAR_YEAR_ROUNDED-runying)%Y
    lunar_first=(
      9*((LUNAR_ANOMALY_EPOCH+T*LUNAR_ANOMALY_YEAR_SHIFT-runying)
          %LUNAR_CONVENIENT_MONTH))%LUNAR_EQUATION_AXIS
    months=[]
    for j in range(15):
        sun=(solar_first+j*M)%Y
        moon=(lunar_first+j*LUNAR_ARGUMENT_MONTH_SHIFT)%LUNAR_EQUATION_AXIS
        solar_eq=solar_correction(sun)
        lunar_eq=lunar_correction(moon)
        mean=mean_first+j*M
        true=mean+Q(solar_eq+lunar_eq,10000)
        frac=true%1
        civil=floor(true)+1+int(frac>=THRESHOLD)
        months.append({"j":j,"solar_arg":sun,"lunar_arg":moon,
                       "solar_eq":solar_eq,"lunar_eq":lunar_eq,
                       "mean":mean,"true":true,"civil":civil})
    terms=[(i,floor(lichun+i*Y/SOLAR_DIVISIONS)+1,
            lichun+i*Y/SOLAR_DIVISIONS) for i in range(30)]
    return {"year":year,"runying":runying,"lichun":lichun,"wushi":wushi,
            "mean_first":mean_first,"solar_first":solar_first,
            "lunar_first":lunar_first,"months":months,"terms":terms}

def leap_by_civil(year, threshold=THRESHOLD):
    r=source_year(year)
    days=[floor(x["true"])+1+int(x["true"]%1>=threshold) for x in r["months"]]
    possible=[]
    for j in range(13):
        # Middle solar term = even numbered in ancient 1-based counting.
        has_middle=any(i%2==1 and days[j]<=day<days[j+1]
                       for i,day,t in r["terms"])
        if not has_middle: possible.append(j)
    return possible

def leap_by_instant(year):
    r=source_year(year)
    moons=[x["true"] for x in r["months"]]
    return [j for j in range(13) if not any(i%2==1 and moons[j]<=t<moons[j+1]
                                             for i,day,t in r["terms"])]

def main():
    q=source_year(1273)
    assert q["runying"]==Q(237634,10000)
    assert q["lichun"]==Q(589584,10000)
    assert q["wushi"]==Q(741769,10000)
    assert q["mean_first"]==Q(504135,10000)
    assert q["solar_first"]==Q(371106,10000)
    assert q["lunar_first"]==Q(694188,10000)
    source_lengths=[29,30,29,29,30,29,29,30,30,29,30,30,30]
    starts=[x["civil"] for x in q["months"][:14]]
    assert starts==[52,81,111,140,169,199,228,257,287,317,346,376,406,436]
    assert [b-a for a,b in zip(starts,starts[1:])]==source_lengths
    assert leap_by_civil(1273)==[6]
    ancient_true=[Q(v,10000) for v in
                  (509122,204381,498662,191880,484561,177525,471160,
                   165842,461524,158241,456005,154110,451768,148409)]
    recomputed=[m["true"]%60 for m in q["months"][:14]]
    exact_matches=[i for i,(actual,ancient) in
                   enumerate(zip(recomputed,ancient_true)) if actual==ancient]
    assert exact_matches==[0,2,3,4,5,6,7,8,9,10,11,12,13]
    assert (recomputed[1],ancient_true[1])==(Q(204361,10000),Q(204381,10000))
    assert q["months"][1]["lunar_eq"]==3219
    assert 87*(124-87)==3219
    assert Q(3239-3219,10000)==Q(1,500)
    assert Q(20,10000)*24*60==Q(72,25)  # 2.88 minutes

    civil={y:leap_by_civil(y) for y in PAPER_B}
    instant={y:leap_by_instant(y) for y in PAPER_A}
    assert civil=={y:[n] for y,n in PAPER_B.items()}
    assert instant=={y:[n] for y,n in PAPER_A.items()}
    assert sum(PAPER_A[y]!=PAPER_B[y] for y in PAPER_A)==14
    sensitivity={str(t):sum(leap_by_civil(y,t)==[n]
                            for y,n in PAPER_B.items())
                 for t in (Q(1,4),Q(1,2),Q(3,4),Q(99,100))}
    assert sensitivity=={"1/4":2,"1/2":5,"3/4":15,"99/100":12}
    assert 3600+28*60+26==5306  # p179 sexagesimal 1,28,26
    return {
      "E1":"LOCAL_EXACT_PASS",
      "year_1273_source_parameters":{
        "runying":float(q["runying"]),
        "lichun_60":float(q["lichun"]),
        "wushi_unwrapped":float(q["wushi"]),
        "mean_first_unwrapped":float(q["mean_first"]),
        "solar_first":float(q["solar_first"]),
        "lunar_first":float(q["lunar_first"])},
      "1273_civil_month_start_unwrapped":starts,
      "1273_13_month_lengths":source_lengths,
      "1273_leap_month":"sixth month",
      "1273_true_conjunction_source_fraction_matches":len(exact_matches),
      "1273_true_conjunction_source_total":14,
      "1273_second_month_p183_lookup_funks":3219,
      "1273_second_month_p184_worked_example_funks":3239,
      "1273_discrepancy_minutes":float(Q(20,10000)*24*60),
      "2019_new_B_months_from_2013_algorithm":{str(y):v[0] for y,v in civil.items()},
      "2019_old_A_months_using_instant_events":{str(y):v[0] for y,v in instant.items()},
      "reproduced_2019_B":15,"cross_paper_heldout_excluding_1273":14,
      "reproduced_2019_A":15,
      "threshold_comparison_B_matches":sensitivity,
      "historical_1287_Qitai_leap_month":1,
      "historical_1287_JinYuan_official_leap_month_from_2019_p16":2,
      "p179_text_5305_vs_sexagesimal_5306_conflict":True,
      "p188_English_661_for_Xianqing5_vs_Chinese_660_error":True,
      "not_absolute_Julian_day_number_dating":True,
      "primary_manuscript_paleography_not_done":True,
      "remote_CI_not_run":True
    }

if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
