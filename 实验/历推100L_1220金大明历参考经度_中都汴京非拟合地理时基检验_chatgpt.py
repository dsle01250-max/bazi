#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推100L: Jin Daming 1220 eclipse timing vs Samarkand, conditional longitude baselines.

Inputs: 97/98L frozen old Jin formula, 99L electronic 1258/2615 conditional,
1220-06-17 Fred Espenak EclipseWise: greatest UT1 17:36:02.3
modern coordinates as explicitly *proxy site-centroids*, NOT observatory sites:
 Beijing 116.39723 E, Kaifeng 114.30742 E, Samarkand NGA 66.959722 E.

IMPORTANT:
- Ancient 01:44 is a mechanical uniform-day projection, not historically verified
  LMST or the historical literal meaning of 子正.
- 『金史』21 Jin-era recalibration 1171/1181 in Zhongdu; 1214 capital Kaifeng.
- 『諸家曆象集』vol2 citing 郭守敬传: old 大明曆 solar-rise/set/day-night ke
  based on Bianjing. This supports *latitudinal solar tables*, but does NOT by
  itself prove the eclipse time longitude zero was also Bianjing.
- No GPS timezone, no modern UTC+8, no fitted longitude, no NASA-derived
  ancient calendar coefficients.
- Reference source URLs and research distinctions in corresponding 100L memo.

Standard library fractions; author ChatGPT-Web 2026-11-08.
"""
from fractions import Fraction as Q

D = Q(5230)
YEAR = Q(88639656+40)
Y = Q(1910224)
L = Q(154445)
WINTER = YEAR*Y
M0 = WINTER-WINTER%L
MEAN = M0+6*L+L/2
P_TURN = Q(144110)+Q(6066,10000)
TURN_REM = (MEAN%P_TURN)%D
SUMMER_REM = ((MEAN-WINTER) % (Y/24))%D
SUN = (Q(194864,10000)
       +(Q(194864,10000)-Q(19,100))
       +(Q(194864,10000)-2*Q(19,100))*SUMMER_REM/D)
MOON = Q(1479)+Q(309)*TURN_REM/D
MOON_ECLIPSE_MAG=(Q(5100)-
   ((MEAN%(Q(142319)+Q(9368,10000)))-SUN+MOON*10/127))/340
assert 2<MOON_ECLIPSE_MAG<Q(21,10)

BEIJING = Q(11639723,100000)
KAIFENG = Q(11430742,100000)
SAM = Q(66959722,1000000)
MODERN_UT1 = Q(17*3600+36*60)+Q(23,10)
JD_HISTORIC_DAY_1220_06_17 = 0   # arbitrary baseline for midnight, not absolute JD

def ancient_clock_second(speed=1258):
    """97/98L historical algorithm *conditional* textual table variant."""
    raw = MEAN%D+Q(1337)*(MOON-SUN)/Q(speed)
    fan = raw % D
    assert 0<fan<D/4
    corrected = fan + Q(4,100000)*fan*fan
    return corrected*86400/D

def pred_utc(ref_east_deg, speed=1258):
    """Ancient 'next day' local 01:44 -> UT on previous calendar day.
    Only VALID if Jin date anchor and mean-solar local clock coincide.
    """
    return 86400+ancient_clock_second(speed)-Q(ref_east_deg)*240

def local_seconds(utc,east_deg):
    return utc+240*Q(east_deg)

def hms(t):
    t=float(Q(t))
    day=int(t//86400)
    remainder=t-day*86400
    hour=int(remainder//3600)
    minute=int((remainder-hour*3600)//60)
    sec=remainder-hour*3600-minute*60
    suffix={-1:"previous day ",0:"",1:"next day "}.get(day,f"{day:+d} days ")
    return f"{suffix}{hour:02d}:{minute:02d}:{sec:05.2f}"

def minutes(x):
    return float(x/60)

def run():
    assert TURN_REM==Q(4989099,2500)
    assert SUMMER_REM==Q(7773,2)
    assert Q(378)<ancient_clock_second()*D/86400<Q(380)
    assert Q(0)<MOON_ECLIPSE_MAG<Q(21,10)
    actual_sam=local_seconds(MODERN_UT1,SAM)
    assert hms(actual_sam)=="22:03:52.63"

    print("DATE: Julian 1220-06-17 modern NASA/EclipseWise;")
    print("Jin conditional next-day [local] max:",hms(86400+ancient_clock_second()))
    print("Modern UT1:",hms(MODERN_UT1),"Samarkand LMT:",hms(actual_sam))
    print("Scenarios are pre-chosen by capital history and text, NOT by lunar eclipse fit:")
    sites=[
        ("Zhongdu Beijing-modern-centroid-proxy",BEIJING),
        ("Kaifeng Bianjing-modern-centroid-proxy",KAIFENG),
    ]
    for name,lon in sites:
        old_utc=pred_utc(lon)
        old_sam=local_seconds(old_utc,SAM)
        observed_ref=local_seconds(MODERN_UT1,lon)
        delta=old_utc-MODERN_UT1
        print(f"\n{name}; east={float(lon):.6f}")
        print("  old forecast UT1-proxy:",hms(old_utc))
        print("  old forecast Samarkand LMT:",hms(old_sam))
        print("  modern actual in reference LMT:",hms(observed_ref))
        print("  old minus modern actual:",round(minutes(delta),6),"minutes")
        # exact cancellation of destination site; target longitude cannot resolve
        for target in (SAM,Q(80),Q(0),Q(120)):
            assert (local_seconds(old_utc,target)
                    -local_seconds(MODERN_UT1,target))==delta

    # Explicit NOT historically sourced bounds to expose location sensitivity;
    # no claim that these are ancient observatory coordinates.
    for name,low,high in [
        ("Beijing-city-illustrative",Q(11630,100),Q(11650,100)),
        ("Kaifeng-city-illustrative",Q(11420,100),Q(11445,100)),
    ]:
        errs=[minutes(pred_utc(l)-MODERN_UT1) for l in (high,low)]
        assert errs[0]<errs[1]
        print(name,"arbitrary ±city bounds residual minutes:",[round(x,6) for x in errs])
    # The 'fitting longitude' is explicitly calculated only as diagnostic
    # against post-hoc adjustment; should NOT be adopted as history.
    longitude_zero=(86400+ancient_clock_second()-MODERN_UT1)/240
    assert longitude_zero > Q(120)
    print("\nReverse-fit longitude for zero residual (FORBIDDEN as inference):",
          round(float(longitude_zero),6),"degE")
    print("A hypothetical 15-minute unknown ancient time-origin offset changes")
    print("each predicted-minus-modern residual by exactly 15 minutes.")
    print("The original Jin calendar's eclipse time-reference point is UNKNOWN.")
    print("Old Jin solar table Bianjing-base text does not uniquely identify")
    print("the absolute eclipse time origin. Keep separate inputs.")

    print("\nElectronic variant speed=1158 (NOT original-print verified):")
    for name,lon in sites:
        p=pred_utc(lon,1158)
        print(" ",name,"Samarkand:",hms(local_seconds(p,SAM)),
              "residual:",round(minutes(p-MODERN_UT1),6),"min")
        assert minutes(p-MODERN_UT1)>60

    print("\nPASS fractional longitude calculation, day-rollover,")
    print("destination cancellation, baseline/variant sensitivity.")
    print("NOT PASS historical Jin longitude zero, timezone/mean-vs-true-sun,")
    print("or independent imprint verification of 1258/2615.")
if __name__=="__main__":
    run()
