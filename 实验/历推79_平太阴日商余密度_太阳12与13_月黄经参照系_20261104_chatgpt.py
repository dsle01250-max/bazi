#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推79：九执平太阴日的商余周期和日月相位/绝对黄经分离。

Sources:
* 开元占经卷104, 推积日/推中日/推中月/推月域
* 新唐书历志四下, "日去没分九百分度之十三"
* Yano 1979 JIBS 27(2):955-954, KK lunar rate 790'34"
* 李淑浩/钮卫星2026, 中国科技史杂志47(2):257-271, 公共注释

Model boundaries: long-period mean fractions are exact internal algebra; the
sun '12/900' and '13/900' are competing textual schemes, not proof of scribal
error. Fixed-day tithi labels depend on an UNKNOWN epoch phase and sunrise.
The bounds of true tithi come from independently extrema of shortcut speeds,
which may not jointly occur in any actual date.
No calibrated ancient 657 eclipse prediction; no E3. No 160/169/429 read as
phase offsets without deciphering their historical arithmetic registers.
"""
from fractions import Fraction as F
from math import floor

CIRCLE=F(21600)      # arcminutes, 360 degrees
TITHI=F(720)         # 12 degrees in arcminutes
LUNATION=F(20760,703)
MEAN_TITHI=F(692,703)
SOLAR_ANOMALY_DIVISOR=900

def mean_index(d, phi=F(0)):
    """Mean tithi label at fixed successive civil boundaries d=integer."""
    return floor(F(703*d,692)+phi)

def skip_days(phi, span=692):
    diffs=[mean_index(d+1,phi)-mean_index(d,phi) for d in range(span)]
    return [d for d,delta in enumerate(diffs) if delta==2],diffs

def source_sun12_at_integer_day(d):
    """Source-order integer candidate in Tang jiuzhi: 12*d/900, remainder/15."""
    quotient,remaining=divmod(12*d,900)
    return 60*d+30-60*quotient-(remaining//15)

def mean_solar_rate(loss):
    """Solar candidate A 12/900 or New Tang Annals candidate B 13/900."""
    return F(60)*(1-F(loss,900))

def mean_relative_rate():
    return CIRCLE/LUNATION

def mean_lunar_rate(loss):
    return mean_relative_rate()+mean_solar_rate(loss)

def mean_phases(loss,t):
    """Continuous, unwrapped model; user-specified offsets set to zero only for
    difference controls. Output order: Sun, elongation, Moon, in arcminutes."""
    s=mean_solar_rate(loss)*t
    e=mean_relative_rate()*t
    return s,e,s+e

def test():
    assert LUNATION==30*MEAN_TITHI
    assert 703*LUNATION==20760
    assert 703*30==21090
    for phi in (F(0),F(1,4),F(1,2),F(3,4)):
        sk,steps=skip_days(phi)
        assert len(sk)==11 and steps.count(1)==681 and steps.count(2)==11
        assert set(steps)=={1,2}
        assert mean_index(692,phi)-mean_index(0,phi)==703
        assert mean_index(20760,phi)-mean_index(0,phi)==21090
        assert all(sk[i+1]-sk[i] in (62,63) for i in range(len(sk)-1))
    assert skip_days(F(0))[0][:4]==[62,125,188,251]
    assert skip_days(F(1,4))[0][:4]==[47,110,172,235]
    assert skip_days(F(1,2))[0][0]==31
    assert skip_days(F(3,4))[0][0]==15

    assert source_sun12_at_integer_day(0)==30
    assert source_sun12_at_integer_day(75)-source_sun12_at_integer_day(0)==74*60
    assert mean_solar_rate(12)==F(296,5)
    assert mean_solar_rate(13)==F(887,15)
    assert mean_relative_rate()==F(126540,173)
    indian_kk_mean=F(790)+F(34,60)
    for loss in (12,13):
        solar, elong, moon=mean_phases(loss,LUNATION/2)
        assert elong==10800
        assert moon==solar+elong
        assert moon/60==180+solar/60
        m=mean_lunar_rate(loss)
        assert (m-mean_solar_rate(loss))==mean_relative_rate()
    assert mean_lunar_rate(12)==F(683908,865)
    assert mean_lunar_rate(13)==F(2051551,2595)
    assert F(0)<(mean_lunar_rate(13)-indian_kk_mean)*60<F(1)   # arcsec/day
    assert F(4)<(mean_lunar_rate(12)-indian_kk_mean)*60<F(5)

    # Same ecliptic origin shift cancels out of Moon-Sun phase.
    moon=F(13000)
    sun=F(2500)
    for zero in (F(0),F(1254),F(10000),F(-20000)):
        assert ((moon-zero)-(sun-zero))%CIRCLE==(moon-sun)%CIRCLE

    # Conditional speed envelopes from Tang shortcut (790 ± floor(9*77/10))
    # and solar daily entries 57..61 arcmin/day.
    lunar_low,lunar_high=790-69,790+69
    syn_low,syn_high=lunar_low-61,lunar_high-57
    assert (syn_low,syn_high)==(660,802)
    assert F(720,syn_high)*24<F(1)*24<F(720,syn_low)*24
    assert 30//720==(30+syn_low)//720==0   # repeated true tithi at sunrise
    assert 650//720==0 and (650+syn_high)//720==2 # omitted true tithi

    print("L",LUNATION,"mean tithi",MEAN_TITHI)
    print("692 civil days -> 703 mean tithi numbers, exactly 11 skipped")
    print("20760 civil days -> 21090 tithi units = 703 lunar months, 330 extra")
    for phi in (F(0),F(1,4),F(1,2),F(3,4)):
        sk,_=skip_days(phi)
        print("phi",phi,"first four skip-boundary days",sk[:4])
    print("mean relative day motion:",float(mean_relative_rate()),"arcmin")
    for loss in (12,13):
        m=mean_lunar_rate(loss)
        s=mean_solar_rate(loss)
        print(f"solar loss {loss}/900: solar {float(s):.6f}', "
              f"moon inferred {float(m):.9f}', diff to KK arcsec/day "
              f"{float((m-indian_kk_mean)*60):.6f}")
        s15,e15,m15=mean_phases(loss,LUNATION/2)
        print("half lunation elapsed day",float(LUNATION/2),
              "Sun degrees",float(s15/60),"relative elongation",float(e15/60),
              "Moon absolute degrees",float(m15/60))
    print("conditional true tithi hours:",float(F(720,802)*24),
          "to",float(F(720,660)*24))
    print("PASS: mathematical E1. Historiographic 12/13 still undecided; no E3.")



def textual_solar_integer(d, loss):
    """Conditional same-register continuation: 12/13 use same quotient chain."""
    quotient, residue=divmod(loss*d,900)
    return 60*(d-quotient)+30-residue//15

def test_long_baseline():
    assert textual_solar_integer(365,12)-textual_solar_integer(0,12)==21608
    assert textual_solar_integer(365,13)-textual_solar_integer(0,13)==21584
    assert textual_solar_integer(20818,12)-textual_solar_integer(20818,13)==1388
    print("365-day 12-versus-13 difference: 24 arcminutes")
    print("20818-day 12-versus-13 difference: 1388 arcminutes=23deg08min")
    print("Both require the SAME epoch zero; the 714 revision cannot be mixed.")

if __name__=="__main__":
    test()
    test_long_baseline()
