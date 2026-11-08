# -*- coding: utf-8 -*-
"""历推114L：条件金历月全食比例，NASA现代事件仅为外部拟合负控。
标准库 Fraction；无原古历d值，不能称历史版刻证据。
NASA https://eclipse.gsfc.nasa.gov/LEcat5/LE1101-1200.html
"""
from fractions import Fraction

def ratio(I, C):
    return 2 * I * (15 - I) / ((10 + I) * (C - 10 - I))

def test():
    for C, bound in ((30, Fraction(4, 9)), (35, Fraction(1, 3))):
        vals = [ratio(Fraction(k, 100), C) for k in range(501)]
        assert vals[0] == 0
        assert vals[-1] == bound
        assert all(a <= b for a, b in zip(vals, vals[1:]))
    nasa = {
        "1182-06-18": (1987, 651),
        "1182-12-11": (2298, 1025),
        "1183-06-07": (2027, 548),
        "1186-04-05": (2261, 1016),
    }
    r = {day: Fraction(total, partial) for day, (partial, total) in nasa.items()}
    assert r["1182-12-11"] > Fraction(4, 9) > Fraction(1, 3)
    assert r["1186-04-05"] > Fraction(4, 9) > Fraction(1, 3)
    assert r["1182-06-18"] < Fraction(1, 3)
    assert r["1183-06-07"] < Fraction(1, 3)
    for day, value in r.items():
        print(day, f"{float(value):.9f}")
    print("PASS: conditional ratio and external controls; not a manuscript verdict")

if __name__ == "__main__":
    test()
