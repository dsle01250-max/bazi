#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推77：九执《推月域》两法的全相位自洽性及跨15°分段边界误差。

Primary: 《开元占经》卷104, 唐《九执历》; repository 书籍/开元占经/ch1974.txt
Independent tech exposition: Michio Yano 1979, JIBS 27(2), pp.955-954
https://www.jstage.jst.go.jp/article/ibk1952/27/2/27_2_956/_pdf/-char/ja

E1 conditional model: 六段中心差连续分段线性插值；第一法以今日、昨日
定月的差作为日行；第二法选择指定时刻所处分段 B，用 floor(9B/10)
估计日行。均行790角分/日；高月远地点6角分41角秒/日。
研究用720个每0.5°的相位节点，非657年实际天象样本，绝非E3。
敏感度：today/yesterday/midpoint作为分段采样时刻的竞争情景；
仅today直接依用户现有原文“恒视月藏”的默认上下文，其他是负控。
"""
from fractions import Fraction as F
from math import sqrt
from datetime import date

SEGMENT_INCREMENT = (77,71,61,47,30,10)
CUMULATIVE = (0,77,148,209,256,286,296)
W = F(900)                  # arcminutes per 15-degree cell
CIRCLE = F(21600)           # full 360-degree zodiac
MEAN_MOON = F(790)          # arcminutes/day
APOGEE = F(401,60)          # 6 arcminutes 41 arcseconds / day
ANOMALY_DAILY = MEAN_MOON - APOGEE   # 783'19" / civil day
SAMPLES = 720               # centers of half-degree cells
QUADRANT_SIGNS = (-1,1,1,-1) # agrees with Yano 1979, p.955

def lunar_equation(kappa):
    """Signed equation of centre, piecewise linear in all 24 half-sign intervals."""
    x = F(kappa) % CIRCLE
    sign = -1 if x < 10800 else 1
    a = x % 10800
    if a > 5400:
        a = 10800-a
    j = min(int(a//W),5)
    value = F(CUMULATIVE[j]) + F(SEGMENT_INCREMENT[j])*(a-j*W)/W
    return sign*value

def local_cell(kappa):
    """Which 15-degree segment contains the selected anomaly, and direction."""
    x = F(kappa) % CIRCLE
    quadrant = int(x//5400)
    a = x % 5400
    if quadrant in (1,3):
        a = 5400-a
    index = min(int(a//W),5)
    return QUADRANT_SIGNS[quadrant], SEGMENT_INCREMENT[index]

def difference_method(today):
    yesterday = today - ANOMALY_DAILY
    return MEAN_MOON + lunar_equation(today)-lunar_equation(yesterday)

def shortcut_method(anchor):
    sign, step = local_cell(anchor)
    # The historical phrase is “乘月段以九乘之讫，直弃一位”.
    return MEAN_MOON + sign*F(9*step//10)

def julian_jdn(y,m,d):
    """Proleptic Julian calendar for a date-convention sensitivity control."""
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def mean_abs(errors):
    return sum(map(abs,errors), F(0))/len(errors)

def summarize():
    records=[]
    for i in range(SAMPLES):
        theta = F(i*30+15)  # 0.25°,0.75°, ... 359.75°; arcminutes
        previous = theta - ANOMALY_DAILY
        true_speed = difference_method(theta)
        anchors = {
            "today": theta,
            "yesterday": previous,
            "midpoint": (theta+previous)/2
        }
        errs={k: shortcut_method(v)-true_speed for k,v in anchors.items()}
        crosses = (theta//W != previous//W)
        records.append((theta, crosses, errs))
    errors_today = [r[2]["today"] for r in records]
    errors_yesterday = [r[2]["yesterday"] for r in records]
    errors_mid = [r[2]["midpoint"] for r in records]
    crossing = [r[2]["today"] for r in records if r[1]]
    staying = [r[2]["today"] for r in records if not r[1]]
    assert ANOMALY_DAILY==F(46999,60) and CUMULATIVE[-1]==296
    assert len(crossing)==624 and len(staying)==96
    assert abs(float(mean_abs(errors_today))-5.323758024691358)<1e-10
    assert abs(float(mean_abs(crossing))-5.9793143399810065)<1e-10
    assert abs(float(mean_abs(staying))-1.062641975308642)<1e-10
    assert abs(float(mean_abs(errors_yesterday))-5.285262242798354)<1e-10
    assert abs(float(mean_abs(errors_mid))-2.9309765432098764)<1e-10
    assert abs(float(max(map(abs,errors_today)))-17.963148148148147)<1e-10
    assert abs(float(max(map(abs,errors_mid)))-9.296481481481482)<1e-10
    # The 15-degree boundary crossing dominates. Midpoint is NOT attested.
    assert mean_abs(errors_mid) < mean_abs(errors_today)
    # Yano 1979 p953: 505-03-21 to 657-03-20 is 152 calendar years.
    # Gregorian vs Julian conversions are explicitly different.
    julian_days = julian_jdn(657,3,20)-julian_jdn(505,3,21)
    gregorian_days = (date(657,3,20)-date(505,3,21)).days
    lunations = F(8*235)
    j_lunar = lunations*F(20760,703)
    assert julian_days==55517 and gregorian_days==55516
    assert F(49,100) < (j_lunar-julian_days) < F(51,100)
    print("Jiuzhi anomalistic daily rate:",float(ANOMALY_DAILY/60),"degrees/day")
    print("cross 15° boundary:",len(crossing),"/",SAMPLES)
    for name,errors in (
        ("today",errors_today), ("yesterday",errors_yesterday), ("midpoint",errors_mid)):
        print(name, "MAE",float(mean_abs(errors)),
              "RMSE",sqrt(float(sum(e*e for e in errors)/len(errors))),
              "max abs",float(max(map(abs,errors))))
    print("same-cell MAE",float(mean_abs(staying)),
          "cross-cell MAE",float(mean_abs(crossing)))
    print("8 Metonic cycles=152 years=1880 synodic months;")
    print("using ONLY Jiuzhi civil mean month 20760/703:",
          float(j_lunar),"days")
    print("505-03-21 to 657-03-20: proleptic Julian",julian_days,
          "days; proleptic Gregorian",gregorian_days,"days")
    print("Julian residual days",float(j_lunar-julian_days),
          "but historical epoch time convention NOT established")
    print("PASS E1 conditional internal-consistency; no real 657/714 E3.")

if __name__ == "__main__":
    summarize()
