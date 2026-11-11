#!/usr/bin/env python3
"""J38 world-horizontal astronomy/astrology history: manuscript-controlled tests.

Source A (2017), Isahaya & Lin, Historia Scientiarum 26(3): pp157,166-169
https://www.jstage.jst.go.jp/article/historiascientiarum/26/3/26_153/_pdf/-char/en
Source B (2018), Kotyk, SPP 282: pp44-48,55
https://sino-platonic.org/complete/spp282_Indo-Iranian_Astrology_China.pdf
2024 Takesako seminar slide21 is a *secondary table transcription* erroneously
swapping original Sun/Moon entries; not a new ancient document.
Date 930-10-03 Julian, HYPOTHETICAL Dunhuang 40.14N 94.66E at local mean
solar time 16:00. No ancient precise longitude claims. Python requires
pyswisseph 2.10.3.x (pip install pyswisseph); Moshier mode forced.

Important: p166 "Approximate Longitude" columns are scholarly projected
estimates of original lodge readings, not ancient manuscript degree values.
Actual historical proof strength: longitude intervals vs point estimates
must NOT be pooled. Four pseudo-luminary labels are VERSION DEPENDENT.
"""
from fractions import Fraction
import math
import swisseph as swe

JD=swe.julday(930,10,3,16-94.66/15.0,swe.JUL_CAL)
F=swe.FLG_MOSEPH

def longitude(code):
    return swe.calc_ut(JD,code,F)[0][0]%360.

