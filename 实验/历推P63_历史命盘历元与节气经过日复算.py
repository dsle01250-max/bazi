#!/usr/bin/env python3
"""P63: audit two Japanese Sukuyo horoscope dates, solar-term day indexing,
and accumulated-day epochs. Stdlib only.

The Meeus low-order Sun is used ONLY to locate term-crossing times.
It is NOT used to infer historical lodge degrees.
"""
from math import floor, radians, sin
from decimal import Decimal as D

def jd_julian(y, m, d, hour=0.0):
    if m <= 2:
        y -= 1
        m += 12
    return floor(365.25 * (y + 4716)) + floor(30.6001 * (m + 1)) + d - 1524.5 + hour / 24.0

def jd_to_julian(jd):
    z = floor(jd + 0.5)
    f = jd + 0.5 - z
    a = z
    b = a + 1524
    c = floor((b - 122.1) / 365.25)
    dd = floor(365.25 * c)
    e = floor((b - dd) / 30.6001)
    day = b - dd - floor(30.6001 * e) + f
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    return year, month, day

def sun_true_lon_low(jd):
    T = (jd - 2451545.0) / 36525.0
    L0 = (280.46646 + 36000.76983*T + 0.0003032*T*T) % 360.0
    M = radians((357.52911 + 35999.05029*T - 0.0001537*T*T + T*T*T/24490000.0) % 360.0)
    C = ((1.914602 - 0.004817*T - 0.000014*T*T) * sin(M)
         + (0.019993 - 0.000101*T) * sin(2*M)
         + 0.000289 * sin(3*M))
    return (L0 + C) % 360.0

def crossing(y, m, d, target):
    lo = jd_julian(y, m, d, 0.0)
    hi = lo + 1.0
    assert sun_true_lon_low(lo) < target < sun_true_lon_low(hi)
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if sun_true_lon_low(mid) < target:
            lo = mid
        else:
            hi = mid
    jd = (lo + hi) / 2.0
    return (jd - jd_julian(y, m, d, 0.0)) * 24.0

def sexagenary_index(y, m, d):
    # JDN+49 mod 60; 2000-01-07 is 甲子 (index 0).
    jdn = int(jd_julian(y, m, d, 0.0) + 0.5)
    return (jdn + 49) % 60

def main():
    # Primary dates and accumulated-day figures.
    jd1113 = jd_julian(1113, 1, 14)
    jd1268 = jd_julian(1268, 8, 6)
    epoch1113 = jd1113 - 165428
    epoch1268 = jd1268 - 222245

    assert sexagenary_index(1113, 1, 14) == 44  # 戊申
    assert sexagenary_index(1268, 8, 6) == 42   # 丙午
    assert jd_to_julian(epoch1113) == (660, 2, 14.0)
    assert jd_to_julian(epoch1268) == (660, 2, 15.0)

    date_delta = jd1268 - jd1113
    n_delta = 222245 - 165428
    assert date_delta == 56818
    assert n_delta == 56817
    assert date_delta - n_delta == 1

    # Modern solar term crossings (date-index control only).
    gc_ut = crossing(1113, 1, 13, 300.0)
    liqiu_ut = crossing(1268, 7, 31, 135.0)
    gc_local = gc_ut + 9.0
    liqiu_local = liqiu_ut + 9.0

    # Local hour ranges represented by the historical double-hour labels.
    gc_elapsed = (24.0 + 1.0 - gc_local, 24.0 + 3.0 - gc_local)
    liqiu_elapsed_days = ((6*24.0 + 21.0 - liqiu_local),
                          (6*24.0 + 23.0 - liqiu_local))
    gc_day = int(gc_elapsed[0] // 24.0) + 1
    liqiu_day = int(liqiu_elapsed_days[0] // 24.0) + 1
    assert gc_day == 1
    assert liqiu_day == 7

    # Qiyao 724 table predictions in its own QR360 coordinate only.
    p1113 = D(8) - D(389) / D(83)       # Great Cold day 1: 女8
    p1268 = D(10) - D(544) / D(83)      # Liqiu day 7: 张10
    assert p1113.quantize(D("0.000001")) == D("3.313253")
    assert p1268.quantize(D("0.000001")) == D("3.445783")

    print("ALL_ASSERTIONS_PASS")
    print("1113 date Julian=1113-01-14, sexagenary index=戊申")
    print("1268 date Julian=1268-08-06, sexagenary index=丙午")
    print("inferred epoch 1113:", jd_to_julian(epoch1113))
    print("inferred epoch 1268:", jd_to_julian(epoch1268))
    print("epoch difference days:", epoch1268 - epoch1113)
    print("date elapsed days:", date_delta, "accumulated-day delta:", n_delta)
    print("1113 Great Cold crossing UT hour:", gc_ut, "local approx:", gc_local)
    print("1113 birth interval after crossing, hours:", gc_elapsed, "term day:", gc_day)
    print("1268 Liqiu crossing UT hour:", liqiu_ut, "local approx:", liqiu_local)
    print("1268 birth interval after crossing, days:", tuple(x/24 for x in liqiu_elapsed_days), "term day:", liqiu_day)
    print("QR360 predictions only: 1113 女", p1113, "; 1268 张", p1268)
    print("No numeric residual against CN365.25 chart degrees computed.")
    print("P62 0.123253 residual is invalid: wrong 1113 day index and incompatible scales.")

if __name__ == "__main__":
    main()
