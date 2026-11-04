#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""古四分术及后汉四分历算位与象数化：精确有理数阳/阴性控制。
核证：《后汉书·律历志》《宋书》、卦气六日七分、邵雍元会运世；
      不推定卦气必直接取自公元85年后汉版本，不指认具体传播路线。
"""
from fractions import Fraction as F

def test():
    solar=F(1461,4)
    lunar=F(27759,940)
    assert solar==F(365,1)+F(1,4)
    assert lunar==F(29,1)+F(499,940)
    assert 19*solar==235*lunar==F(27759,4)
    assert 76*solar==940*lunar==27759
    assert 20*27759==555180
    assert 555180%60==0
    assert 3*555180==F(4560)*solar==1665540
    assert 19*4*20*3==4560

    hex_year=60*(F(6)+F(7,80))
    assert hex_year==solar
    assert 5*(F(73)+F(5,100))==solar
    assert 6*(F(60)+F(175,200))==solar

    shao=12*30*12*30
    assert shao==129600 and shao%19==1 and shao%4560==1920

    jiuzhi_lunar=F(20760,703)
    assert jiuzhi_lunar!=lunar
    assert 19*F(235,19)*jiuzhi_lunar==235*jiuzhi_lunar
    diffsec=(lunar-jiuzhi_lunar)*86400
    assert 23<diffsec<24
    assert 90 < 235*diffsec/60 < 92

    print("Han 四分 solar:",solar,"lunar:",lunar,"76y civil days:",27759)
    print("六日七分 × 60 exact 365¼:",hex_year)
    print("五运／六气 equal division:",solar/5,solar/6)
    print("Shao 一元",shao,"mod 19:",shao%19,"mod 4560:",shao%4560)
    print("Han 四分 vs 唐九执 lunar month Δ seconds:",float(diffsec))
    print("19-year 235-month Δ minutes:",float(235*diffsec/60))
    print("PASS mathematical relations; direct historical derivation not established.")

if __name__=="__main__":
    test()
