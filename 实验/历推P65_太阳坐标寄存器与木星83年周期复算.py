#!/usr/bin/env python3
"""P65 reproducible audit: coordinate registers and Jupiter 83/76/7 cycle.
Stdlib only. No 360->365.25 mapping or P60 absolute longitude is fabricated.
"""
from decimal import Decimal as D, getcontext
from math import floor
getcontext().prec = 40

# Yano 1986 Table 2 widths: T=Taiyan li, Ch=Qiyao.
T_WIDTHS = [
    D("17.5"), D("12.75"), D("14.75"), D("11"), D("16.25"), D("1"),
    D("9.25"), D("30"), D("2.75"), D("14.25"), D("6.75"), D("18.75"),
    D("19.25"), D("18.75"), D("13"), D("9.5"), D("15.75"), D("5"),
    D("4.75"), D("17"), D("10.25"), D("23.5"), D("7.5"), D("11.25"),
    D("10") + D(19) / D(3040), D("17.75"), D("17.25"), D("9.75")
]
CH_WIDTHS = [
    17, 13, 14, 11, 16, 1, 10, 30, 3, 14, 7, 19, 19, 19,
    13, 9, 16, 5, 5, 17, 10, 23, 8, 11, 10, 18, 17, 10
]

# The solar-term table is 24 terms x 15 days, not the 28-hsiu width table.
SOLAR_TERM_COUNT = 24
DAYS_PER_TERM = 15
QR_SOLAR_DAY_POSITIONS = SOLAR_TERM_COUNT * DAYS_PER_TERM

# P60 frozen total-turtle period and P61 Futian candidate year.
P_TT = D("398.8861")
Y_FUTIAN = D("365.2450")
Y_TEXT_SUSPECT = D("365.2550")
Y_CHINESE_CONTROL = D("365.2500")

# Yano 1995 Qiyao Jupiter goal-year parameters.
Y = D(83)
A = D(76)
R = D(7)

def jd_julian(y, m, d, hour=0.0):
    if m <= 2:
        y -= 1
        m += 12
    return (floor(365.25 * (y + 4716))
            + floor(30.6001 * (m + 1))
            + d - 1524.5 + hour / 24.0)

def main():
    assert len(T_WIDTHS) == 28 and len(CH_WIDTHS) == 28
    assert sum(T_WIDTHS) == D("365.25625")
    assert sum(CH_WIDTHS) == 365
    assert QR_SOLAR_DAY_POSITIONS == 360

    p_qr = Y * Y_FUTIAN / A
    diff_days = P_TT - p_qr
    diff_seconds = diff_days * D(86400)
    implied_year = P_TT * A / Y

    p_qr_255 = Y * Y_TEXT_SUSPECT / A
    p_qr_250 = Y * Y_CHINESE_CONTROL / A
    neg_255_minutes = (p_qr_255 - P_TT) * D(1440)
    neg_250_minutes = (p_qr_250 - P_TT) * D(1440)

    rate = D(360) * R / (Y * Y_FUTIAN)
    relative = {}
    for date_delta in (56817, 56818):  # Yano date vs Niu/reki one-day alternative
        vals = [
            (D(date_delta) + D(hours) / D(24)) * rate % D(360)
            for hours in (18, 20, 22)
        ]
        relative[date_delta] = vals

    tuckerman_delta = D("150.0") - D("107.0")
    chart_delta = D("146.5") - D("103.79")

    # Yano 1995 Table 8: 794-02-14 UT0, Jupiter ecliptic longitude 143.23°.
    jd_epoch = jd_julian(794, 2, 14, 0)
    # Yano 1986: Jan15 1-3AM JST -> Jan14 16-18UT; midpoint 17UT.
    jd_1113 = jd_julian(1113, 1, 14, 17)
    # Aug6 9-11PM JST -> Aug6 12-14UT; midpoint 13UT.
    jd_1268 = jd_julian(1268, 8, 6, 13)
    absolute = {}
    for name, jd, observed in (
        ("1113", jd_1113, D("107.0")),
        ("1268", jd_1268, D("150.0")),
    ):
        dt = D(str(jd - jd_epoch))
        advance = (dt / (Y * Y_FUTIAN) * R * D(360)) % D(360)
        predicted = (D("143.23") + advance) % D(360)
        absolute[name] = (predicted, predicted - observed)

    # P60 cycle remainders: these are not absolute longitudes.
    remainders = {}
    for name, N in (("1113", D(165428)), ("1268", D(222245))):
        d = N - D(74)
        q = int(d // P_TT)
        r = d - D(q) * P_TT
        remainders[name] = (q, r)

    assert diff_seconds == D("9.7768421052631578947368421052631574400")
    assert abs(relative[56817][1] - D("43.053200632617122654260624202239559616")) < D("1e-25")
    assert abs(relative[56818][1] - D("43.136326878789233237897585495921453614")) < D("1e-25")
    assert remainders["1113"] == (414, D("215.1546"))
    assert remainders["1268"] == (556, D("390.3284"))

    print("ALL_ASSERTIONS_PASS")
    print("Yano Table2 T width sum =", sum(T_WIDTHS))
    print("Yano Table2 Ch width sum =", sum(CH_WIDTHS))
    print("T1308 solar table structural positions =", QR_SOLAR_DAY_POSITIONS)
    print("Conditional QR Jupiter P=83*365.2450/76 =", p_qr)
    print("P60 total-turtle P =", P_TT, "difference seconds/cycle =", diff_seconds)
    print("Implied year from P60 P*76/83 =", implied_year)
    print("Negative control year365.2550 P =", p_qr_255, "difference min =", neg_255_minutes)
    print("Negative control year365.2500 P =", p_qr_250, "difference min =", neg_250_minutes)
    print("Jupiter mean sidereal rate deg/day =", rate)
    for d, vals in relative.items():
        print("relative date-delta", d, "18/20/22h =", vals,
              "center residual vs Tuckerman 43 =", vals[1] - tuckerman_delta,
              "center residual vs chart 42.71 =", vals[1] - chart_delta)
    print("794 anchor absolute checks (prediction, residual to Tuckerman):", absolute)
    print("P60 N-74 remainders (q,r):", remainders)
    print("No QR360-to-Ch365.25 mapping emitted; no P60 absolute Jupiter lodge predicted.")

if __name__ == "__main__":
    main()
