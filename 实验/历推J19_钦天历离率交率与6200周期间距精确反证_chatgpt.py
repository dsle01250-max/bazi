#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J19: exact historical-period competition and cross-recension internal audit.
Python stdlib only. No ephemeris, no posthoc origin claim. Run python <this file>.
"""
from fractions import Fraction
TONG=7200
DAYAN=27+Fraction(1685,3040)+Fraction(79,3040*80)
QINTIAN_LI_RATE=Fraction(198393,TONG)
QINTIAN_LI_CE=27+Fraction(3993,TONG)
QINTIAN_JIAO_RATE=Fraction(195937,TONG)
QINTIAN_JIAO_CE=27+Fraction(1527,TONG)
def closest_repeat(days, period):
    # round works on Fraction with integer tie rule
    n=round(Fraction(days)/period)
    return n,Fraction(days)-n*period
def test():
    assert 22073-15873==6200
    assert 27*TONG+3993==198393 and 17*TONG+3993==126393
    assert QINTIAN_LI_CE==QINTIAN_LI_RATE
    assert 27*TONG+1527==195927
    assert 195937-(27*TONG+1527)==10
    assert QINTIAN_JIAO_RATE-QINTIAN_JIAO_CE==Fraction(1,720)
    # P4071 near 225 anomalistic months in at least TWO distinct historical canons:
    assert closest_repeat(6200,DAYAN)==(225,Fraction(2089,9728))
    assert closest_repeat(6200,QINTIAN_LI_RATE)==(225,Fraction(7,32))
    assert 5 < float(abs(225*QINTIAN_LI_RATE-225*DAYAN)*1440) < 6
    # The two preserved versions of the nodal constant still fail a close integer repeat.
    for period in (QINTIAN_JIAO_RATE,QINTIAN_JIAO_CE):
        n,err=closest_repeat(6200,period)
        assert n==228 and abs(float(err))>4
        # Qin '入交泛日' is a reduced cyclic output, not an unreduced 15873 days.
        assert period < 28 and 15873 > period
    # Historical Qin solar clock: 7200 total parts, each 72 parts per ke.
    assert TONG//72 == 100
    assert 48*72==3456 and 52*72==3744
    assert 48*72+52*72 == TONG
    assert (TONG-3456)//2==1872 # conditional symmetric noon, not ancient witnessed values
    print("PASS J19: Dayan vs Qin anomalistic 6200 residuals",float(closest_repeat(6200,DAYAN)[1]),float(closest_repeat(6200,QINTIAN_LI_RATE)[1]))
    print("PASS J19: Li-ce 17->27 closure; Jiao rate-ce discrepancy exactly 10 parts")
    print("PASS J19: node period is not 6200-day integer repeat; 48/52 ke Qin unit mapping")

if __name__=="__main__":
    test()
