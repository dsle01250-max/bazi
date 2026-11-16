#!/usr/bin/env python3
"""J172: exact Xuanming epoch variants, winter-solstice and mean-new-moon anchors."""
from fractions import Fraction

U = 8400
P = 60 * U
C = 44055
M = 248057
R = 91371
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def ganzhi(index: int) -> str:
    index %= 60
    return STEMS[index % 10] + BRANCHES[index % 12]

def calc(n: int) -> dict:
    w = ((n % P) * C) % P
    leap = ((n % M) * R) % M
    s = (w - leap) % P
    wd, wr = divmod(w, U)
    sd, sr = divmod(s, U)
    return {
        "N": n, "W": w, "L": leap, "S": s,
        "winter_day": ganzhi(wd), "winter_remainder": wr,
        "mean_new_moon_day": ganzhi(sd), "mean_new_moon_remainder": sr,
        # 84 sub-units per traditional Xuanming ke; 100 ke/day.
        "winter_ke": Fraction(wr, 84),
        "mean_new_moon_ke": Fraction(sr, 84),
    }

a = calc(7070130)
b = calc(7070138)

assert (a["W"], a["L"], a["S"]) == (57150, 173467, 387683)
assert (a["winter_day"], a["mean_new_moon_day"]) == ("庚午", "庚戌")
assert b["W"] == 409590 and b["L"] == 160264 and b["S"] == 249326
assert (b["winter_day"], b["mean_new_moon_day"]) == ("壬子", "癸巳")
assert b["winter_ke"] == Fraction(1065, 14)  # 76.071428...
assert b["mean_new_moon_ke"] == Fraction(409, 6)  # 68.166666...
assert round(float(b["winter_ke"]), 2) == 76.07
assert round(float(b["mean_new_moon_ke"]), 2) == 68.17

for result in (a, b):
    print(result)
