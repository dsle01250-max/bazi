#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推48：1447双食的历日/历史假令/近代重建时刻与闰日临界反证。
E1 = 精确整数日、分秒差及模算；E2 = 文献数值转录。
E3 = NASA独立确认真实食事件，但本脚本未求地方日食食甚、未比较
     同一个明确时区/真太阳时钟下的古观测，不是已完成独立天象盲检。
出处见同题备忘（NASA、李亮等2011、竹迫忍225、明七政推步、韩2024）。
"""
from fractions import Fraction

def julian_jdn(year,month,day):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def clock_seconds(s):
    h,m,sec=map(int,s.split(":"))
    assert 0<=h<=23 and 0<=m<60 and 0<=sec<60
    return 3600*h+60*m+sec

def clock_from_decimal(v):
    return v*3600  # return exact Fraction; decimal hours 17.84 etc

def solar_remainder(n):
    assert n>=1
    return (159*(n-1)+15)%128

def lunar_remainder(n):
    assert n>=1
    return (131*(n-1)+194)%30

def epsilon_day_duration(r0,r1):
    """Linear *ecliptic longitude conjunction/opposition* within noon-noon.
    Not a local eclipse maximum and not observed eclipse time."""
    return Fraction(86400*r0,r1)

def main():
    j_s=julian_jdn(1447,9,10)
    j_l=julian_jdn(1447,9,24)
    e_hijri=julian_jdn(622,7,16)
    e_k=julian_jdn(598,4,12)  # mathematical equivalent anchor, not 599 observed noon
    assert (j_s,j_l,e_hijri,e_k)==(2249827,2249841,1948440,1939579)
    assert j_l-j_s==14
    assert (j_s-e_hijri,j_l-e_hijri)==(301387,301401)
    assert (j_s-e_k,j_l-e_k)==(310248,310262)
    assert (j_s-e_k)-(j_s-e_hijri)==(j_l-e_k)-(j_l-e_hijri)==8861

    # Original historical Korean Huíhuí "假令" values as extracted in Li et al. 2011;
    # Takeshita 2016 reconstructed decimal local solar hours and *separately*
    # modern ephemeris for Beijing. No assertion of common historical clock.
    data=[
        ("solar",clock_seconds("17:53:10"),Fraction(1784,100),Fraction(1715,100),
         166,2484,2650),
        ("lunar",clock_seconds("17:29:54"),Fraction(1745,100),Fraction(1623,100),
         174,4392,4566)
    ]
    for name,ancient,recon_hours,modern_hours,diff_a_r,diff_r_m,diff_a_m in data:
        recon=clock_from_decimal(recon_hours)
        modern=clock_from_decimal(modern_hours)
        assert ancient-recon==diff_a_r
        assert recon-modern==diff_r_m
        assert ancient-modern==diff_a_m
        print(f"{name}: original-minus-reconstruction={diff_a_r//60}m{diff_a_r%60}s;"
              f" reconstructed-minus-paper-modern={diff_r_m//60}m{diff_r_m%60}s")
    # CORRIGENDUM 历推50: NASA 1447-09-24 lunar catalog column is TD,
    # NOT UT. TD 08:22:29 minus NASA model DeltaT=255s => UT 08:18:14.
    # Beijing mean solar time conversion is a model-controlled comparison only.
    nasa_lunar_td=clock_seconds("08:22:29")
    nasa_lunar_ut=nasa_lunar_td-255
    assert nasa_lunar_ut==clock_seconds("08:18:14")
    beijing_mean_offset=Fraction(11642,100)/15*3600
    beijing_mean_lunar=nasa_lunar_ut+beijing_mean_offset
    assert abs(float(beijing_mean_lunar-clock_seconds("16:03:55")))<1
    assert abs(float(clock_from_decimal(Fraction(1623,100))-
                     beijing_mean_lunar)-593.2)<1

    # Source "九十六之上/之下" and "十八已上/已下" conflict at a
    # *single* residual per full chapter. Do not silently choose inclusive.
    s96=[n for n in range(1,129) if solar_remainder(n)==96]
    l18=[n for n in range(1,31) if lunar_remainder(n)==18]
    assert (s96,l18)==([16],[15])
    solar_correct=[n for n in range(1,129) if solar_remainder(n)>96]
    solar_inclusive=[n for n in range(1,129) if solar_remainder(n)>=96]
    lunar_correct=[n for n in range(1,31) if lunar_remainder(n)>18]
    lunar_inclusive=[n for n in range(1,31) if lunar_remainder(n)>=18]
    assert (len(solar_correct),len(solar_inclusive))==(31,32)
    assert (len(lunar_correct),len(lunar_inclusive))==(11,12)
    assert set(solar_inclusive)-set(solar_correct)=={16}
    assert set(lunar_inclusive)-set(lunar_correct)=={15}
    assert lunar_correct==[2,5,7,10,13,16,18,21,24,26,29]
    assert Fraction(365*128+31,128)==Fraction(46751,128)
    assert Fraction(354*30+11,30)==Fraction(10631,30)
    # Not to confuse "Kūshyār leap year 15" with original 16th-year
    # *plus* an added year15: such a naive move would create 12/30.
    assert len(lunar_inclusive)==12 and 15 in lunar_inclusive and 16 in lunar_inclusive

    # Noon table readings reconstructed by Japanese 2016 author.
    # Solar eclipse/conjunction Sep10 noon: Sun175:21:47, Moon173:13:21.
    # Sep11 Sun176:20:41 Moon185:51:52
    # initial separation=2deg 08min26sec, relative daily motion
    # (12deg38min31sec - 0deg58min54sec)=11deg39min37sec.
    solar_elapse=epsilon_day_duration(2*3600+8*60+26,11*3600+39*60+37)
    assert solar_elapse==Fraction(86400*7706,41977)
    assert abs(float(solar_elapse)-(4*3600+24*60+21))<0.5

    # Lunar eclipse/opposition Sep24 noon: Sun189:09:39,
    # Moon6:34:37. Angle Sun - (Moon+180)=2deg35min02sec.
    # Sep25 Sun190:09:03, Moon19:58:00.
    lunar_elapse=epsilon_day_duration(2*3600+35*60+2,12*3600+23*60+59)
    assert lunar_elapse==Fraction(86400*9302,44639)
    assert abs(float(lunar_elapse)-(5*3600+4))<0.5
    print("PASS eclipse two JDN dates, paired Hijri/Korean days and fixed shift8861")
    print("PASS historical / reconstructed / modern author's times are arithmetically aligned")
    print("PASS leap threshold residual Sun16=96 and Lunar15=18, inclusive adds 1 extra intercalation")
    print("PASS noon longitude interpolation: conjunction+4h24m21s, opposition+5h00m04s")
    print("HOLD historic clocks and Beijing/Hanyang parallax, UT/TT ΔT not unified")
    print("HOLD original Kyujanggak '奎179' image fol12b–13a and later '交食推步' not compared")
    print("PASS CORRIGENDUM lunar NASA TD 08:22:29 -> model UT 08:18:14; Beijing LMT 16:03:54.8")
    print("HOLD NASA global eclipse maximum != local partial solar eclipse maximum")
    print("HOLD 8861d whole-system full Moon/planet true longitude equality not established")
    print("HOLD Sanjufini year21+60arcsec transmission to Ming/Korean remains unproven")

if __name__=="__main__":
    main()
