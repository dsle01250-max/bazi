#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推73：唐卷104与KK I.1.18的太阳中心差依赖判别；bhujantara是时间基准接口。

算法审计范围：唐《推中日》《推中月》《推高月》《推月藏》《推定月》内部
及KK I.1.18额外太阳项。只冻结上游中月/高月/天体输入后做对照，
不把条件性独立性检验冒充真实古历天象E3；未解决“以十二除之”等异文。
外部判别：KK II.1.5 通式 S*v/21600；
Shylaja & Javagal 2021 p251 说明 1/27 的来历。
"""
from fractions import Fraction

SUN=(0,35,67,94,116,129,134)
MOON=(0,77,148,209,256,286,296)
MIN_PER_CIRCLE=21600
MEAN_MOON_DAILY_MIN=791  # 2021 Kannada text example, NOT proven KK original
MONTH=Fraction(20760,703)  # Jiuzhi mean lunation for illustrative tithi sensitivity

def segment_magnitude(anomaly_deg,nodes):
    """15-degree table, piecewise linear in quadrant; no modern sine fitting."""
    a=anomaly_deg % 360
    q=a//90
    x=(a%90) if q in (0,2) else 90-(a%90)
    k=x//15
    if k==6:
        return Fraction(nodes[-1])
    return Fraction(nodes[k]) + Fraction(nodes[k+1]-nodes[k],15)*(x%15)

def signed_manda(anomaly_deg,nodes):
    a=anomaly_deg%360
    return segment_magnitude(a,nodes) * (1 if a>=180 else -1)

def tang_moon_local(mean_lunar_arcmin,moon_anomaly_deg,solar_anomaly_deg):
    # Printed chain: D->middle sun->middle moon; D->high moon;
    # middle moon-high moon->lunar manda correction->true moon.
    # solar_anomaly_deg is a deliberately independent counterfactual knob,
    # not an actual historically available free input at fixed D.
    return Fraction(mean_lunar_arcmin)+signed_manda(moon_anomaly_deg,MOON)

def kk_moon_local(mean_lunar_arcmin,moon_anomaly_deg,solar_anomaly_deg):
    # Locally comparable part only. KK has additional 1/27 solar correction.
    return (tang_moon_local(mean_lunar_arcmin,moon_anomaly_deg,solar_anomaly_deg)
            +signed_manda(solar_anomaly_deg,SUN)/27)

def main():
    assert segment_magnitude(45,SUN)==94
    assert segment_magnitude(90,SUN)==134
    assert segment_magnitude(90,MOON)==296
    assert signed_manda(90,SUN)==-134
    assert signed_manda(270,SUN)==134
    # Freeze moon anomaly at 90°, vary only solar apogee/anomaly.
    mean=6000
    assert all(tang_moon_local(mean,90,s)==5704 for s in range(360))
    assert kk_moon_local(mean,90,90)-5704==Fraction(-134,27)
    assert kk_moon_local(mean,90,270)-5704==Fraction(134,27)
    assert kk_moon_local(mean,90,0)==kk_moon_local(mean,90,180)==5704
    print("solar kappa | Tang moon′ | KK conditional moon′ | Difference′")
    for k in (0,45,90,135,180,225,270,315):
        a=tang_moon_local(mean,90,k)
        b=kk_moon_local(mean,90,k)
        print(k,float(a),float(b),float(b-a))
    # Input-frame arithmetic from external independent Indian witnesses.
    S=Fraction(134)
    dt_seconds=S/MIN_PER_CIRCLE*86400 # = 536 sec, approx ecliptic->time model
    generic=S*MEAN_MOON_DAILY_MIN/MIN_PER_CIRCLE
    simplified=S/27
    assert dt_seconds==536
    assert generic==Fraction(52997,10800)
    assert simplified==Fraction(134,27)
    assert (simplified-generic)*60==Fraction(67,20) # 3.35 arcsec
    # phase-crossing sensitivity at mean synodic speed, NOT historical eclipse forecast
    phase_speed=Fraction(360)/MONTH  # degrees/civil day
    shift_minutes=(simplified/Fraction(60))/phase_speed*1440
    assert 9 < shift_minutes < 10
    print("S max 134 arcmin => idealized time shift sec =",float(dt_seconds))
    print("Moon correction from 791 arcmin/day =",float(generic),"arcmin")
    print("KK simplified 1/27 correction =",float(simplified),"arcmin")
    print("difference between prescriptions arcsec =",float((simplified-generic)*60))
    print("1st-order mean synodic phase root shift min =",float(shift_minutes))
    print("PASS E1/E2 conditional dependency; historical E3 NOT claimed.")
if __name__=="__main__": main()
