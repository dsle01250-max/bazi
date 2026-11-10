#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""积日J5 | 原《九执历》'推高月'算子 vs Mercier Romaka 505 月亮远地点。

只证明“运行速度指纹”与“两地共时差候选的必要条件”，绝不冒充2026
论文中尚未读取的两套历史历元小余/太阳/远地点常数，亦不称已证同
一个黄经初相、同一古历日界或物理版刻源流。
历史文献：
《开元占经》卷104《推高月》《推月藏》:
  N除9得度，余数*60再除9得角分，又N除60得分；月藏=中月-高月。
https://zh.wikisource.org/wiki/唐開元占經_(四庫全書本)/卷104
Mercier, The Meridians of Reference of Indian Astronomical Canons,
p.105 Romaka: Sun=(150t-65)/54787, Moon=(38100t-1984)/1040953,
Moon's argument=(110t+664)/3031 revs; p.101 specifically cautions
that historical Romaka apogee/node epoch longitudes do not cohere
well with Sun/Moon. PDF https://doi.org/10.1017/S0252921100105913
李淑浩、钮卫星，2026《中国科技史杂志》47(2):257-271仅公开
摘要/校勘注释：169有“160加”字形异读，不代表429和169确为同
一余数寄存器的两个版本，过去J3这样替换仅是敏感性模拟。
"""
from fractions import Fraction as F

SUN_ROMAKA=F(150*360,54787)        # deg/day
MOON_ROMAKA=F(38100*360,1040953)
MOON_ARGUMENT_ROMAKA=F(110*360,3031)
APOGEE_ROMAKA=MOON_ROMAKA-MOON_ARGUMENT_ROMAKA
APOGEE_JIUZHI=F(1,9)+F(1,3600)
APOGEE_WRONG_TRUNC=F(1,9)
MODERN_2026_REF=F("0.1114040803") # 2026 paper footnote, epoch/model caveat
GEO_DELTA=F("108.9401")-F("29.9187") # modern reference only; unproven ancient meridian
GEO_SHIFT_DAYS=GEO_DELTA/360

def high_moon_delta_from_chinese_text(N):
    """Historic non-initial portion only, in degrees, before reducing mod360.
    Original constant phrase '十八相二十六度四十一分一相十三度四十五分'
    remains a separate, unresolved historical INITIAL phase register.
    """
    assert isinstance(N,int) and N>=0
    whole_degrees,rem=divmod(N,9)
    first_minutes=(rem*60)//9
    second_minutes=N//60
    return F(whole_degrees)+F(first_minutes+second_minutes,60)

def one_offset_transport(dt):
    """Two distinct local time origins, not changing geocentric planet location
    at the SAME absolute UT instant.
    """
    return {
      "sun":SUN_ROMAKA*dt,
      "moon":MOON_ROMAKA*dt,
      "apogee":APOGEE_ROMAKA*dt,
      "lunar_argument":MOON_ARGUMENT_ROMAKA*dt
    }

def implied_dt(phase_shift,velocity):
    assert velocity!=0
    return F(phase_shift)/F(velocity)

def audit():
    # External Romaka Moon-argument rate is Moon minus lunar apogee.
    assert MOON_ROMAKA-APOGEE_ROMAKA==MOON_ARGUMENT_ROMAKA
    assert F("0.11139")<APOGEE_ROMAKA<F("0.11140")
    assert APOGEE_JIUZHI==F(401,3600)
    assert 0<APOGEE_ROMAKA-APOGEE_JIUZHI<F(1,250000)
    improvement=(APOGEE_ROMAKA-APOGEE_WRONG_TRUNC)/(APOGEE_ROMAKA-APOGEE_JIUZHI)
    assert F(80)<improvement<F(82)
    for n in (0,1,9,29,60,703,20819,52239):
        exact=APOGEE_JIUZHI*n
        computed=high_moon_delta_from_chinese_text(n)
        # Two independent truncations to angular minutes in the displayed
        # ancient operator can lose at most 2 arcminutes; no initial phase!
        assert 0<=exact-computed<F(1,30)
    for N in (29,20819,52239):
        f=(APOGEE_ROMAKA-APOGEE_JIUZHI)*N
        f_bad=(APOGEE_ROMAKA-APOGEE_WRONG_TRUNC)*N
        print("N=",N,"speed-only abs delta Romaka−Jiuzhi_deg=",float(f),
              "if second 1/3600 term omitted_deg=",float(f_bad),
              "Chinese discrete−Romaka_deg=",
              float(high_moon_delta_from_chinese_text(N)-APOGEE_ROMAKA*N))
    # One common geographic time shift must satisfy all mean rate equations.
    ph=one_offset_transport(GEO_SHIFT_DAYS)
    for name,vel in (("sun",SUN_ROMAKA),("moon",MOON_ROMAKA),
                     ("apogee",APOGEE_ROMAKA),
                     ("lunar_argument",MOON_ARGUMENT_ROMAKA)):
        assert implied_dt(ph[name],vel)==GEO_SHIFT_DAYS
    # Historical phase evidence not available: DO NOT check match to made-up
    # ancient 657 epoch longitudes, or derive latitude from a printed 'phase'.
    print("MERC Romaka deg/day (sun/moon/argument/apogee):",
          *(float(x) for x in
            (SUN_ROMAKA,MOON_ROMAKA,MOON_ARGUMENT_ROMAKA,APOGEE_ROMAKA)))
    print("JIUZHI old text high moon deg/day",float(APOGEE_JIUZHI))
    print("difference arcsec/day =",float((APOGEE_ROMAKA-APOGEE_JIUZHI)*3600))
    print("speed fingerprint improvement over N/9-only:",float(improvement),"times")
    print("2026 modern rate reference = ",float(MODERN_2026_REF),
          "Chinese vs modern arcsec/day=",
          float((APOGEE_JIUZHI-MODERN_2026_REF)*3600))
    print("modern geographic delta hours=",float(GEO_SHIFT_DAYS*24))
    for name in ("sun","moon","apogee","lunar_argument"):
        print(" mean-register",name,"deg_delta=",float(ph[name]),
              "arcminutes_delta=",float(ph[name]*60))
    for name,rate in (("sun",SUN_ROMAKA),("moon",MOON_ROMAKA),
                      ("apogee",APOGEE_ROMAKA)):
        print("1 angular minute uncertainty of",name,
              "→ inferred time uncertainty (minutes)=",
              float(F(1,60)/rate*1440))
    print("UNRESOLVED: original 657 registers for two cities, 505 epoch JD→UT,")
    print(" Chinese high moon initial constants, textual 429/169 syntax,")
    print(" day boundary and rounding; no historical transmission proven.")
    print("PASS exact Fraction tests")

if __name__=="__main__":
    audit()
