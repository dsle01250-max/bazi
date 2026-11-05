#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推32 Romaka古月初相、Sastry1984/10984异读、Mercier经线时间接口。
只用标准库，UTC及地方时模型都是明确的条件实验，不冒充古历日界已证。
"""
from fractions import Fraction as F
from math import floor

S = F(150,54787)
M = F(38100,1040953)
SUN_RADIX = -F(65,54787)
JD_EPOCH_LABEL = F(190558875,100)
CHANGAN_LON = F(108958,1000)
JD_657_MAR20_MIDNIGHT = F(19611055,10)

def conjunction(k, moon_radix_numerator=1984):
    moon_radix = -F(moon_radix_numerator,1040953)
    return (F(k)-(moon_radix-SUN_RADIX))/(M-S)

def local_projection(jd_label, reference_lon):
    # 不可将标签含有的参考经线转换两次
    absolute_jd = jd_label - F(str(reference_lon))/360
    changan_jd = absolute_jd + CHANGAN_LON/360
    days = changan_jd - JD_657_MAR20_MIDNIGHT
    return floor(days), float((days%1)*24)

def main():
    phase = -F(1984,1040953) - SUN_RADIX
    assert abs(float(phase*360) - (-0.2590318679133448)) < 1e-12
    t0=conjunction(0)
    assert abs(float(t0*1440)-30.59744680851064)<1e-10
    old=conjunction(1880,1984)
    alt=conjunction(1880,10984)
    assert alt-old==F(12,47)
    assert abs(float((alt-old)*86400)-22059.5744680851)<1e-8
    assert abs(float(JD_EPOCH_LABEL+old)-1961106.2645815604)<1e-8
    old_day,old_hour=local_projection(JD_EPOCH_LABEL+old,90)
    alt_day,alt_hour=local_projection(JD_EPOCH_LABEL+alt,90)
    direct_day,direct_hour=local_projection(JD_EPOCH_LABEL+old,0)
    actual_u_day,actual_u_hour=local_projection(JD_EPOCH_LABEL+old,75+46/60)
    assert (old_day,alt_day,direct_day,actual_u_day)==(0,1,1,0)
    assert 19.60<old_hour<19.63 and 1.73<alt_hour<1.76
    assert 1.60<direct_hour<1.63 and 20.55<actual_u_hour<20.58
    # 理论地方钟点：505 Yavanapura(30E)日落18点→UTC16点，
    # 505印度名义90E日出06点→UTC00点次日，间隔8小时。
    assert (24+6-90/15)-(18-30/15)==8
    print("PASS 1984版历元太阳/月亮初相差-0.259031868度;平合朔在日出后30m35.85s")
    print("PASS 1984→10984精确多12/47日 = 6h07m39.57s")
    print("PASS 657年名义90E→长安：原版3/20约19:37、改版3/21约01:44")
    print("PASS 同一形式JD若直接视UT会跨日，先按印度地方钟点归算则不跨日")
    print("HOLD Sastry1978全文、历元真实UT/TT意义、唐九执三常数及E3盲测未定")
if __name__=="__main__":
    main()
