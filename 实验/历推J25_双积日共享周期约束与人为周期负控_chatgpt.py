#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J25: P4071 two integers; ONE-period, ONE-phase ceil model with adversarial control.

This tests a numerical family, NOT a recovered P4071 algorithm or true ancient epochs.
All fixed dates use Julian calendar; all arithmetic is Fraction exact, stdlib only.
"""
from fractions import Fraction

N_ACC, N_CHOU = 22073, 15873
PERIODS = {
    "Dayan_anomalistic": Fraction(6701279, 243200),
    "Qintian_anomalistic": Fraction(198393, 7200),
    "modern_anomalistic": Fraction(2755455, 100000),
    "modern_synodic": Fraction(2953059, 100000),
    "modern_sidereal": Fraction(2732166, 100000),
    "modern_draconic": Fraction(2721222, 100000),
    "Qintian_node_rate": Fraction(195937, 7200),
    "adversarial_fitted_period": Fraction(6200, 225),
}

def julian_jdn(y, m, d):
    a = (14-m)//12
    yy, mm = y+4800-a, m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def ceil_rational(x):
    return -(-x.numerator // x.denominator)

def candidates(n, p):
    # Complete superset if 0<=c<P and n=ceil(kP+c):
    # n-1-P < kP <= n. Only k around n//P can occur.
    q=n//p
    return range(max(0,q-2), q+3)

def common_phase_models(a, b, p):
    """Solutions (k_a,k_b,lo,hi), common c in (lo,hi], 0<=c<P.
    hi==p is an exclusive upper cap; our actual solutions all have hi<p.
    """
    out=[]
    for ka in candidates(a,p):
        for kb in candidates(b,p):
            lo=max(Fraction(0), a-1-ka*p, b-1-kb*p)
            hi=min(p, a-ka*p, b-kb*p)
            if lo<hi:
                out.append((ka,kb,lo,hi))
    return out

def verify():
    birth=julian_jdn(930,10,3)
    assert birth==2061016
    epochs={
        "Jiuzhi_657": (657,3,20,99910),
        "Futian_660_Julian": (660,2,18,98845),
        "Futian_660_alt": (660,2,15,98848),
        "Kaiyuan_714_spring": (714,3,20,79091),
    }
    for key,(y,m,d,days) in epochs.items():
        assert birth-julian_jdn(y,m,d)==days
        assert days not in (N_ACC,N_CHOU)
    solutions={}
    for name,p in PERIODS.items():
        sols=common_phase_models(N_ACC,N_CHOU,p)
        solutions[name]=sols
        if "anomalistic" in name or "adversarial" in name:
            assert len(sols)==1,(name,sols)
            ka,kb,lo,hi=sols[0]
            assert (ka,kb)==(801,576)
            assert lo < 1 <= hi
            assert 0<hi-lo<=1
            assert ceil_rational(ka*p+1)==N_ACC
            assert ceil_rational(kb*p+1)==N_CHOU
        else:
            assert len(sols)==0,(name,sols)
    assert N_ACC-N_CHOU==6200
    p=PERIODS["Dayan_anomalistic"]
    q=PERIODS["Qintian_anomalistic"]
    assert 6200-225*p==Fraction(2089,9728)
    assert 6200-225*q==Fraction(7,32)
    fake=PERIODS["adversarial_fitted_period"]
    assert 576*fake+1==N_CHOU and 801*fake+1==N_ACC
    jiuzhi_apogee=Fraction(1,9)+Fraction(1,3600)
    romaka_apogee=Fraction(360*38100,1040953)-Fraction(360*110,3031)
    delta=(romaka_apogee-jiuzhi_apogee)*99910
    assert Fraction(34,100) < delta < Fraction(35,100)
    print("PASS J25 fixed 657/660/714 continuous-day alternatives: all != P4071 integers")
    print("PASS J25 conditional anomalistic fits: shared k=(801,576), c=1 day, ceil")
    for name in ("Dayan_anomalistic","Qintian_anomalistic","modern_anomalistic"):
        ka,kb,lo,hi=solutions[name][0]
        print("%s: c in (%.6f,%.6f] days; width %.6f" %
              (name,float(lo),float(hi),float(hi-lo)))
    print("PASS J25 four other lunar-cycle candidates cannot fit this restricted model")
    print("NEGATIVE: made-up P=6200/225 gives both exact integers; fitting != history")
    print("PASS J25 JiuZhi/Romaka high-moon rate 99910-day difference %.6f deg" % float(delta))
    print("UNRESOLVED: historical 801/576 epochs, true c, rounding, 實仇 semantics")

if __name__=="__main__":
    verify()
