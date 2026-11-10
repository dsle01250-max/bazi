#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J20: Diplomatic transcription annotation + pure Julian/Gregorian calendar controls.
No OCR; SOURCE_WORD is manually checked against P4071r1 and Isahaya/Lin 2017.
Python stdlib only; model hypotheses are falsified, NOT refit to match counts.
"""
from fractions import Fraction
SOURCE_WORD = "實仇日"  # P4071r1 1a column 6, Isahaya and Lin (2017), p157
MISREADING = "實泛日"  # Later scholarly reading, NOT established original word
def jdn_julian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083
def jdn_gregorian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045
def julian_from_jdn(j):
    c=j+32082
    yy=(4*c+3)//1461
    dd=c-(1461*yy)//4
    mm=(5*dd+2)//153
    d=dd-(153*mm+2)//5+1
    m=mm+3-12*(mm//10)
    y=yy-4800+mm//10
    return y,m,d
def verify():
    assert SOURCE_WORD!=MISREADING
    n1,n2=22073,15873
    assert n1-n2==6200
    birth=jdn_julian(930,10,3)
    colophon=jdn_julian(975,1,25)
    futian_style=jdn_julian(660,2,18)
    assert (birth,colophon,futian_style)==(2061016,2077201,1962171)
    assert colophon-birth==16185
    assert (colophon-birth)-n2==312
    assert birth-futian_style==98845
    assert (birth-futian_style)-n1==76772
    assert 16169-n2==296  # scholarly Jiuzhi comparison; not independently recovered here
    assert julian_from_jdn(birth-n1)==(870,4,28)
    assert julian_from_jdn(birth-n2)==(887,4,19)
    # Explicitly distinguish proleptic Gregorian and historical Julian style.
    assert jdn_gregorian(660,2,18)==jdn_julian(660,2,15)
    assert jdn_julian(660,2,18)-jdn_gregorian(660,2,18)==3
    assert birth-jdn_julian(660,2,15)==98848
    p=27+Fraction(1685,3040)+Fraction(79,3040*80)
    q=Fraction(198393,7200)
    assert 6200-225*p==Fraction(2089,9728)
    assert 6200-225*q==Fraction(7,32)
    print("PASS J20: primary term 實仇日 != unconfirmed 實泛日")
    print("PASS J20: 16185-15873=312; 98845-22073=76772; 16169-15873=296")
    print("PASS J20: 660 Gregorian Feb18 = Julian Feb15, not Julian Feb18")
    print("PASS J20: 6200 near 225 anomalistic months is arithmetic, not historical algorithm")
if __name__=="__main__":
    verify()
