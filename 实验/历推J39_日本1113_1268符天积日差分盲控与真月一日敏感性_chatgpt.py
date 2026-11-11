#!/usr/bin/env python3
"""J39 global astronomy-lineage experiment: two HISTORICALLY DISTINCT Japanese horoscopes.

2015 Niu Weixing, 自然科学史研究 34 (2015), 413-414 reproduces:
  Ten'ei 3, lunar 12/25, 戊申, 丑, "積日十六萬五千四百廿八"
  Bun'ei "six" (author corrects to fifth year 戊辰), lunar 6/26, 丙午,
     亥, "積日廿二萬二千二百四十五".
Kotyk 2018 JJRS 45(1):62-64 instead converts the former to Jan 15, 1113,
and reports birth-day Mercury(水曜)=Wednesday. A separately authored Japanese
old-date converter maps it to Jan 14 (Julian, 戊申 Tuesday).
Both historical accumulations are carried by different manuscripts/document
transmissions; their relative difference is an EPOCH-FREE falsifier.
Refs: https://nirc.nanzan-u.ac.jp/journal/6/article/1472/pdf/download
      https://reki.gozaaru.com/wareki/天永/3/12/25
      https://reki.gozaaru.com/wareki/文永/5/6/26
      https://www.kotenmon.com/dld/papers/237.pdf
JDN convention: integer noon-centered Gregorian/Julian calendar date labels;
the Old-calendar conversion reports Julian, NOT proleptic Gregorian dates.
This script makes NO claim to reproduce the lost Futian-li planet algorithm.
Optional modern Swiss-Moshier sky benchmark is a sensitivity check only.
"""
from fractions import Fraction

def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def gregorian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-Y//100+Y//400-32045

STEMS=("甲","乙","丙","丁","戊","己","庚","辛","壬","癸")
BRANCHES=("子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥")
WEEKDAY=("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
ANCHOR930=julian_jdn(930,10,3) # P4071 己巳 / nominal room-day

def ganzhi(j):
    i=(5+j-ANCHOR930)%60
    return STEMS[i%10]+BRANCHES[i%12]

def epoch_count(day_jdn, epoch_jdn, inclusive=True):
    return day_jdn-epoch_jdn+(1 if inclusive else 0)

def sky_at_julian_local(y,m,d,h=2,longitude=135.75):
    try:
        import swisseph as swe
    except ImportError:
        return None
    jd=swe.julday(y,m,d,h-longitude/15.0,swe.JUL_CAL)
    names=(
        ("Sun",swe.SUN),("Moon",swe.MOON),("Jupiter",swe.JUPITER),
        ("Mars",swe.MARS),("Saturn",swe.SATURN),
        ("Venus",swe.VENUS),("Mercury",swe.MERCURY),
        ("Rahu_ascending_mean",swe.MEAN_NODE),
        ("Ketu_apogee_mean",swe.MEAN_APOG)
    )
    return {name:swe.calc_ut(jd,obj,swe.FLG_MOSEPH)[0][0]%360
            for name,obj in names}

def test():
    assert ANCHOR930==2061016
    assert julian_jdn(1113,1,14)==2127595
    assert julian_jdn(1113,1,15)==2127596
    assert julian_jdn(1268,8,6)==2184413
    assert julian_jdn(660,2,16)==1962169
    assert julian_jdn(660,2,18)==1962171
    jan14=julian_jdn(1113,1,14)
    jan15=julian_jdn(1113,1,15)
    aug6=julian_jdn(1268,8,6)
    assert ganzhi(jan14)=="戊申"
    assert ganzhi(jan15)=="己酉"
    assert ganzhi(aug6)=="丙午"
    assert [WEEKDAY[j%7] for j in [jan14,jan15,aug6]]==[
        "Tuesday","Wednesday","Monday"]
    assert gregorian_jdn(1113,1,21)==jan14
    assert gregorian_jdn(1113,1,22)==jan15
    assert gregorian_jdn(1268,8,13)==aug6
    accrued1113=165428
    accrued1268=222245
    assert aug6-jan14==56818
    assert accrued1268-accrued1113==56817
    # Difference between two elapsed counters is independent of ANY common
    # epoch and inclusive/exclusive convention. One offset cannot rescue BOTH.
    assert (accrued1268-accrued1113)-(aug6-jan14)==-1
    assert (accrued1268-accrued1113)==aug6-jan15
    print("HARD_EPOCH_FREE_NEGATIVE_CONTROL: 56817 written vs 56818 actual = -1 day")
    print("1113 RAW month=12/25 戊申 Tuesday (Jul14), paper converts to Wed Jul15 己酉")

    ep=julian_jdn(660,2,16)
    assert WEEKDAY[ep%7]=="Sunday"
    assert epoch_count(jan14,ep)==165427
    assert epoch_count(jan15,ep)==165428
    assert epoch_count(aug6,ep)==222245
    alt=julian_jdn(660,2,18)
    assert epoch_count(aug6,alt)==222243
    print("CANDIDATE_EPOCH Julian 660-02-16 JDN1962169 inclusive -> 1113 RAW 165427, alternative 165428, 1268 222245")
    print("EPOCH_COMPETITOR 660-02-18 Julian inclusive -> 1268 222243 (not 222245)")
    print("HISTORICAL_STATUS: Feb16 inferred conditional zero, not yet a primary Tang epoch record")
    # Both quoted Japanese natal manuscripts are different witnesses, but
    # their published transcriptions/dated birth conversions are not independent.
    assert 1268==1268 # edited year Bun'ei 5 戊辰; raw says '六' (textual variant)
    # This is the earlier global parameter comparator, not a new ancient witness.
    assert Fraction(83,76)-Fraction(71,65)==Fraction(-1,4940)
    assert Fraction(33,104)-Fraction(46,145)==Fraction(1,15080)
    print("GLOBAL_FAREY_J38 Jupiter -1/4940; Mercury +1/15080 years per synodic repetition")

    s14=sky_at_julian_local(1113,1,14)
    s15=sky_at_julian_local(1113,1,15)
    if s14 is None:
        print("SKY_BENCHMARK_UNRUN: optional pip install pyswisseph")
    else:
        assert abs(s14["Moon"]-228.09)<0.1
        assert abs(s15["Moon"]-240.75)<0.1
        assert 12.5<(s15["Moon"]-s14["Moon"])%360<12.9
        # Approximate projected Chinese 2025 article lodge longitude, not
        # a raw ancient longitude. DO NOT score an E3 manuscript-degree hit.
        approx_old_tail_lodge=245.08
        assert abs(s15["Moon"]-approx_old_tail_lodge)<abs(s14["Moon"]-approx_old_tail_lodge)
        print("SKY_SENSITIVITY Moon Jan14=%.3f Jan15=%.3f difference=%.3f°"%
              (s14["Moon"],s15["Moon"],(s15["Moon"]-s14["Moon"])%360))
        for k in ("Sun","Mercury","Jupiter","Mars","Venus","Saturn","Rahu_ascending_mean","Ketu_apogee_mean"):
            print("SKY",k,"Jul14",round(s14[k],3),"Jul15",round(s15[k],3))
    print("LIMIT: location hypothetical; ancient mansion boundaries & true Futian-li correction unknown.")
    print("PENDING: Western Xia 1094 original accrued-day witness; Persian Khitay zīj original numerical algorithm.")

if __name__=="__main__":
    test()
