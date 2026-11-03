#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推59：102年霍融旧漏与48箭的可证伪候选模型。
Uses a simplified uniform tropical-solar-longitude phase; no stellar
coordinates and NO extra precession. This does not implement the original
Han 48-arrow table, whose individual values are not yet recovered.
"""
import math

LATITUDE=34.7
OBLIQUITY=23.72
TROPICAL_YEAR=365.25
N=10000

def day_ke(day, altitude=0):
    # Day 0 = northern winter solstice; mean solar longitude approximation.
    lam=math.radians((270+360*day/TROPICAL_YEAR)%360)
    eps=math.radians(OBLIQUITY)
    phi=math.radians(LATITUDE)
    delta=math.asin(math.sin(eps)*math.sin(lam))
    a=math.radians(altitude)
    cosH=(math.sin(a)-math.sin(phi)*math.sin(delta))/(math.cos(phi)*math.cos(delta))
    cosH=max(-1.0,min(1.0,cosH))
    return 100.0*math.acos(cosH)/math.pi

def old_nine_day_step(day):
    distance=min(day%TROPICAL_YEAR,TROPICAL_YEAR-(day%TROPICAL_YEAR))
    return 40+math.floor(distance/9)

def midpoint_arrow(day, divisions=48, rounding=None):
    interval=TROPICAL_YEAR/divisions
    midpoint=(math.floor(day/interval)+0.5)*interval
    x=day_ke(midpoint)
    if rounding:
        x=math.floor(x/rounding+0.5)*rounding
    return x

def scan(fn):
    errors=[]
    for i in range(N):
        day=(i+0.5)*TROPICAL_YEAR/N
        errors.append((abs(fn(day)-day_ke(day)),day))
    return max(errors)

def main():
    for d in (0,TROPICAL_YEAR/4,TROPICAL_YEAR/2,3*TROPICAL_YEAR/4):
        print("day",round(d,4),"geometry ke",round(day_ke(d),6))
    for label,func in [
        ("old-9d-step baseline40",old_nine_day_step),
        ("48-arrow midpoint exact",lambda t:midpoint_arrow(t,48)),
        ("48-arrow midpoint half-ke",lambda t:midpoint_arrow(t,48,0.5)),
        ("48-arrow midpoint whole-ke",lambda t:midpoint_arrow(t,48,1.0)),
        ("24-qi midpoint exact",lambda t:midpoint_arrow(t,24)),
    ]:
        err,when=scan(func)
        print(label,": maximum abs error",round(err,6),"ke /",round(14.4*err,3),"minutes at day",round(when,3))
    assert abs(day_ke(0)-40.1595821)<0.0001
    assert abs(day_ke(TROPICAL_YEAR/2)-59.8404179)<0.0001
    assert 2.2 < scan(old_nine_day_step)[0] < 2.5
    assert 0.5 < scan(lambda t:midpoint_arrow(t,48))[0] < 0.7
    print("PASS — numerical E1; no historical algorithm attribution.")

if __name__=="__main__":
    main()
