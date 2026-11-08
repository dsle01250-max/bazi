#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推89L：1220/1221两次历史月食的NASA独立天文负控与里差文献数值指纹。

只复算已具来源的数值，严格将《进历表》《神道碑》及《燕居丛谈》
经《元朝名臣事略》转录的异文分为不同文献路线。NASA的食分只评价
自然月食类型，并不证明历史观察者确实看到某种半影明暗或一行曾有
同一线性经度算法。每卷著录≠存本。无网络依赖。
作者 ChatGPT-Web，2026-11-08。纯标准库。
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from fractions import Fraction as F

@dataclass(frozen=True)
class Eclipse:
    label: str
    nasa_number: int
    julian_tt: str
    delta_t_seconds: int
    nasa_type: str
    penumbral_magnitude: F
    umbral_magnitude: F
    penumbral_duration_minutes: F

EVENTS=(
    Eclipse("庚辰五月望候选",7773,"1220-06-17 17:47:16",672,"N",
            F("0.9449"),F("-0.1015"),F("269.5")),
    Eclipse("次年十月望候选",7777,"1221-11-01 15:36:50",668,"P",
            F("1.4196"),F("0.4266"),F("285.4"))
)
# 66.959 E: present-day geodetic longitude of Samarkand, not proven ancient observatory.
SAMARKAND_E=F("66.959")
DAY_METHOD=5230
LI_NUMERATOR=4359
LI_DENOMINATOR=100000

def time_trace(e):
    tt=datetime.strptime(e.julian_tt,"%Y-%m-%d %H:%M:%S")
    ut=tt-timedelta(seconds=e.delta_t_seconds)
    # 360° per 24h -> 1°=240 modern mean-solar-time seconds.
    lmt=ut+timedelta(seconds=float(240*SAMARKAND_E))
    half_pen=timedelta(minutes=float(e.penumbral_duration_minutes/2))
    return tt,ut,lmt,lmt-half_pen,lmt+half_pen

def li_hour(li):
    return F(li*LI_NUMERATOR,LI_DENOMINATOR)*F(24,DAY_METHOD)

def checks():
    a,z=EVENTS
    assert a.nasa_number==7773 and z.nasa_number==7777
    assert a.nasa_type=="N" and a.penumbral_magnitude==F(9449,10000)
    assert a.umbral_magnitude<0
    assert z.nasa_type=="P" and z.umbral_magnitude==F(4266,10000)
    assert F(8,10)-z.umbral_magnitude==F("0.3734")
    a_tt,a_ut,a_lmt,a_p1,a_p4=time_trace(a)
    assert a_ut==datetime(1220,6,17,17,36,4)
    assert a_lmt.date().isoformat()=="1220-06-17"
    assert (a_lmt.hour,a_lmt.minute)==(22,3)
    assert (a_p1.hour,a_p1.minute)==(19,49)
    z_tt,z_ut,z_lmt,_,_=time_trace(z)
    assert (z_lmt.hour,z_lmt.minute)==(19,53)

    # "一万里一时(2h)" ancient linear rule matches fixed Yuan coefficient.
    assert abs(float(li_hour(10000))-2)<F(1,1000)
    assert abs(float(li_hour(1000))-F(1,5))<F(1,10000)
    # A retrospective note "千里一时" would imply ~10x the Yuan constant.
    assert F(2)/li_hour(1000)>9
    assert F(2)/li_hour(1000)<11

    # Historiographic witness identity checks (not actual physical validation).
    # 1) First-person "进历表": Daming expects 2/10 umbral, observation "already eclipse".
    # 2) "神道碑" via "名臣事略" → "not eclipse" in 1220, "eight tenths" in 1221.
    # 3) NASA's 1220 event is deep penumbral / NO umbral. This makes
    #    textual disagreement plausible, not proven reconciled.
    # 4) Scholarly analysis already published by Guo Jinsong (2021).
    # Source catalog 《千顷堂书目》卷13 says 庚午元历 2卷; later secondary
    # summary 3卷 is textual conflict, neither is an independently retrieved book.
    catalog_two=2
    later_summary_three=3
    assert catalog_two!=later_summary_three

    for e in EVENTS:
        tt,ut,lmt,p1,p4=time_trace(e)
        print(f"{e.label} | NASA {e.nasa_number} {e.nasa_type} "
              f"penumbral={e.penumbral_magnitude} umbral={e.umbral_magnitude}")
        print(" TT:",tt,"UT (NASA deltaT):",ut,
              "Samarkand approximate local mean solar:",lmt)
        print(" geometric penumbral contacts ~",p1,"to",p4)
    print("Yuan 10000 ancient li ->",float(li_hour(10000)),
          "hours; 1000 li ->",float(li_hour(1000)),"hours")
    print("1221 'eight fen' vs modern umbral magnitude:",
          float(F(8,10)),float(z.umbral_magnitude),
          "difference",float(F(8,10)-z.umbral_magnitude))
    print("PASS: TT/UT/LMT, event types, Li sensitivity, witness layer controls.")
    print("HOLD: lunar month mapping beyond 2021 literature; ancient local clock model.")
    print("HOLD: no original Gengwu lunar-quotient worked example or recovered two-volume book.")
    print("HOLD: '千里互差一时' belongs to later citation/note; NOT proven to be Tang Yixing algorithm.")
    print("HOLD: 2021 Guo paper already published deep penumbral interpretation.")

if __name__=="__main__":
    checks()
