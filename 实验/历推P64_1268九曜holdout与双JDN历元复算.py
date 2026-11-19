#!/usr/bin/env python3
"""P64: reproduce 1268 Sukuyo horoscope holdout and common epoch audit.
Stdlib only. Historical positions are transcribed from Yano 1986 Table 3b.
No scale conversion is asserted; the 360/365 gate is explicit.
"""
from decimal import Decimal as D, getcontext
from math import floor, radians, sin

getcontext().prec = 30

# Yano 1986, Table 3a/3b, integer Julian Day Number convention.
JDN_1113 = D(2127596)
N_1113 = D(165428)
JDN_1268 = D(2184413)
N_1268 = D(222245)

E_1113 = JDN_1113 - N_1113
E_1268 = JDN_1268 - N_1268

# P63 preregistered Qiyao table prediction:
# Liqiu day 7 = Zhang 10 in the 724 table.
YEARS = D(1268 - 724)
PRECESSION_YEARS = D(83)
BASE_ZHANG = D(10)
OBSERVED_ZHANG = D(3)
CORRECTION = YEARS / PRECESSION_YEARS
PREDICTED_ZHANG = BASE_ZHANG - CORRECTION
RESIDUAL = PREDICTED_ZHANG - OBSERVED_ZHANG

# Yano 1986 Table 2 Ch column, ordered from Kui to Bi.
CH_WIDTHS = [17,13,14,11,16,1,10,30,3,14,7,19,19,19,
             13,9,16,5,5,17,10,23,8,11,10,18,17,10]

# Table 3b positions: source degree and comparison longitudes.
PLANETS = {
    "Sun": ("Chang", 12, D(3), D("139.5"), D("141.2")),
    "Moon": ("Ching", 8, D(6), D("91.0"), D("98.5")),
    "Jupiter": ("Chang", 12, D(10), D("146.5"), D("150.0")),
    "Mars": ("Pi", 5, D(13), D("71.8"), D("84.2")),
    "Saturn": ("Ching", 8, D(23), D("107.8"), D("109.1")),
    "Venus": ("Chen", 14, D(1), D("175.2"), D("177.3")),
    "Mercury": ("Hsing", 11, D(6), D("136.4"), D("129.3")),
    "Rahu": ("Fang", 18, D(1), D("232.3"), D("230.7")),
    "Ketu": ("Lou", 2, D(10), D("30.3"), D("23.36")),
}

def jd_julian(y, m, d, hour=0.0):
    if m <= 2:
        y -= 1
        m += 12
    return floor(365.25*(y+4716)) + floor(30.6001*(m+1)) + d - 1524.5 + hour/24.0

def sun_true_lon_low(jd):
    T = (jd-2451545.0)/36525.0
    L0 = (280.46646+36000.76983*T+0.0003032*T*T) % 360.0
    M = radians((357.52911+35999.05029*T-0.0001537*T*T+T*T*T/24490000.0) % 360.0)
    C = ((1.914602-0.004817*T-0.000014*T*T)*sin(M)
         +(0.019993-0.000101*T)*sin(2*M)+0.000289*sin(3*M))
    return (L0+C) % 360.0

def crossing_hour(y, m, d, target):
    lo = jd_julian(y,m,d,0.0)
    hi = lo + 1.0
    assert sun_true_lon_low(lo) < target < sun_true_lon_low(hi)
    for _ in range(80):
        mid = (lo+hi)/2
        if sun_true_lon_low(mid) < target:
            lo = mid
        else:
            hi = mid
    return ((lo+hi)/2 - jd_julian(y,m,d,0.0))*24.0

def main():
    assert E_1113 == D(1962168)
    assert E_1268 == D(1962168)
    assert JDN_1268-JDN_1113 == D(56817)
    assert N_1268-N_1113 == D(56817)
    assert sum(CH_WIDTHS) == 365
    assert YEARS == D(544)
    assert CORRECTION.quantize(D("0.000000001")) == D("6.554216867")
    assert PREDICTED_ZHANG.quantize(D("0.000000001")) == D("3.445783133")
    assert RESIDUAL.quantize(D("0.000000001")) == D("0.445783133")
    assert PLANETS["Sun"][2] == D(3)
    assert PLANETS["Jupiter"][2] == D(10)

    gc_ut = crossing_hour(1113,1,13,300.0)
    liqiu_ut = crossing_hour(1268,7,31,135.0)
    gc_jst = gc_ut + 9.0
    liqiu_jst = liqiu_ut + 9.0

    # 1113 alternatives: Niu/reki Jan14 vs Yano Jan15, 1-3AM local.
    jan14_elapsed = (24.0 + 1.0 - gc_jst, 24.0 + 3.0 - gc_jst)
    jan15_elapsed = (48.0 + 1.0 - gc_jst, 48.0 + 3.0 - gc_jst)
    # 1268 9-11PM local Aug6; term Jul31 local hour liqiu_jst.
    aug6_elapsed = (6*24.0 + 21.0 - liqiu_jst,
                    6*24.0 + 23.0 - liqiu_jst)
    assert 5.0 < jan14_elapsed[0] < 8.0
    assert 29.0 < jan15_elapsed[0] < 33.0
    assert 6.0*24 < aug6_elapsed[0] < 7.0*24

    print("ALL_ASSERTIONS_PASS")
    print("epoch1113=", E_1113, "epoch1268=", E_1268)
    print("JDN delta=", JDN_1268-JDN_1113, "accumulated-day delta=", N_1268-N_1113)
    print("Qiyao 724 baseline Zhang10; years=544; correction=", CORRECTION)
    print("predicted Zhang=", PREDICTED_ZHANG, "observed Zhang=3", "residual=", RESIDUAL)
    print("Yano Table2 Ch widths sum=", sum(CH_WIDTHS), "Qiyao solar-day table year=360")
    print("1113 Great Cold crossing UT hour=", gc_ut, "JST=", gc_jst)
    print("1113 Jan14 1-3AM JST elapsed=", jan14_elapsed, "hours")
    print("1113 Jan15 1-3AM JST elapsed=", jan15_elapsed, "hours")
    print("1268 Liqiu crossing UT hour=", liqiu_ut, "JST=", liqiu_jst)
    print("1268 Aug6 21-23 JST elapsed=", aug6_elapsed, "hours")
    print("No 360-to-365 conversion asserted.")
    print("No parameters refit on the 1268 holdout.")

if __name__ == "__main__":
    main()
