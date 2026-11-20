#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P144 E1: 12^4 input-cancellation audit + 1583 leap-second-month noon-grid.
This is a *conditional* model, NOT a Ming Daitong li reimplementation.
The 1583 true/TOY boundary dates below are transferred from P143; they are
NOT independently recomputed here and MUST NOT be labelled Ming official qi.
"""
from datetime import date, timedelta

BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

def mod12(x):
    return x % 12

def bazi_ming(m, h):
    return mod12(4 - m - h)

def ziwei_shen(m, h):
    return mod12(m + 1 + h)

def residual(mb, hb, mz, hz):
    return mod12(bazi_ming(mb, hb) + ziwei_shen(mz, hz) - 5)

def audit_all():
    total = passed = cancelled = failures = 0
    for mb in range(12):
        for hb in range(12):
            for mz in range(12):
                for hz in range(12):
                    r = residual(mb, hb, mz, hz)
                    expected = mod12((mz-mb) + (hz-hb))
                    total += 1
                    passed += r == 0
                    cancelled += (mb != mz and hb != hz and r == 0)
                    failures += r != expected
    assert (total, passed, cancelled, failures) == (20736, 1728, 1584, 0)
    return total, passed, cancelled

def month_grid_1583():
    # P136 lunar source anchor, Gregorian proleptic local labels:
    # leap second month days 1..29 = 1583-03-24..1583-04-21.
    # At UTC+8 LOCAL NOON, modern true-term threshold first appears day 14
    # (Apr 06); P143 hypothetical pingqi toy starts day 16 (Apr 08).
    # These are not attested P144 Ming historical qi dates.
    start = date(1583, 3, 24)
    rows = []
    for day in range(1, 30):
        d = start + timedelta(days=day - 1)
        assert d <= date(1583, 4, 21)
        half = 2 if day <= 15 else 3
        modern_true = 2 if day <= 13 else 3
        toy_equal = 2 if day <= 15 else 3
        # For Ziwei leap-month natal Ming/Shen, following-month mZ=3
        # comes from Ming 7-volume ELECTRONIC transcription, not original leaf.
        # Equal-hour residual = 3-mB modulo 12.
        rows.append((day, d.isoformat(), half, modern_true, toy_equal,
                     residual(modern_true, 5, 3, 5),
                     residual(toy_equal, 5, 3, 5)))
    assert len(rows) == 29
    assert sum(r[2] == r[3] for r in rows) == 27
    assert sum(r[2] == r[4] for r in rows) == 29
    assert [r[0] for r in rows if r[3] != r[4]] == [14, 15]
    assert [r[0] for r in rows if r[5] != r[6]] == [14, 15]
    return rows

def examples():
    # 巳 h=5, 午 h=6; mZ=3, mB=2 or 3.
    assert residual(2, 5, 3, 5) == 1  # same clock, different months
    assert residual(2, 6, 3, 5) == 0  # two distinct inputs cancel
    assert residual(3, 5, 3, 5) == 0  # genuinely identical inputs
    assert BRANCHES[bazi_ming(2, 5)] == "酉"
    assert BRANCHES[ziwei_shen(3, 5)] == "酉"
    assert BRANCHES[bazi_ming(2, 6)] == "申"

if __name__ == "__main__":
    print("TOTAL/MIRROR/CANCELLED:", *audit_all())
    examples()
    rows = month_grid_1583()
    print("DAY GREGORIAN HALF MODERN_TRUE P143_TOY R_TRUE R_TOY")
    for row in rows:
        print(*row)
    print("PASS: full input-identity & conditional 1583 noon grid")
