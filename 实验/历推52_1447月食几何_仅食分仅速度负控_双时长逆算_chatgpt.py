#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推52：1447-09-24月全食平方根几何与不能只调单参数的严格反证。

Sources:
https://zh.wikisource.org/wiki/交食推步法/假令下
https://eclipse.gsfc.nasa.gov/LEcat5/LE1401-1500.html (08315)
Historical values: M=11.0110, v=1.046791, half durations U=679.61/J=176.75.
NASA 1447-09-24: umbral=211.3min, totality=80.5min, magnitude=1.3348.
E1 mathematical model, NOT evidence of historical actual parameter replacement.
Standard library only; no external ephemeris.
"""
from decimal import Decimal as D, getcontext
getcontext().prec=40

M0=D("11.0110")
V0=D("1.046791")
K=D("49.1992")  # effective constant under normalized decimal eclipse fractions
SEC_PER_PART=D("8.64")
DURATION_FACTOR=D(2)*SEC_PER_PART/D(60)  # 0.288 min per half-time part
NASA_U=D("211.3")  # U1-U4, in minutes
NASA_T=D("80.5")   # U2-U3, in minutes

def durations(m, v=V0):
    assert D(10)<=m<=D(25) and v>0
    outer=(m*(D(30)-m)).sqrt()
    inner=((m-D(10))*(D(25)-m)).sqrt()
    return DURATION_FACTOR*K*outer/v, DURATION_FACTOR*K*inner/v

def inverse_two_durations(target_u, target_t):
    r2=(target_t/target_u)**2
    a=D(1)-r2
    b=D(30)*r2-D(35)
    c=D(250)
    disc=(b*b-D(4)*a*c).sqrt()
    roots=[(-b-disc)/(D(2)*a),(-b+disc)/(D(2)*a)]
    return [(m,DURATION_FACTOR*K*(m*(D(30)-m)).sqrt()/target_u) for m in roots]

def main():
    # Upstream historical definition and hard upper bound on M.
    LIMIT=D("13.05")
    DISTANCE=D("3.470427")
    LAW=D("0.87")
    m_source=(LIMIT-DISTANCE)/LAW
    assert abs(m_source-M0)<D("0.00001")
    assert LIMIT/LAW == D(15)

    ancient_u,ancient_t=durations(M0)
    assert abs(ancient_u-D("195.72768"))<D("0.01")
    assert abs(ancient_t-D("50.90400"))<D("0.01")
    # Source printed half-time unit checks (intermediate truncations).
    outer_parts=ancient_u/DURATION_FACTOR
    inner_parts=ancient_t/DURATION_FACTOR
    assert abs(outer_parts-D("679.61"))<D(".01")
    assert abs(inner_parts-D("176.75"))<D(".01")

    # H0a: any possible M, with original v and K, max at M=15.
    max_u=DURATION_FACTOR*K*D(15)/V0
    assert max_u<NASA_U
    assert abs(max_u-D("203.04009491866"))<D(".0000001")
    min_velocity=DURATION_FACTOR*K*D(15)/NASA_U
    assert min_velocity<V0
    print("H0a no M alone: maximum umbral",max_u,
          "NASA",NASA_U,"gap_minutes",NASA_U-max_u)
    print("Speed must at least decrease to",min_velocity,"if K frozen")

    # H0b: M fixed, adjusting velocity cannot change total/umbral ratio.
    ancient_ratio=ancient_t/ancient_u
    modern_ratio=NASA_T/NASA_U
    assert abs(ancient_ratio-D(".260078519529"))<D(".00000001")
    assert abs(modern_ratio-D(".380974917179"))<D(".00000001")
    v_fit_only_speed=V0*ancient_u/NASA_U
    fit_u,fit_t=durations(M0,v_fit_only_speed)
    assert abs(fit_u-NASA_U)<D(".00001")
    assert abs(fit_t-D("54.9545911764"))<D(".0000001")
    assert NASA_T-fit_t>D(25)
    print("H0b no v alone: ratio ancient",ancient_ratio,"NASA",modern_ratio,
          "fit v",v_fit_only_speed,"totality only",fit_t)

    # Joint inversion: two algebraic roots, but source M <= 13.05/.87 =15.
    roots=inverse_two_durations(NASA_U,NASA_T)
    assert D(12)<roots[0][0]<D(13)
    assert D(23)<roots[1][0]<D(24)
    admissible=[(m,v) for m,v in roots if D(10)<=m<=LIMIT/LAW]
    assert len(admissible)==1
    fitted_m,fitted_v=admissible[0]
    assert abs(fitted_m-D("12.55415998673"))<D(".00000001")
    assert abs(fitted_v-D(".992409250735"))<D(".00000001")
    y_u,y_t=durations(fitted_m,fitted_v)
    assert abs(y_u-NASA_U)<D(".000001")
    assert abs(y_t-NASA_T)<D(".000001")
    fitted_distance=LIMIT-LAW*fitted_m
    assert abs(fitted_distance-D("2.12788081154"))<D(".00000001")
    assert DISTANCE-fitted_distance>D("1.34")
    print("Conditional joint inverse M",fitted_m,"effective v",fitted_v,
          "upstream candidate E",fitted_distance)
    print("Changes: fraction pct",D(100)*(fitted_m/M0-D(1)),
          "effective speed pct",D(100)*(fitted_v/V0-D(1)))
    print("Rejected high root",roots[1][0],"> historical maximum M=15")

    # Negative control: NASA umbral magnitude not established same scale as M/10.
    naive_m=D("1.3348")*D(10)
    naive_v=DURATION_FACTOR*K*(naive_m*(D(30)-naive_m)).sqrt()/NASA_U
    _,naive_t=durations(naive_m,naive_v)
    assert abs(naive_t-D("88.5219881984"))<D(".0000001")
    print("UNLICENSED naive scale M=10*NASA magnitude predicts total",naive_t,
          "NOT a valid historical conversion")

    print("PASS historical formula reproduction, H0a/H0b impossibility, unique constrained joint inverse")
    print("HOLD original images, eclipse magnitude scale, upstream coupled parameters and external-event tests")

if __name__=="__main__":
    main()