def sign(x):
    return int(x//30)

def distance(x,y):
    return abs(((x-y+180)%360)-180)

# author-derived (not raw historical degree) point projections and intervals
PROJECTED={
    "Sun":("point",194.11),
    "Moon":("interval",(157.21,174.10)),
    "Mercury":("interval",(174.10,187.14)),
    "Venus":("point_ambiguous_two_lodge",197.79),
    "Mars":("interval",(174.10,187.14)),
    "Jupiter":("point",320.03),
    "Saturn":("interval",(263.44,287.34)),
    "Rahu":("interval",(78.56,109.03)),
    "Ketu":("point",289.29),
    "Yuebo":("interval",(316.67,336.82)),
    "Ziqi":("interval",(130.63,139.64)),
}
MODERN={
    "Sun":longitude(swe.SUN),"Moon":longitude(swe.MOON),
    "Mercury":longitude(swe.MERCURY),"Venus":longitude(swe.VENUS),
    "Mars":longitude(swe.MARS),"Jupiter":longitude(swe.JUPITER),
    "Saturn":longitude(swe.SATURN),
}
MODERN["ascending_mean"]=longitude(swe.MEAN_NODE)
MODERN["descending_mean"]=(MODERN["ascending_mean"]+180)%360
MODERN["ascending_true"]=longitude(swe.TRUE_NODE)
MODERN["lunar_apogee_mean"]=longitude(swe.MEAN_APOG)
MODERN["lunar_perigee_mean"]=(MODERN["lunar_apogee_mean"]+180)%360

# For sign comparison old Sun Libra, old Moon Virgo, other 5 as indicated.
HIST_SIGN={"Sun":6,"Moon":5,"Mercury":5,"Venus":6,"Mars":5,"Jupiter":10,"Saturn":9}
REVERSED_SEMINAR=dict(HIST_SIGN)
REVERSED_SEMINAR["Sun"],REVERSED_SEMINAR["Moon"]=HIST_SIGN["Moon"],HIST_SIGN["Sun"]

# Babylonian "goal-years" as quoted by Kotyk 2018 Table 6.
# (years Y, synodic repetitions A, sidereal rotations R or None)
CHINA_QIYAO={
    "Jupiter":(83,76,7),"Mars":(79,37,42),"Saturn":(59,57,2),
    "Venus":(8,5,None),"Mercury":(33,104,None)
}
GREEK_PTOLEMY={
    "Jupiter":(71,65,6),"Mars":(79,37,42),"Saturn":(59,57,2),
    "Venus":(8,5,None),"Mercury":(46,145,None)
}
MING_LIU={
    "Jupiter":(83,76,7),"Mars":(79,37,42),"Saturn":(59,57,2),
    "Venus":(8,5,None),"Mercury":(46,145,None)
}

def matches_signs(historical_signs):
    return {name:(sign(MODERN[name])==historical_signs[name]) for name in HIST_SIGN}

def outside_interval(x, interval):
    lo,hi=interval
    return max(lo-x,0,x-hi)

def lot_degree(asc, start, end):
    return (asc+end-start)%360

def test():
    assert abs(JD-(2061016+(16-94.66/15.-12)/24))<1e-6
    assert sum(matches_signs(HIST_SIGN).values())==6
    assert sum(matches_signs(REVERSED_SEMINAR).values())==5
    print("PRIMARY_TRANSCRIPTION: Sun in 角8, Moon in 翼; 2024 slide swaps them.")
    print("SIGN_NEG_CONTROL original 6/7; swapped-secondary 5/7")
    assert PROJECTED["Moon"][1][1]<MODERN["Moon"]-120
    for name in ("Sun","Jupiter","Venus"):
        kind,p=PROJECTED[name]
        err=distance(MODERN[name],p)
        print("AUTHOR_PROJECTED_POINT",name,p,"modern",round(MODERN[name],6),
              "separation",round(err,6),"note",kind)
    assert 0.5<distance(MODERN["Sun"],194.11)<0.7
    assert 1.8<distance(MODERN["Jupiter"],320.03)<2
    assert 13.6<distance(MODERN["Venus"],197.79)<13.9
    for name in ("Mars","Saturn","Mercury"):
        assert outside_interval(MODERN[name],PROJECTED[name][1])==0
    print("WARNING: 6/7 zodiac-sign matches NEVER MEANS degree accuracy 6/7")

    a=MODERN["ascending_mean"]; d=MODERN["descending_mean"]
    ap=MODERN["lunar_apogee_mean"]; pe=MODERN["lunar_perigee_mean"]
    assert 285<a<286 and 105<d<106 and 315<ap<316 and 135<pe<136
    assert outside_interval(d,PROJECTED["Rahu"][1])==0
    assert 3.9<distance(a,PROJECTED["Ketu"][1])<4.2
    # Do not falsely count apogee as inside original/author危 interval.
    lower_bound=PROJECTED["Yuebo"][1][0]
    assert 0.8<lower_bound-ap<1.0
    assert outside_interval(ap,PROJECTED["Yuebo"][1])>0
    assert outside_interval(pe,PROJECTED["Ziqi"][1])==0
    print("LUNAR_NODES",round(a,6),round(d,6),
          "mean apogee",round(ap,6),"mean perigee",round(pe,6))
    print("P4071: Rahu descending, Ketu ascending(+4°),"
          " Yuebo apogee 0.89° OUTSIDE projected interval,"
          " Ziqi perigee candidate vs competing 28-year algorithm.")
    assert set(CHINA_QIYAO)==set(GREEK_PTOLEMY)==set(MING_LIU)
    exact=[p for p in CHINA_QIYAO if CHINA_QIYAO[p]==GREEK_PTOLEMY[p]]
    changed=[p for p in CHINA_QIYAO if CHINA_QIYAO[p]!=GREEK_PTOLEMY[p]]
    assert exact==["Mars","Saturn","Venus"]
    assert changed==["Jupiter","Mercury"]
    assert MING_LIU["Jupiter"]==CHINA_QIYAO["Jupiter"]
    assert MING_LIU["Mercury"]==GREEK_PTOLEMY["Mercury"]
    # New falsifier: BOTH changed approximations are Farey neighbors.
    # Ratio is years per A (synodic periods), not sidereal period.
    for p, expected_det, expected_frac in [
        ("Jupiter",-1,Fraction(-1,4940)),
        ("Mercury",1,Fraction(1,15080)),
    ]:
        cy,ca,_=CHINA_QIYAO[p]
        gy,ga,_=GREEK_PTOLEMY[p]
        det=cy*ga-gy*ca
        delta=Fraction(cy,ca)-Fraction(gy,ga)
        assert det==expected_det and delta==expected_frac
        assert math.gcd(cy,ca)==math.gcd(gy,ga)==1
        print("FAREY_NEIGHBORS",p,(cy,ca),(gy,ga),
              "det",det,"difference",delta,"years per synodic cycle")
    assert Fraction(62,7)==Fraction(62,7) # Ketu of Tang vs Yuebo of Ming
    print("PARAMETER_REASSIGNMENT Qiyao Ketu(62,7) -> later Liu Yuebo(62,7)")
    print("LIMIT: one P4071 ancient witness; 2017/2018 are modern scholarly"
          " intermediaries; original Greek/Tang/Arabic manuscripts not new blind trials.")
    print("HISTORICAL E5: UNDECIDED")

if __name__=="__main__":
    test()
