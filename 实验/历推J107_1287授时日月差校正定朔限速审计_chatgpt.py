#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J107 E1 local test only: Yuan Shoushi 1287 new moons, equation components.
Primary: Yuan Shi ch.54; rate explanation: Huang Zongxi, Shoushi li gu ch.4.
Limit speed is the local derivative of the original polynomial; this is
NOT a full historical rounding/lookup-table re-enactment or remote CI pass.
"""
from fractions import Fraction as Q
import json

YEAR = Q(3652425, 10000)
SYNODIC = Q(29530593, 1000000)
EPOCH_YEARS = 6
MID = EPOCH_YEARS * YEAR
WINTER = MID + Q(550600,10000)
EXCESS = (MID + Q(201850,10000)) % SYNODIC
MEAN0 = WINTER - EXCESS
ANOM_PERIOD = Q(275546, 10000)
ANOM_HALF = ANOM_PERIOD/2
LIMITS_PER_DAY = Q(122,10)
LUNAR_MEAN_DEGREES_PER_DAY = Q(1336875,100000)
DAY_PARTS_PER_LIMIT = 820
DAY_PARTS = 10000
SOLAR_HALF = YEAR/2
SOLAR_FIRST_BOUND = Q(88909225,1000000)  # 88.909225 d

def solar_equation(t):
    age=(t-WINTER)%YEAR
    if age<=SOLAR_HALF:
        x=age if age<=SOLAR_FIRST_BOUND else SOLAR_HALF-age
        return x*(5133200-x*(24600+31*x))/100000000, '盈', x
    d=age-SOLAR_HALF
    x=min(d,SOLAR_HALF-d)
    return x*(4870600-x*(22100+27*x))/100000000, '缩', x

def moon_equation(k):
    phase=(MID+Q(131904,10000)-EXCESS+k*SYNODIC)%ANOM_PERIOD
    phase_half=phase if phase<=ANOM_HALF else phase-ANOM_HALF
    z=phase_half*LIMITS_PER_DAY
    x=min(z,Q(168)-z)
    e=x*(11111000-x*(28100+325*x))/100000000
    # lunar equation derivative in old degrees per ONE limit
    derivative=(11111000-56200*x-975*x*x)/Q(100000000)
    if phase<=ANOM_HALF:
        limit_speed=(LUNAR_MEAN_DEGREES_PER_DAY/LIMITS_PER_DAY + (derivative if z<=84 else -derivative))
        label='疾'
    else:
        limit_speed=(LUNAR_MEAN_DEGREES_PER_DAY/LIMITS_PER_DAY - (derivative if z<=84 else -derivative))
        label='迟'
    return e,label,x,phase,limit_speed

def month(k):
    t=MEAN0+k*SYNODIC
    sun,sunlabel,solar_input=solar_equation(t)
    moon,moonlabel,moon_input,phase,rate=moon_equation(k)
    # Sun excess +, moon fast - in a correction to conjunction
    signed=(sun if sunlabel=='盈' else -sun)+(moon if moonlabel=='迟' else -moon)
    correct=signed*DAY_PARTS_PER_LIMIT/(DAY_PARTS*rate)
    estimated=t+correct
    return dict(k=k,mean=float(t),mean_fraction=float(t%1),
      sun_old_degree=float(sun),moon_old_degree=float(moon),
      moon_phase_day=float(phase),moon_limit_speed=float(rate),
      correction_days=float(correct),corrected=float(estimated),
      corrected_date_index=int(estimated),fraction=float(estimated%1),
      no_moon_date_index=int(t+sun*DAY_PARTS_PER_LIMIT/(DAY_PARTS*rate)),
      wrong_dayrate_date_index=int(t+signed*DAY_PARTS_PER_LIMIT/(DAY_PARTS*LUNAR_MEAN_DEGREES_PER_DAY)))

def main():
    assert WINTER==Q(22465150,10000)
    assert EXCESS==Q(26376118,1000000)
    assert MEAN0==Q(2220138882,1000000)
    rows=[month(k) for k in range(2,6)]
    assert [r['corrected_date_index'] for r in rows]==[2278,2308,2338,2367]
    assert abs(rows[0]['correction_days']-(-0.274204345))<1e-8
    assert rows[0]['no_moon_date_index']==2279
    assert rows[0]['wrong_dayrate_date_index']==2279
    # Change denominator by +/-2pct, keep civil days. This is sensitivity,
    # NOT a proof of exact historical limit-table rounding.
    for k in range(2,6):
        t=MEAN0+k*SYNODIC
        sun,sl,_=solar_equation(t)
        moon,ml,_,_,speed=moon_equation(k)
        signed=(sun if sl=='盈' else -sun)+(moon if ml=='迟' else -moon)
        for multiplier in (Q(98,100),Q(102,100)):
            est=t+signed*DAY_PARTS_PER_LIMIT/(DAY_PARTS*speed*multiplier)
            assert int(est)==rows[k-2]['corrected_date_index']
    print(json.dumps({"test":"J107_E1_LOCAL_PASS","history_source":"Yuan Shi 54 + Huang Zongxi Shoushi Li Gu 4",
    "method":"polynomial and local derivative limit-speed; not rounded ancient table or E3 manuscript",
    "months":rows,"remote_CI":"NOT_RUN","yuan_vs_qitai_1287_leap":"Yuan 2 / Qitai 1"},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
