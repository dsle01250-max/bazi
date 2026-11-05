#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推30：Mercier罗马历p105实际日月分式、657/676/695留出合朔、古经差竞争。
标准库即可验证所有平运动与JD，Swiss Moshier真合朔独立验证可选。
**严禁**将印刷JD（时标待考）误写为已校定古亚历山大UTC历元。
"""
import math

EPOCH_JD = 1905588.75
ROMAKA_SUN_0 = -65/54787
ROMAKA_MOON_0 = -1984/1040953
ROMAKA_SUN_RATE = 150/54787       # revolutions/day
ROMAKA_MOON_RATE = 38100/1040953  # revolutions/day
PHASE_0 = ROMAKA_MOON_0 - ROMAKA_SUN_0
SYNODIC_RATE = ROMAKA_MOON_RATE - ROMAKA_SUN_RATE
LON_ALEX = 29.9187
LON_UJJ = 75 + 50/60
LON_CHANGAN = 108.958

def jdn(y, m, day):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return day+(153*M+2)//5+365*Y+Y//4-32083

def romaka_conjunction(n):
    t=(n-PHASE_0)/SYNODIC_RATE
    return EPOCH_JD + t

def hour_from_julian_date(jd, y, m, d):
    return (jd-(jdn(y,m,d)-.5))*24

def civil_jdn_at_longitude(jd, degrees_east):
    return math.floor(jd+.5+degrees_east/360)

def run():
    synodic=1/SYNODIC_RATE
    assert abs(synodic-29.530581560283693)<1e-10
    assert abs((29+373/703-synodic)*86400-.1429496681)<1e-8
    cases=((1880,657,3,20,1961106.2645815604,18.3499574),
           (2115,676,3,20,1968045.951248227,10.8299574),
           (2350,695,3,21,1974985.6379148937,3.3099574))
    for n,y,m,d,expected_jd,expected_hour in cases:
        predicted=romaka_conjunction(n)
        assert abs(predicted-expected_jd)<1e-7
        assert abs(hour_from_julian_date(predicted,y,m,d)-expected_hour)<1e-5
    # UT式解读发表JD：亚历山大与长安跨午夜
    j=romaka_conjunction(1880)
    assert civil_jdn_at_longitude(j,LON_ALEX)==jdn(657,3,20)
    assert civil_jdn_at_longitude(j,LON_CHANGAN)==jdn(657,3,21)
    # 若505“日出”其实是另一个城市当地钟点，跨日即不再成立
    for local_lon in (LON_ALEX,LON_UJJ,86+40/60):
        j_alt=j-local_lon/360
        assert civil_jdn_at_longitude(j_alt,LON_CHANGAN)==jdn(657,3,20)
    # Astrodienst公开真朔日期（UT），仅作为与古平运动不同的现代控制
    true_657=jdn(657,3,20)-.5+(20+51/60+42/3600)/24
    true_676=jdn(676,3,20)-.5+(4+11/60+39/3600)/24
    assert 2.48<(true_657-j)*24<2.55
    assert -6.70<(true_676-romaka_conjunction(2115))*24<-6.60
    # 695平合朔落21日，而独立Swiss地心真朔（另需pyswisseph复核）落20日
    true_695_moshier=1974985.2108847427
    assert math.floor(true_695_moshier+.5)==jdn(695,3,20)
    assert math.floor(romaka_conjunction(2350)+.5)==jdn(695,3,21)
    modern=(LON_UJJ-LON_ALEX)*4
    assert abs(modern-183.6585333333)<1e-8
    assert (56.5-44)*4==50
    dt=50/1440
    assert abs(360*ROMAKA_SUN_RATE*dt-.03422345)<1e-7
    assert abs(360*ROMAKA_MOON_RATE*dt-.45751345)<1e-7
    assert abs((86+40/60)-(30+56.5)-1/6)<1e-12
    print("PASS Mercier原式：1880/2115/2350次平合朔，九执均月累积差4m29s")
    print("PASS 657：按印刷JD直接读跨亚历山大/长安日界；改当地日出时标不跨日")
    print("PASS 现代真朔657/676近原平朔数小时、695平日与真日相差一日")
    print("PASS 44°保利沙、56.5°托勒密、60°另一候选不可混算；44和56.5差50min")
    print("HOLD 505日出参考经线/时标、657真朔历史ΔT、唐原文三寄存器需校定")

if __name__ == "__main__":
    run()
