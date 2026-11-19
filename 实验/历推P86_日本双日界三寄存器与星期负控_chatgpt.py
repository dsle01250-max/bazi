#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P86: three-registry calendar audit for historical Japanese Sukuyodo.
Python 3 standard library only. Checks arithmetic consistency, NOT historical proof.
Prior work: J95/J96 (2026-11-13); P86 adds weekday-cutover negative control.
"""
from dataclasses import dataclass
from typing import Optional

def julian_jdn(y: int, m: int, d: int) -> int:
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083

WEEKDAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
GAN = "甲乙丙丁戊己庚辛壬癸"
ZHI = "子丑寅卯辰巳午未申酉戌亥"

def stem_branch(jdn: int) -> str:
    n = (jdn + 49) % 60
    return GAN[n % 10] + ZHI[n % 12]

def weekday(jdn: int) -> str:
    return WEEKDAY[jdn % 7]

J0 = julian_jdn(660, 2, 15)  # day before the first counted day
assert J0 == 1962168

@dataclass(frozen=True)
class Case:
    name: str
    date: tuple
    hour: Optional[float]
    D: int
    ancient_ganzhi: str
    weekday_label: str

CASES = [
    Case("1113 natal", (1113, 1, 15), 2.0, 165428, "戊申", "Wednesday"),
    Case("1268 natal", (1268, 8, 6), 22.0, 222245, "丙午", "Monday"),
    Case("1240 calendar", (1240, 11, 1), None, 212105, "丙午", "Thursday"),
]

def traditional_jdn(jdn: int, hour: float, cutoff: float) -> int:
    # Only a conditional model; never infer this rule from these data alone.
    return jdn - (1 if hour < cutoff else 0)

def main() -> None:
    for c in CASES:
        j = julian_jdn(*c.date)
        assert j - c.D == J0, (c.name, "elapsed-day mismatch")
        assert weekday(j) == c.weekday_label
        assert ((c.D + 5) % 7) == (j % 7)  # D=1 is Sunday
        if c.hour is None:
            assert stem_branch(j) == c.ancient_ganzhi
            ancient = j
        else:
            ancient = traditional_jdn(j, c.hour, 3.0)
            assert stem_branch(ancient) == c.ancient_ganzhi
        print(c.name, "JDN", j, "D", c.D, "weekday", weekday(j),
              "ancient_ganzhi", stem_branch(ancient))
    j1113 = julian_jdn(1113, 1, 15)
    j1268 = julian_jdn(1268, 8, 6)
    assert j1113 == 2127596 and j1268 == 2184413
    assert j1268 - j1113 == 56817 == 222245 - 165428
    assert stem_branch(j1113) == "己酉"  # midnight-single-registry FAIL
    assert weekday(traditional_jdn(j1113, 2.0, 3.0)) == "Tuesday"
    # A same-cutoff, same-phase weekday register would say Tuesday, NOT 水曜.
    assert traditional_jdn(j1113, 2.0, 3.0) == julian_jdn(1113, 1, 14)
    assert traditional_jdn(j1268, 22.0, 3.0) == j1268
    print("PASS 3/3 D anchors; conditional 03 cutoff fits 2 natal day labels.")
    print("OPEN: historical weekday cutoff, original texts, 03 vs sunrise identification.")
if __name__ == "__main__":
    main()
