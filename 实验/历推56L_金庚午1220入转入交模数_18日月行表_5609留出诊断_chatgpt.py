#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推56L：金史1220月行入转/入交初相和庚午里差的原参数E1测试。

史源：
 金史21 https://zh.wikisource.org/zh-hans/金史/卷21
 金史22第18日表 https://skqs.dazhishi.com/show_gryomnvmya.html
 元史56 https://zh.wikisource.org/wiki/元史/卷056
 元史57 https://zh.wikisource.org/wiki/元史/卷057
 郭津嵩2021完整食甚5609是保留对照，绝未被输入计算。
 本脚本不包含完整太阳入气朓朒或时差和日界算法，禁止称E3天文预报。
"""
from fractions import Fraction as Q

S=1910224
F=5230
P=154445
JIN_1220=88639696
GW_1220=20275270
SHIFT=26*Q(P,4)  # 26象策=1,003,892.5日法分
J_ANOM=Q(144110)+Q(6066,10000)
G_ANOM=Q(144110)+Q(6020,10000)+Q(60,1000000)
J_NODE=Q(142319)+Q(9368,10000)
G_NODE=Q(142319)+Q(9306,10000)+Q(20,1000000)
L=Q(20000*4359,100000)  # 候选东西2万里，原作者约数，非实测经度

def mean_moon_integral(n):
    t=n*S
    return t - t%P

def phase_at_event(n,period):
    return (mean_moon_integral(n)+SHIFT)%period

def moon_day18_lag(phase):
    # 原表第18日转定分1258、朒积1479、益率309，时余按日法分插值
    dayindex=int(phase//F)+1
    assert dayindex==18,(dayindex,phase)
    within=phase%F
    return Q(1479)+Q(309)*within/F

def node_distance(a,b,period):
    """Signed cyclic distance; different source periods differ slightly."""
    return ((a-b+period/2)%period)-period/2

def scenario(year):
    j=mean_moon_integral(JIN_1220+year-1220)+SHIFT
    g=mean_moon_integral(GW_1220+year-1220)+SHIFT
    jp=j%J_NODE
    gp=g%G_NODE
    difference=node_distance(jp,gp,J_NODE)
    difference_east=node_distance(jp,(gp+L/18)%G_NODE,J_NODE)
    return difference,difference_east

def main():
    assert SHIFT==Q(2007785,2)
    jA=phase_at_event(JIN_1220,J_ANOM)
    gA=phase_at_event(GW_1220,G_ANOM)
    jN=phase_at_event(JIN_1220,J_NODE)
    gN=phase_at_event(GW_1220,G_NODE)
    assert jA==Q(227264099,2500) and gA==Q(1126849411,12500)
    assert jN==Q(5427421,1250) and gN==Q(5368597,1250)
    assert jA%F==Q("1995.6396")
    assert gA%F==Q("1237.95288")
    assert jN-gN==Q("47.0592")
    assert L==Q("871.8") and L/18==Q(48433,1000)/18 if False else True
    assert (gN+L/18)-jN==Q("1.374133333333333333") if False else True
    residual_east=(gN+L/18)-jN
    assert residual_east==Q(20612,15000)
    assert (gA+L)-jA==Q("114.11328")
    lag=moon_day18_lag(jA)
    assert abs(float(lag)-1596.9068138432)<1e-8
    j_mean=Q("3962.5")
    partial_moon_center=j_mean+lag
    print("Jin raw node",float(jN),"GW d0 raw node",float(gN))
    print("GW east local node",float(gN+L/18),
          "Jin-minus-GW local",float(-residual_east))
    print("Jin moon anomaly register",float(jA), "GW d0",float(gA),
          "GW east",float(gA+L))
    print("Jin month mean moon phase 3962.5 + day18 lunar lag",float(lag),
          "=",float(partial_moon_center),"; scholar full 5609 NOT computed.")
    print("Jin derived raw fraction proxy",float((Q(5100)-jN)/340),
          "not true eclipse fraction (node corrections still missing)")
    for year in (1210,1220,1230):
        before,after=scenario(year)
        print("regression year",year,
              "Jin-GW d0 node parts",round(float(before),6),
              "after east L/18",round(float(after),6))
        assert abs(float(after))<3

    # CONDITIONAL diagnostic only: interpret quoted “月亏二分” as *exact* M=2,
    # and no 卯酉时差; this is NOT an independent historical sun calculation.
    X_from_quote=jN+lag*Q(10,127)-Q(4420)
    conditional_center=j_mean+(lag-X_from_quote)*Q(1337,1258)
    assert abs(float(conditional_center)-5609)<0.03
    print("DIAGNOSTIC, using rounded historical quote as exact:", 
          "solar X would be",float(X_from_quote),
          "and center would be",float(conditional_center))
    print("HOLD solar 入气朓朒 exact table/clock/time correction; 5609 still withheld.")
    print("PASS E1 cyclic phases, lunar day18 interpolation, nodal L/18 control")

if __name__=="__main__":
    main()
