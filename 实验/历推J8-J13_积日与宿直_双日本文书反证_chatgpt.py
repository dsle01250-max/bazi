#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J8-J13 date and modular arithmetic: standard-library reproducibility checks."""
from fractions import Fraction
def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083
def gregorian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045
def julian_from_jdn(n):
    c=n+32082
    dd=(4*c+3)//1461
    ee=c-(1461*dd)//4
    mm=(5*ee+2)//153
    day=ee-(153*mm+2)//5+1
    month=mm+3-12*(mm//10)
    year=dd-4800+mm//10
    return year,month,day
def test():
    assert julian_jdn(930,10,3)==2061016
    assert gregorian_jdn(2026,10,18)==2461332
    assert (2461332-2061016)==400316 and 400316%28==0
    assert julian_jdn(714,2,19)-julian_jdn(657,3,20)==20790
    assert tuple(20790%m for m in (7,60,28,210))==(0,30,14,0)
    assert all(420%m==0 for m in (7,28,60))
    A=Fraction(18*30+26)+Fraction(41,60)
    B=Fraction(1*30+13)+Fraction(45,60)
    assert A%360==Fraction(206*60+41,60)
    assert (A-B)%360==Fraction(162*60+56,60)
    assert (Fraction(401,3600)*20790)%360==Fraction(6231,40)
    p=27+Fraction(1685,3040)+Fraction(79,3040*80)
    assert 6200-225*p==Fraction(2089,9728)
    a15=julian_jdn(1113,1,15)
    a14=julian_jdn(1113,1,14)
    b=julian_jdn(1268,8,6)
    assert (a15,a14,b)==(2127596,2127595,2184413)
    assert julian_from_jdn(a15-165428)==(660,2,15)
    assert julian_from_jdn(a14-165428)==(660,2,14)
    assert julian_from_jdn(b-222245)==(660,2,15)
    assert 222245-165428==56817
    assert b-a15==56817 and b-a14==56818
    print("PASS: exact integer relations; Japanese source 1113 date has 1-day conflict")
if __name__=="__main__":
    test()
