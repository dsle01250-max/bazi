#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推82：7/228月闰旋转负控；缅甸1242年avoman实算。
九执：唐开元占经卷104。缅甸：Gislen 2018；Gislen & Eade 2019。
数学E1，不冒充657年古历实际闰月/月名或跨文明传承证据。
"""
from math import gcd

def leap(m,c=132):
    return (7*m+c)//228

def trigger(c):
    return [m for m in range(1,229) if leap(m,c)>leap(m-1,c)]

def rotate(ys,s):
    return sorted((y-1+s)%19+1 for y in ys)

def anchored_years(a):
    return [y for y in range(19)
            if leap(12*(y+1)+a,0)>leap(12*y+a,0)]

def avoman(y):
    m0=12*y+4
    q=leap(m0,0)
    t=(m0+q)*30+14
    return m0,q,t,(11*t+650)%703

def test():
    ms=trigger(132)
    ys=sorted({(m-1)//12+1 for m in ms})
    assert ms==[14,47,79,112,144,177,210]
    assert ys==[2,4,7,10,12,15,18]
    maka=[2,5,7,10,13,15,18]
    arak=[2,5,8,10,13,16,18]
    bab=[3,6,8,11,14,17,19]
    assert anchored_years(4)==maka and anchored_years(1)==arak
    assert rotate(ys,3)==maka
    assert rotate(ys,6)==arak
    assert rotate(ys,15)==bab
    assert (7*7*12)%228==132
    assert avoman(1242)==(14908,457,460964,515)
    assert [avoman(y)[-1] for y in [1240,1242,1245,1248]]==[701,515,71,330]
    assert 515<701 and 71<515 and 330>71
    assert (235*30*11)%703==220 and gcd(220,703)==1
    assert avoman(1261)[-1]==32
    for y in [1240,1242,1245,1248]:
        assert avoman(y+19)[-1]==(avoman(y)[-1]+220)%703
        assert avoman(y+19*703)[-1]==avoman(y)[-1]
    assert (638-505,657-638,657-505)==(133,19,152)
    print("Tang nominal leap months",ms,"count years",ys)
    print("Rotation 3/6/15: Makaranta / Arakanese / Babylonian all 7/7")
    print("Makaranta y1242:",avoman(1242),"published avoman 515")
    print("Earlier/later avoman:",[(y,avoman(y)[-1]) for y in
                                   [1240,1242,1245,1248,1261]])
    print("19yr avoman shift 220 mod703; full period 13357yr")
    print("PASS conditional E1. No actual Chinese named leap-month validation.")

if __name__=="__main__":
    test()
