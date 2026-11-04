#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理76：以矢野道雄1979论文实页为独立证据，复核九执月域与印度KK日行系数。

Source: Michio Yano (1979), 'The Chiuchih-li and the Ardharatrika-paksa:
On the True Daily Motion of the Moon', Journal of Indian and Buddhist Studies
27(2), printed pp. 956–953, especially p. 955, p. 954.
https://www.jstage.jst.go.jp/article/ibk1952/27/2/27_2_956/_pdf/-char/ja

Historical claims are restricted to printed source values and the local
daily-lunar-velocity formula. No Jiuzhi historic event chart or E3 is computed.
The hypothetical extra solar-coordinate term in 推均分 is *not* a textual emendation.
"""
from fractions import Fraction

SIX_MOON_SEGMENTS = (77, 71, 61, 47, 30, 10)  # arcminutes per 15° cell
TANG_MEAN_MOON = Fraction(790)                   # arcmin / civil day
TANG_APOGEE = Fraction(6) + Fraction(41,60)      # 6′41″ / civil day
KK_MEAN_MOON = Fraction(790) + Fraction(34,60)   # 790′34″ / civil day
KK_APOGEE = Fraction(6) + Fraction(40,60)        # 6′40″ / civil day

TANG_SHORTCUT = Fraction(9,10)
KK_SHORTCUT = Fraction(7,8)
CELL_WIDTH = Fraction(900)   # 15 degrees in arcminutes
PREV_HIGH_MOON_DEG_PER_DAY = Fraction(401,3600)

def verify():
    # Round 70 deduced a slope without looking at the 1979 Yano paper.
    # This is a new independent cross-source arithmetic fingerprint.
    assert PREV_HIGH_MOON_DEG_PER_DAY*60 == TANG_APOGEE
    tang_exact_coefficient = (TANG_MEAN_MOON-TANG_APOGEE)/CELL_WIDTH
    kk_exact_coefficient = (KK_MEAN_MOON-KK_APOGEE)/CELL_WIDTH
    assert tang_exact_coefficient == Fraction(46999,54000)
    assert kk_exact_coefficient == Fraction(871,1000)
    assert TANG_SHORTCUT-KK_SHORTCUT == Fraction(1,40)
    assert TANG_SHORTCUT > KK_SHORTCUT > tang_exact_coefficient
    assert tang_exact_coefficient < kk_exact_coefficient < KK_SHORTCUT

    assert tuple(d*TANG_SHORTCUT for d in SIX_MOON_SEGMENTS) == (
        Fraction(693,10), Fraction(639,10), Fraction(549,10),
        Fraction(423,10), Fraction(27), Fraction(9))
    # Chinese rule 'multiply by 9 and discard a decimal digit' (truncation
    # for positive magnitudes), recorded separately from continuous quotient.
    integer_tang_corrections = tuple(9*d//10 for d in SIX_MOON_SEGMENTS)
    assert integer_tang_corrections==(69,63,54,42,27,9)

    for delta in SIX_MOON_SEGMENTS:
        corrected_tang = delta * TANG_SHORTCUT
        corrected_kk = delta * KK_SHORTCUT
        # These are DIFFERENT HISTORICAL RULES, not measurements of physical accuracy.
        assert corrected_tang - corrected_kk == Fraction(delta,40)
        # Error relative to EACH system's own idealized local linear slope.
        assert corrected_tang - tang_exact_coefficient*delta == (
            TANG_SHORTCUT - tang_exact_coefficient)*delta
        assert corrected_kk - kk_exact_coefficient*delta == (
            KK_SHORTCUT - kk_exact_coefficient)*delta

    largest_delta=max(SIX_MOON_SEGMENTS)
    max_differential=Fraction(largest_delta,40)
    assert max_differential == Fraction(77,40)  # 1.925 arcmin/day
    assert max((TANG_SHORTCUT-tang_exact_coefficient)*d
               for d in SIX_MOON_SEGMENTS)==(TANG_SHORTCUT-tang_exact_coefficient)*77

    # Deliberately separate DIFFERENT correction magnitudes:
    # a ~2'/day lunar speed variant cannot by itself repair a 30'
    # absolute/relative velocity register error in a half-day example.
    E=Fraction(365)
    relative_daily=Fraction(730)
    model_time_sensitivity = abs(E/relative_daily -
                                 E/(relative_daily+max_differential))*1440
    assert 1 < model_time_sensitivity < 2  # minutes
    printed_register_residual=Fraction(60)*E/relative_daily
    assert printed_register_residual == 30  # arcminutes
    # Even on the same half-day, numerical daily-speed difference <1 arcmin;
    # distinct from 30' register-label residual.
    assert max_differential/2 < 1

    print("Round70 high-moon rate in arcminutes/day:",TANG_APOGEE)
    print("Tang moon mean/apogee arcminutes/day:",TANG_MEAN_MOON,TANG_APOGEE)
    print("KK moon mean/apogee arcminutes/day:",KK_MEAN_MOON,KK_APOGEE)
    print("Exact local-slope coefficients Tang, KK:",float(tang_exact_coefficient),
          float(kk_exact_coefficient))
    print("Historical simplified coefficients Tang=9/10; KK=7/8")
    print("Segment Δ | Tang continuous | KK continuous | delta in arcmin/day")
    for delta in SIX_MOON_SEGMENTS:
        print(delta,float(TANG_SHORTCUT*delta),float(KK_SHORTCUT*delta),
              float(delta/40))
    print("Chinese decimal truncation:",integer_tang_corrections)
    print("Largest local speed-rule difference:",float(max_differential),
          "arcmin/day")
    print("Conditional 365'/730' event-root sensitivity:",float(model_time_sensitivity),
          "minutes; not a historical prediction")
    print("Independent 30-arcmin register discrepancy still unresolved.")
    print("PASS E1 exact arithmetic; 1883 Gu 觀光 page not yet read; E3 not done.")

if __name__=="__main__":
    verify()
