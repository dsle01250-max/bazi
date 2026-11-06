#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推46：元明→朝鲜《七政算外篇》已见真实的8861日换元与太阳平黄经相位补偿。

E1: 原文日期与古太阳年/阴历年/岁余常数的整数、分数复核。
E2: 《世宗实录·七政算外篇》原文与竹迫忍《回回暦法による食計算法と星表について》注8。
E3: 独立天象盲测、元21年异常是否传到汉/朝逐年表，目前尚未得证。

采用儒略历日期与现代JDN，仅作为统一日轴，不说古人使用现代JDN。
《七政算外篇》太阳中心行度「诸数皆起午正」，如校夜间天象必须另冻结时标。
"""
from fractions import Fraction

CIRCLE=360*3600
JUMP=8861
PHASE_KOREA=8*30*3600+26*3600+9*60+39
PHASE_CHINESE=-64 # 七政推步书中末行减1分4秒（依竹迫忍原文对校）
# 竹迫忍的每日日中行度59分8秒19.83微；60微=1秒
SOLAR_SPEED_SOURCE=Fraction(59*60+8,1)+Fraction(1983,100*60)
# 据30伊斯兰阴历年：29完整太阳周+1宫8°25′1″（度）
SOLAR_30Y_ARCSEC=29*CIRCLE+(30+8)*3600+25*60+1
SOLAR_SPEED_FROM_30Y=Fraction(SOLAR_30Y_ARCSEC,10631)

def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def signed_mod(delta,mod):
    r=delta%mod
    return r if r<=mod/2 else r-mod

def solar_position_arcsec(D,phase,speed):
    return (D*speed+phase)%CIRCLE

def main():
    # 真实历史日期校准，非把599历元年错认为598年4月12日实测立春。
    early=julian_jdn(598,4,12)
    hijri=julian_jdn(622,7,16)
    eclipse_case=julian_jdn(1447,9,10)
    assert (early,hijri,eclipse_case)==(1939579,1948440,2249827)
    assert hijri-early==JUMP==8861
    assert eclipse_case-early==310248
    assert eclipse_case-hijri==301387
    assert 310248-301387==JUMP

    # Korean solar year rule: 128y insert31 leap days. 848y (599→1447),
    # with floor((848+1)*31/128) =205; and the 周应342d +181d step.
    years=1447-599
    leap=((years+1)*31)//128
    assert (years,leap)==(848,205)
    assert years*365+leap==309725
    assert 309725+342==310067
    assert 310067+181==310248
    assert 365+Fraction(31,128)==Fraction(46751,128)
    assert Fraction(354,1)+Fraction(11,30)==Fraction(10631,30)
    assert 30*354+11==10631
    assert 128*365+31==46751

    # Exact manuscript phase values and astronomical angular speed.
    assert PHASE_KOREA==958179
    assert SOLAR_30Y_ARCSEC==29*CIRCLE+ (30+8)*3600+25*60+1
    assert abs(float(SOLAR_SPEED_FROM_30Y-SOLAR_SPEED_SOURCE))<.00006
    # Chinese (-64") and Korean (+8 signs 26°09′39") represent the
    # same mean-solar longitude once their civil day counts shift by +8861.
    delta_source=signed_mod(JUMP*SOLAR_SPEED_SOURCE+PHASE_KOREA-
                            PHASE_CHINESE,CIRCLE)
    delta_30y=signed_mod(JUMP*SOLAR_SPEED_FROM_30Y+PHASE_KOREA-
                         PHASE_CHINESE,CIRCLE)
    assert delta_source==Fraction(-879,2000) # -0.4395 arcsec
    assert abs(float(delta_30y)+.8941774057)<1e-8
    for D in (0,1,3,27,301387,10_000_000):
        china=solar_position_arcsec(D,PHASE_CHINESE,SOLAR_SPEED_SOURCE)
        korea=solar_position_arcsec(D+JUMP,PHASE_KOREA,SOLAR_SPEED_SOURCE)
        assert signed_mod(korea-china,CIRCLE)==delta_source

    # Historical 1447 worked example Chinese mean solar longitude.
    # Bamboo source: 177°22′44″ before -1′4″.
    raw=(177*3600+22*60+44)
    assert raw+PHASE_CHINESE==177*3600+21*60+40
    korea_equivalent=signed_mod(
        raw+JUMP*SOLAR_SPEED_SOURCE+PHASE_KOREA-(raw+PHASE_CHINESE),
        CIRCLE)
    assert korea_equivalent==delta_source

    # The same weekday residue can conceal DIFFERENT sexagenary phases.
    assert (JUMP%7,JUMP%60,JUMP%420)==(6,41,41)
    assert (2540%7,2540%60,2540%420)==(6,20,20)
    assert JUMP-2540==6321==903*7
    assert (JUMP-2540)%60==21
    # If D'=D+JUMP, weekday and sexagenary zero offsets must respectively
    # shift -6 mod7, -41 mod60 to label the SAME absolute historical day.

    # 21st lunar-year excess vs post-translation 5-year rule:
    # Only original SA source supplies consecutive years20=960",21=1069",
    # NOT Korean full year20/21 series. Thus no empirical step-transfer test.
    san_year20=960
    san_year21=1069
    assert san_year21-san_year20==109
    assert san_year21-(san_year20+49)==60
    # A single prose rule 4′ per five years does not identify a unique
    # annual rounding schedule or prove anything about carrying an error.
    print("PASS Julian epochs JDN 1939579/1948440/2249827, offset8861")
    print("PASS Korean 848y with 31/128 solar intercalation gives205 leap days")
    print("PASS Korean accumulated310248 vs Hijri301387 same 1447 absolute date")
    print("PASS real source phase: +8 signs26°09′39″ vs Chinese -1′04″")
    print("PASS source solar mean speed leads signed residual -0.4395 arcsec at all tested D")
    print("PASS independent 30-year solar mean speed residual ≈-0.8942 arcsec")
    print("PASS 8861 weekday shift6/sexagenary shift41; 2540 shift6/20")
    print("HOLD no Korean numeric year20/21 precession table yet: step transfer unproved")
    print("HOLD Hebrew/Arabic manuscript, local noon/UT and true solar apparent longitude")

if __name__=="__main__":
    main()
