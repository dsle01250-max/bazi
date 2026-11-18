#!/usr/bin/env python3
"""P61: Futian solar equation -> Total-Turtle 24-term rates.
Stdlib only. This reconstructs the solar variable-motion kernel, NOT an
absolute ecliptic/lodge zero point.
"""
from decimal import Decimal as D, ROUND_HALF_UP, getcontext

getcontext().prec = 40
FUTIAN_YEAR = D("365.2450")
TT_TEXT_YEAR = D("365.2550")
FORMAL_YEARS = D(469)
FORMAL_N = D(171300)

TERMS = (
    "冬至","小寒","大寒","立春","雨水","惊蛰","春分","清明","谷雨","立夏","小满","芒种",
    "夏至","小暑","大暑","立秋","处暑","白露","秋分","寒露","霜降","立冬","小雪","大雪"
)
TT_RATES = tuple(map(D,(
    "1.05","1.04","1.03","1.02","1.01","1.00","1.00","0.99","0.98","0.97","0.96","0.95",
    "0.95","0.96","0.97","0.98","0.99","1.00","1.00","1.01","1.02","1.03","1.04","1.05"
)))

def equation(x: D) -> D:
    # Futian 日躔差, degrees. Original “分” form = x(182-x)/33.
    return x * (D(182) - x) / D(3300)

def first_half_rates(year: D):
    step = year / D(24)
    out = []
    raw = []
    for k in range(12):
        x0 = D(k) * step
        x1 = D(k + 1) * step
        v = D(1) + (equation(x1) - equation(x0)) / (x1 - x0)
        raw.append(v)
        out.append(v.quantize(D("0.01"), rounding=ROUND_HALF_UP))
    return tuple(out), tuple(raw)

def full_rates(year: D):
    first, raw = first_half_rates(year)
    # 盈缩对称：夏至以后反向。
    return first + tuple(reversed(first)), raw

def audit():
    r245, raw245 = full_rates(FUTIAN_YEAR)
    r255, raw255 = full_rates(TT_TEXT_YEAR)
    assert r245 == TT_RATES
    # Important negative control: the rounded rate table alone cannot
    # distinguish 365.2450 from 365.2550.
    assert r255 == TT_RATES

    n245 = FORMAL_YEARS * FUTIAN_YEAR
    n255 = FORMAL_YEARS * TT_TEXT_YEAR
    assert n245 == D("171299.9050")
    assert FORMAL_N - n245 == D("0.0950")
    assert n255 == D("171304.5950")
    assert n255 - FORMAL_N == D("4.5950")
    implied = FORMAL_N / FORMAL_YEARS

    rows = []
    for i,(term,tt,calc) in enumerate(zip(TERMS,TT_RATES,r245), start=1):
        rows.append((i,term,tt,calc,calc-tt))
    return rows, implied, raw245, raw255

if __name__ == "__main__":
    rows, implied, _, _ = audit()
    print("ALL_ASSERTIONS_PASS")
    print("24/24 Futian-parabola rounded rates match TT")
    print("365.2550 also gives same rounded 24/24: rate table is not year-constant discriminator")
    print("469*365.2450 =", FORMAL_YEARS*FUTIAN_YEAR, "residual to 171300 =", FORMAL_N-FORMAL_YEARS*FUTIAN_YEAR)
    print("469*365.2550 =", FORMAL_YEARS*TT_TEXT_YEAR, "residual to 171300 =", FORMAL_YEARS*TT_TEXT_YEAR-FORMAL_N)
    print("171300/469 =", implied)
    print("NO_ABSOLUTE_SOLAR_LONGITUDE")
