#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P87 independent Japanese weekday phase cross-check.
Python 3 stdlib; does not prove ancient sunrise cutoffs or source genealogy.
"""
GAN, ZHI = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
WEEKDAY = ["月", "火", "水", "木", "金", "土", "日"]
def julian_jdn(y, m, d):
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def ganzhi(j):
    n = (j + 49) % 60
    return GAN[n % 10] + ZHI[n % 12]
def weekday(j):
    return WEEKDAY[j % 7]
def named_day(j, hour, cutoff):
    """Conditional day-naming rule; cutoff hours are hypothetical."""
    return j - int(hour < cutoff)
def main():
    # E2 historical labels; 1004 independently sourced from a guzhureki diary.
    rows = [
        ("1004 diary", (1004, 3, 12), None, "癸酉", "日"),
        ("1113 natal", (1113, 1, 15), 165428, "己酉", "水"),
        ("1268 natal", (1268, 8, 6), 222245, "丙午", "月"),
        ("1240 calendar", (1240, 11, 1), 212105, "丙午", "木"),
    ]
    J0 = julian_jdn(660, 2, 15)
    assert J0 == 1962168
    for name, date, D, g, w in rows:
        j = julian_jdn(*date)
        assert ganzhi(j) == g and weekday(j) == w, name
        if D is not None:
            assert j - D == J0, name
        print(name, j, ganzhi(j), weekday(j), "D=", D)
    j1004, j1113 = (julian_jdn(1004, 3, 12),
                    julian_jdn(1113, 1, 15))
    assert j1004 == 2087840 and j1113 == 2127596
    assert j1113 - j1004 == 39756
    assert (j1113 - j1004) % 7 == 3  # Sunday -> Wednesday
    assert ganzhi(j1113 - 1) == "戊申"
    assert weekday(j1113 - 1) == "火"  # if weekday follows old day
    assert weekday(j1113) == "水"      # if weekday follows midnight
    for hour in (2, 5, 8):
        old = named_day(j1113, hour, 3)
        dawn = named_day(j1113, hour, 7)
        print(f"hypothetical {hour:02d}:00 03cut {ganzhi(old)}/{weekday(old)} "
              f"07cut {ganzhi(dawn)}/{weekday(dawn)}")
        if hour == 5:
            assert old == j1113 and dawn == j1113 - 1
        else:
            assert old == dawn
    print("PASS: 4 historical weekday-date pairs, 3 supplied D anchors,"
          " Sunday-to-Wednesday phase, 3 hypothetical cutoff cases.")
    print("OPEN: original-day manuscript verification; sunrise actual time;"
          " linkage of T1299 direct-day and natal-weekday operators.")
if __name__ == "__main__":
    main()
