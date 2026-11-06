#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推57L：只用金史太阳表、月行表、入交和卯前时差求1220月食。

Use fractions.Fraction; standard library only, no historical "二分" or Guo
published 5609 as input. They are independent rounded comparison targets.
Only the first-day difference '一十九空' -> 0.1900 is a transcribed-unit
interpretation, tracked explicitly; images/unrounded classical precision open.
Source: 金史卷21 夏至朓朒表; 金史卷22 第18日月行/交会; NASA 1220
eclipse truly penumbral-only, NOT an observational accuracy confirmation.
"""
from fractions import Fraction as Q

DAY=5230
SOLAR_YEAR=1910224
LUNATION=154445
N_JIN_1220=88639696
OLD_DAY18_MOON_LAG=Q(1479) + Q(309)*Q("1995.6396")/DAY

def clock(dayparts):
    s=Q(dayparts)*86400/DAY
    hh=int(s//3600); mm=int((s-hh*3600)//60)
    return f"{hh:02}:{mm:02}:{float(s-hh*3600-mm*60):06.3f}"

def calendar_summer_position():
    integral=N_JIN_1220*SOLAR_YEAR
    winter=integral%(DAY*60)
    moon=(integral-integral%LUNATION)%(DAY*60)
    assert winter==(35*DAY+2054) and moon==(28*DAY+4230)
    # 26 quarter lunations gives 192 days and 3962.5 dayparts moon mean.
    moon_target=(moon+26*Q(LUNATION,4))%(DAY*60)
    assert moon_target==(40*DAY+Q("3962.5"))
    # Winter solstice is seven sexagenary days AFTER Tianzheng new moon.
    # A full-moon event 192 days after the mean new moon thus follows winter
    # solstice by 185 days plus the difference between their small remainders.
    elapsed=185*DAY+Q("3962.5")-2054
    summer=12*Q(SOLAR_YEAR,24)
    after=elapsed-summer
    assert after==Q("14346.5") and after//DAY==2
    assert after%DAY==Q("3886.5")
    return after

def solar_lag_discrete(delta):
    after=calendar_summer_position()
    r0=Q("19.4864")
    r1=r0-delta
    r2=r0-2*delta
    return r0+r1+(after%DAY)/DAY*r2

def solar_lag_continuous_control():
    # Alternative mathematically plausible smooth interpolation, NOT
    # claimed as Jin original daily-table procedure.
    r0=Q("19.4864")
    r_end=Q("16.7852")
    qi_days=Q(SOLAR_YEAR,24*DAY)
    x=calendar_summer_position()/DAY
    return r0*x-(r0-r_end)*x*x/(2*qi_days)

def predict(solar):
    moon=OLD_DAY18_MOON_LAG
    mean=Q("3962.5")
    pan=mean+(moon-solar)*Q(1337,1258)
    assert DAY<pan<DAY+DAY/4  # next-day 卯前 segment
    before_mao=pan-DAY
    timecorr=before_mao*before_mao/Q(25000) # multiply4, ÷10, ÷10000
    maximum=pan+timecorr
    node=Q("4341.9368")-solar+moon*Q(10,127)
    magnitude=(5100-node)/340
    return pan,timecorr,maximum,node,magnitude

def main():
    assert calendar_summer_position()==Q("14346.5")
    assert abs(float(OLD_DAY18_MOON_LAG)-1596.9068138432121)<1e-10
    solar=solar_lag_discrete(Q("0.19"))
    assert abs(float(solar)-52.981083671128104)<1e-10
    pan,corr,maximum,node,mag=predict(solar)
    assert abs(float(pan)-5603.381320540601)<1e-9
    assert abs(float(corr)-5.576544421145731)<1e-10
    assert abs(float(maximum)-5608.957864961747)<1e-9
    assert abs(float(node)-4414.696410332274)<1e-9
    assert abs(float(mag)-2.015598793140369)<1e-10
    assert round(maximum)==5609
    assert round(mag)==2
    assert abs(float(maximum-Q(5609)))<0.05
    # Null hypothesis that the time correction could be omitted is rejected.
    assert abs(float(pan-5609))>5
    # Earlier guessed solar value was BACK-SOLVED from treating an integer
    # "二分" as infinitely precise and omitting the timecorrection.
    inferred_from_quote=Q("4341.9368")+OLD_DAY18_MOON_LAG*Q(10,127)-Q(4420)
    assert abs(float(inferred_from_quote)-47.6774940034)<1e-8
    assert float(solar-inferred_from_quote)>5
    # A second source-grounded but NON-historical interpolation choice:
    # use summer initial+ending daily rates, integral of a linear rate curve.
    smooth=solar_lag_continuous_control()
    _,_,maximum_smooth,_,mag_smooth=predict(smooth)
    assert abs(float(smooth)-52.78567181864365)<1e-9
    assert round(maximum_smooth)==5609 and round(mag_smooth)==2
    # Both share the source values; not a fitted parameter search.
    print("Sun after solstice =", float(calendar_summer_position()/DAY),"days")
    print("Ancient daily-table solar 朓 X =",float(solar),
          "(test delta=0.1900)")
    print("Lunar 朒 A =",float(OLD_DAY18_MOON_LAG))
    print("Eclipse 泛余 =",float(pan))
    print("卯前 corrected from after-midnight part =",float(pan-DAY),
          "time-difference =",float(corr))
    print("Eclipse 食甚定余 =",float(maximum),"nearest integer",round(maximum),
          "next-day book clock",clock(maximum-DAY))
    print("Eclipse ancient 食分 =",float(mag),"nearest integer",round(mag))
    print("Alternative smooth interpolation X =",float(smooth),
          "center =",float(maximum_smooth), "magnitude =",float(mag_smooth))
    print("HOLD ancient original print and rounding/日差 unit, Guo 5609 source.")
    print("HOLD modern eclipse NASA umbral magnitude -0.1015 contradicts ancient partial.")
    print("PASS Sun/Moon/Nodal/卯前 outputs without using quoted 2 or published 5609 as inputs.")

if __name__=="__main__":
    main()
