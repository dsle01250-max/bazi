#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J139: calendar-phase discriminability; pure stdlib; no external downloads.
Observed value from Takesako 2020 p8: Meio6 2/1 "疾末61" (paper's report).
1494/1500 values below are conditional predictions, NOT manuscript observations.
"""
from fractions import Fraction

def julian_jdn(year: int, month: int, day: int) -> int:
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12*a - 3
    return day + (153*m + 2)//5 + 365*y + y//4 - 32083

def qname(e: int) -> str:
    assert 0 <= e < 248
    if e <= 62: return f"疾初{e}"
    if e <= 124: return f"疾末{124-e}"
    if e <= 186: return f"遅初{e-124}"
    return f"遅末{248-e}"

BASE = julian_jdn(1497, 2, 3)
DATES = {
    "1494-02-06": (1494, 2, 6, -1093, 133, "遅初9"),
    "1497-02-03": (1497, 2, 3, 0, 50, "疾初50"),
    "1497-03-04": (1497, 3, 4, 29, 63, "疾末61"),
    "1500-01-31": (1500, 1, 31, 1092, 206, "遅末42"),
}
PERIODS = {
    "T_short=248/9": Fraction(248,9),
    "T_qitai_long=27.5546": Fraction(137773,5000),
    "T_J127_candidate=27.5544": Fraction(172215,6250),
}

def continuous_phase(days: int, period: Fraction) -> Fraction:
    return (Fraction(50) + Fraction(days * 248, 1)/period) % 248

def main() -> None:
    for key, (y,m,d,expected_days,expected_e,expected_label) in DATES.items():
        days = julian_jdn(y,m,d)-BASE
        e = (50+9*days)%248
        assert (days,e,qname(e)) == (expected_days,expected_e,expected_label)
        print(key, "day_offset=",days, "E_short=",e, qname(e))
        print("  conditional long comparisons:",
              {name:round(float(continuous_phase(days,t)),6) for name,t in PERIODS.items()})
    assert qname((50+9*29)%248) == "疾末61"
    for t in list(PERIODS.values())[1:]:
        drift=Fraction(248,1)/t - 9
        assert drift > 0
        print("drift limit/day",round(float(drift),9),
              "three-year limits",round(float(drift*1093),6),
              "days per 0.5 limit",round(float(Fraction(1,2)/drift),3),
              "days per one limit",round(float(1/drift),3))
    print("PASS: E1 arithmetic; evidence-level E3 historical manuscript remains OPEN")

if __name__ == "__main__":
    main()
