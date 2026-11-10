#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J18 P.4071: 6200-day anomalistic near-repeat and conditional daylight Ke.
Standard-library tests always run. Optional Swiss Ephemeris reruns ancient solar
longitude, obliquity and daylight. Hypotheses are not historical attribution.
"""
import math
from fractions import Fraction

def dayke(declination, latitude, sunrise_altitude=-0.833):
    r=math.radians
    dd,phi,h0=map(r,[declination, latitude, sunrise_altitude])
    cosh=(math.sin(h0)-math.sin(phi)*math.sin(dd))/(math.cos(phi)*math.cos(dd))
    return (2*math.degrees(math.acos(cosh))/15) * 100/24

def delta_from_ecliptic(lam, eps):
    return math.degrees(math.asin(math.sin(math.radians(lam))*math.sin(math.radians(eps))))

def run():
    n1,n2=22073,15873
    assert n1-n2 == 6200
    assert tuple(6200 % k for k in (7,60,28)) == (5,20,12)
    p=Fraction(27)+Fraction(1685,3040)+Fraction(79,3040*80)
    r=Fraction(6200)-225*p
    assert p==Fraction(6701279,243200)
    assert r==Fraction(2089,9728)
    assert 0.2147 < float(r) < 0.2148
    assert 2.80 < float(r/p)*360 < 2.81
    assert abs(float((Fraction(n1)%p)-(Fraction(n2)%p))-float(r)) < 1e-9
    # Frozen ephemeris fixtures: historical Julian dates, Swiss/Moshier
    # tropical geocentric Sun at 12UT, NOT actual 10th-century observation.
    dec_birth=delta_from_ecliptic(194.8122430794,23.5785231088)
    dec_colophon=-17.64
    assert abs(dec_birth+5.86946145)<0.01
    assert 47.5 < dayke(dec_birth,38) < 48.5
    assert 42.0 < dayke(dec_colophon,38) < 43.5
    assert abs(dayke(dec_birth,38)-48.033)<0.015
    assert abs(dayke(dec_colophon,38)-42.643)<0.03
    assert 47.0 < dayke(dec_birth,38,0.0) < 47.8
    print("E1 PASS: P=%.11f d, 6200-225P=%.9f d, apsidal phase %.6f degrees"%(float(p),float(r),float(r/p)*360))
    print("E1 conditional solar day: 930 Oct3 38N %.3f ke; 975 Jan25 38N %.3f ke"%(dayke(dec_birth,38),dayke(dec_colophon,38)))
    print("WARNING: sunrise assumption -0.833deg and copied-date alignment do not prove the ancient algorithm.")

if __name__=="__main__":
    run()
