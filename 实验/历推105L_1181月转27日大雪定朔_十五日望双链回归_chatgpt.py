#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推105L：《金史》月转27日+大雪太阳朓→1181十一月定朔；望日第15/17判别。
数据来源：金史21/22四库系电子表，非古原叶目读。
NASA/Swiss现代朔望仅作未用于古历选参的外部时刻对照。
作者 ChatGPT-Web | 2026-11-08
"""
from fractions import Fraction as F

D=F(5230); Y=F(1910224); L=F(154445)
BASE=88639656
TURN=F(1441106066,10000)

def clock(rem):
    s=float(rem*86400/D)
    return f"{int(s//3600):02d}:{int(s%3600//60):02d}:{s%60:06.3f}"

def julian_jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def gregorian_jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

def sex(y,m,d):
    i=(54+julian_jdn(y,m,d)-gregorian_jdn(2000,1,1))%60
    return i,"甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]

def main():
    winter1180=(BASE+1)*Y
    winter1181=winter1180+Y
    m0=winter1180-(winter1180%L)
    n=(winter1181-m0)//L
    assert n==13
    mean_new=m0+n*L
    mean_full=mean_new+L/2
    assert mean_new<=winter1181<mean_new+L
    assert mean_new%D==2250 and mean_full%D==F(2045,2)
    assert (mean_new//D)%60==9 and (mean_full//D)%60==24

    # Moon day 27: accumulated 朒786, daily 損493.
    moon_position=mean_new%TURN
    lunar_index=moon_position//D
    lunar_remainder=moon_position%D
    assert lunar_index==26
    assert lunar_remainder==F(12015561,5000)  # 2403.1122
    lunar_nuo=F(786)-F(493)*lunar_remainder/D

    # 大雪 is one 24th year before winter; 朓276, 初率16.7852, 日差0.19.
    daxue=winter1181-Y/24
    elapsed=mean_new-daxue
    whole_days=elapsed//D
    elapsed_remainder=elapsed%D
    assert whole_days==8
    initial=F(167852,10000)
    daily_change=F(19,100)
    solar_tiao=F(276)-sum((initial+i*daily_change for i in range(whole_days)),F(0))
    solar_tiao-=(initial+whole_days*daily_change)*elapsed_remainder/D
    assert 0<solar_tiao<276
    net_nuo=lunar_nuo-solar_tiao
    fixed_new_remainder=mean_new%D+net_nuo
    assert abs(fixed_new_remainder-F("2682.457398253665"))<F(1,10**9)

    # Robust-bound gate: exact daily-rates do not decide the calendar day.
    minimum=mean_new%D+lunar_nuo-276
    maximum=mean_new%D+lunar_nuo
    three_quarters=3*D/4
    assert 0<minimum<fixed_new_remainder<maximum<three_quarters<D
    assert (mean_new//D)%60==9  # 癸酉, no advance for 秋分後 rule
    assert sex(1181,12,8)==(9,"癸酉")

    # From 104L: full-moon solar/moon correction, original sunrise retreat.
    fixed_full_remainder=mean_full%D+F("96.12056764818357")
    assert fixed_full_remainder==F("1118.62056764818357")
    assert fixed_full_remainder<F("1557.16")  # 日出 lower bound in winter/Xiaohan
    assert sex(1181,12,22)==(23,"丁亥")
    assert sex(1181,12,23)==(24,"戊子")
    nominal_month_day=julian_jdn(1181,12,22)-julian_jdn(1181,12,8)+1
    assert nominal_month_day==15
    assert nominal_month_day!=17

    # Swiss independent phases 1181-12-08 03:54:59 UT and 12-22 21:19:50 UT.
    # Conditional LMT for a city proxy 116°20'E, never evidence of original Jin clock base.
    city_offset=7*3600+45*60+20
    swiss_new=3*3600+54*60+59
    swiss_full=21*3600+19*60+50
    new_res=float(fixed_new_remainder*86400/D)-(swiss_new+city_offset)
    full_res=float(fixed_full_remainder*86400/D)-(swiss_full+city_offset-86400)
    assert 2294<new_res<2297
    assert 169<full_res<171

    print("PASS n=13, 1181 winter-month mean/new/full chain")
    print("mean new 1181-12-08",clock(mean_new%D),sex(1181,12,8))
    print("moon day",int(lunar_index+1),"x",float(lunar_remainder),"nuo",float(lunar_nuo))
    print("daxue elapsed",float(elapsed/D),"sun tiao",float(solar_tiao))
    print("fixed new 1181-12-08",clock(fixed_new_remainder),"ancient units",float(fixed_new_remainder))
    print("robust min/max",float(minimum),float(maximum),"< 3/4 D",float(three_quarters))
    print("fixed full physical 1181-12-23",clock(fixed_full_remainder),
          "nominal 1181-12-22 lunar day",nominal_month_day)
    print("17th day override NOT triggered")
    print("Swiss LMT conditional phase residuals, seconds: new",new_res,"full",full_res)
    print("GATES: original Jin manuscript glyphs, clock meridian, actual issue calendars UNKNOWN")

if __name__=="__main__":
    main()
