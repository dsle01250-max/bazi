#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理71：唐《九执历》/印度《Khaṇḍakhādyaka》六节点文献指纹，
以及花剌子米太阳赤纬比例式的预注册竞争模型（2026-11-04）。

说明：Arabic entries printed below are PREDICTIONS of a modern reconstruction
of Chabás & Goldstein 2012 p.66, not readings from al-Khwārizmī's original table.
The Sanskrit source is a later textual witness (composition normally dated 665 CE);
it cannot be assumed to be the direct source of the 657-epoch Chinese calculation.
No ephemerides, manuscript emendation, or geographical precession are fitted.
"""
from math import asin, degrees, floor, radians, sin

ANGLES=tuple(range(0,91,15))
CHINESE_SOLAR_INCREMENTS=(35,32,27,22,13,5)
CHINESE_LUNAR_INCREMENTS=(77,71,61,47,30,10)
# Subbarayappa (ed.) Indian Astronomy: A Source Book, print p.133,
# online scan p.177, transcribing Brahmagupta KK I.1.16-20
SANSKRIT_SOLAR_CUM=(0,35,67,95,116,129,134)
SANSKRIT_LUNAR_CUM=(0,77,148,209,256,286,296)
# Formula as reconstructed by Chabás & Goldstein (2012), p.66:
# al-Khwarizmi solar equation = max(134') × δ(k)/ε, ε=23;51°
ARAB_SOLAR_MAX_ARCMIN=134
OBLIQUITY=23+51/60

def cumulative(increments):
    x=0
    r=[x]
    for y in increments:
        x+=y
        r.append(x)
    return tuple(r)

def rounded(x): # half-up; none of our seven test points is near an exact half
    return floor(x+0.5)

def arabic_formula_pred(theta):
    delta=degrees(asin(sin(radians(OBLIQUITY))*sin(radians(theta))))
    return ARAB_SOLAR_MAX_ARCMIN*delta/OBLIQUITY

def verify():
    tang_sun=cumulative(CHINESE_SOLAR_INCREMENTS)
    tang_moon=cumulative(CHINESE_LUNAR_INCREMENTS)
    assert tang_sun==(0,35,67,94,116,129,134)
    assert tang_moon==SANSKRIT_LUNAR_CUM
    assert SANSKRIT_SOLAR_CUM==(0,35,67,95,116,129,134)
    assert sum(a==b for a,b in zip(tang_sun,SANSKRIT_SOLAR_CUM))==6
    assert sum(a==b for a,b in zip(tang_moon,SANSKRIT_LUNAR_CUM))==7
    assert tuple(a-b for a,b in zip(tang_sun,SANSKRIT_SOLAR_CUM))==(0,0,0,-1,0,0,0)

    # The minute is redistributed across adjacent 30-45° and 45-60° segments.
    sanskrit_deltas=tuple(SANSKRIT_SOLAR_CUM[i]-SANSKRIT_SOLAR_CUM[i-1] for i in range(1,7))
    assert sanskrit_deltas==(35,32,28,21,13,5)
    assert tuple(CHINESE_SOLAR_INCREMENTS[i]-sanskrit_deltas[i] for i in range(6))==(0,0,-1,1,0,0)

    # Independent Arabic algorithm witness from 2012; minute-rounded
    # PREDICTIONS, NOT independently transcribed Arabic manuscript values.
    arab_raw=tuple(arabic_formula_pred(a) for a in ANGLES)
    arab_pred=tuple(rounded(c) for c in arab_raw)
    assert arab_pred==(0,34,66,93,115,129,134)
    assert tuple(tang_sun[i]-arab_pred[i] for i in range(7))==(0,1,1,1,1,0,0)

    # Sin-shaped control for textual integer rows:
    ideal_sun=tuple(rounded(134*sin(radians(a))) for a in ANGLES)
    ideal_moon=tuple(rounded(296*sin(radians(a))) for a in ANGLES)
    assert ideal_sun==SANSKRIT_SOLAR_CUM
    assert ideal_moon==SANSKRIT_LUNAR_CUM
    assert max(abs(tang_sun[i]-ideal_sun[i]) for i in range(7))==1

    print("angle | Tang Sun | Sanskrit Sun | Tang/India Moon |")
    print("      | Arabic formula projection (NOT manuscript transcription)")
    for a,t,i,m,p in zip(ANGLES,tang_sun,SANSKRIT_SOLAR_CUM,tang_moon,arab_pred):
        print(f"{a:>5} | {t:>8} | {i:>12} | {m:>15} | {p:>8}")
    print("India source vs Tang: 11/12 nonzero entries identical, remaining 1' at 45 degrees")
    print("Arabic solar formula predicts 34,66,93,115,129,134 arcmin on 15-degree grid")
    print("PASS E1 textual arithmetic and algorithm-comparison; E3 historical lunar/eclipse blind test NOT done.")

if __name__=="__main__":
    verify()
