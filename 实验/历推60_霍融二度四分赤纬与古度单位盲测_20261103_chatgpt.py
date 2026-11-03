#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推60：汉漏“二度四分”连续/离散候选、古度换算、纬度灵敏度。
输入是地心回归太阳赤纬；无恒星星位，所以不额外施加岁差。
模型是候选重建，绝非已恢复汉代48箭逐刻表。
"""
from __future__ import annotations
import math

Y = 365.25
EPS = 23.72
OLD_START = 40.0
N = 20000

def declination(day: float) -> float:
    lam=math.radians(270 + 360*day/Y)
    return math.degrees(math.asin(math.sin(math.radians(EPS))*math.sin(lam)))

def daylight_ke(delta_deg: float, latitude_deg: float) -> float:
    ph=math.radians(latitude_deg)
    de=math.radians(delta_deg)
    return 100/math.pi*math.acos(-math.tan(ph)*math.tan(de))

def old_nine_day(day: float) -> float:
    return OLD_START + math.floor(min(day%Y,Y-day%Y)/9)

def declination_linear(delta: float, deg_per_ke: float = 2.4) -> float:
    return 50+delta/deg_per_ke

def declination_integer(delta: float, deg_per_ke: float = 2.4) -> float:
    return 50 + (1 if delta>=0 else -1)*math.floor(abs(delta)/deg_per_ke)

def stat(fn, lat: float=34.7, n: int=N) -> tuple[float,float,float]:
    largest = 0.
    ss = 0.
    argmax = 0.
    for i in range(n):
        t=(i+0.5)*Y/n
        d=declination(t)
        error=fn(t,d)-daylight_ke(d,lat)
        if abs(error)>largest:
            largest=abs(error)
            argmax=t
        ss+=error*error
    return largest,math.sqrt(ss/n),argmax

def main():
    models={
        "O9 fixed day-step":lambda t,d:old_nine_day(t),
        "S2.4 modern-degree linear":lambda t,d:declination_linear(d),
        "S2.4 modern-degree integer-toward-zero":lambda t,d:declination_integer(d),
        "S2.4 ancient Zhou degree (365.25 per circle)":lambda t,d:declination_linear(d,2.4*360/365.25),
        "S-linear normalized 20-ke swing":lambda t,d:50+20*d/(2*EPS)
    }
    for name,model in models.items():
        ma,rmse,at=stat(model)
        print(f"{name}: max={ma:.6f} ke, RMSE={rmse:.6f} ke, max_day={at:.3f}")
    for lat in (30.,32.,34.7,36.,40.):
        ma,rmse,_=stat(models["S2.4 modern-degree linear"],lat)
        print(f"lat={lat}: max={ma:.6f}, RMSE={rmse:.6f}")
    for lo,hi in [(0,2.4),(10,12.4),(20,22.4)]:
        print(f"delta {lo}->{hi}: {daylight_ke(hi,34.7)-daylight_ke(lo,34.7):.8f} ke")
    assert 2.42<stat(models["O9 fixed day-step"])[0]<2.43
    assert 0.30<stat(models["S2.4 modern-degree linear"])[0]<0.32
    assert 0.91<stat(models["S2.4 modern-degree integer-toward-zero"])[0]<0.94
    print("PASS: model comparisons only; no historical arrow values claimed.")

if __name__=="__main__":
    main()
