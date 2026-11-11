#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J21: Tang Dayan moon dawn/dusk interpolation and 225-month rounding controls.
Inputs are source-transcribed; this is a suboperator test, NOT a 930 full ephemeris.
Run: python 实验/历推J21_大衍夜漏晨昏算位及6200取整反证_chatgpt.py
"""
from fractions import Fraction

DAYAN = Fraction(6701279, 243200)   # J18-J20: Dayan anomalistic month
QINTIAN = Fraction(198393, 7200)     # J19: Later Zhou Qintian month
N_ACC, N_CHOU = 22073, 15873         # P4071r1 original, Isahaya/Lin (2017) p157
DAY_KE, NIGHT_KE, TOTAL_KE = 48, 52, 100
SOURCE_WORD = "實仇日"              # NOT 实泛日

def ceil_fraction(x):
    return -(-x.numerator // x.denominator)

def transition(rate, night_ke):
    """Old Tang moon procedure: delta at dawn and dusk from midnight.
    rate is daily lunar travel already computed by an earlier algorithm.
    Does not compute the astronomical moon longitude or the old table's rounding.
    """
    morning = rate * Fraction(night_ke, 2 * TOTAL_KE)
    evening = rate - morning
    return morning, evening

def verify():
    assert SOURCE_WORD == "實仇日" and DAY_KE + NIGHT_KE == TOTAL_KE
    assert N_ACC - N_CHOU == 6200
    for p, residue, r1, r2 in (
        (DAYAN, Fraction(2089, 9728), Fraction(429121, 243200), Fraction(5889, 3800)),
        (QINTIAN, Fraction(7, 32), Fraction(1423, 800), Fraction(39, 25)),
    ):
        m = p * 225
        assert m.numerator // m.denominator == 6199
        assert ceil_fraction(m) == 6200
        assert round(m) == 6200
        assert N_ACC // p == 801 and N_CHOU // p == 576
        assert N_ACC - 801*p == r1 and N_CHOU - 576*p == r2
        assert r1 - r2 == residue
        assert 6200 - m == residue
    dawn, dusk = transition(Fraction(1), NIGHT_KE)
    assert dawn == Fraction(13, 50) and dusk == Fraction(37, 50)
    dawn_wrong, dusk_wrong = transition(Fraction(1), DAY_KE)
    assert dawn_wrong == Fraction(6, 25) and dusk_wrong == Fraction(19, 25)
    assert dawn - dawn_wrong == Fraction(1, 50)
    assert dusk_wrong - dusk == Fraction(1, 50)
    assert transition(Fraction(1337, 100), NIGHT_KE)[0] - transition(Fraction(1337, 100), DAY_KE)[0] == Fraction(1337, 5000)
    assert (Fraction(11, 50), Fraction(16, 50)) == (Fraction(22, 100), Fraction(32, 100))
    # Corresponding midnight-based LMT fractions in a uniform 100-ke model.
    assert dawn * 24 == Fraction(156, 25)  # 06:14:24
    assert dusk * 24 == Fraction(444, 25)  # 17:45:36
    print("PASS J21 | 52/200 = dawn 13/50 day; dusk 37/50 day")
    print("PASS J21 | 48-for-52 error = lunar_daily_rate / 50")
    print("PASS J21 | both 225P floor 6199, round/ceil 6200")
    print("PASS J21 | 22073 mod P vs 15873 mod P differ by 0.2147/0.21875 d")
    print("UNKNOWN | historical 實仇日 generator, P4071 moon longitude, epoch, phase")
if __name__ == "__main__":
    verify()
