#!/usr/bin/env python3
"""J39 second E1/E2 experiment: eastern constants + Futian decimal protocol
from Isahaya Yoichi 2015, Univ Tokyo thesis "一なる天、異なる宙"
paper pp95-99. Source https://repository.dl.itc.u-tokyo.ac.jp/record/48267/files/B18097.pdf

All fractions are source-reported and not fitted. Tests show exact four-decimal
transfer of 金重修大明暦 constants (base 5230) to Persian Khitay calendar
(ten-thousandths/day, associated with 唐符天暦).
This is a documented algorithmic transmission analysis by Isahaya;
NOT a new independent read of the Persian original manuscript.
Do not equate the two solar correction coefficients without unit conversion.
"""

from fractions import Fraction

JIN_YEAR=365+Fraction(1274,5230)
JIN_LUNATION=29+Fraction(2775,5230)
PERSIAN_KHITAY_YEAR=365+Fraction(2436,10000)
PERSIAN_KHITAY_LUNATION=29+Fraction(5306,10000)

def convert_to_10000(source):
    return Fraction(round(source*10000),10000)

def khitay_solar_piece(n):
    """Isahaya 2015 p97: quadratic solar correction,
    units FROM Persian text; not modern physical degrees."""
    assert 0<=n<=364
    if n<182:
        return Fraction(2,9)*n*(182-n)
    return -Fraction(2,9)*(n-182)*(364-n)

def futian_solar_form(n):
    """Isahaya 2015 p97: Chinese 'degree'-unit prototype; do NOT equate
    magnitudes to Khitay quadratic without normalization."""
    assert 0<=n<=182
    return Fraction(1,3300)*n*(182-n)

def khitay_moon_piece(n):
    """Isahaya 2015 p98: 248-index piecewise lunar velocity correction.
    Output is in its native units, not a directly observed lunar longitude."""
    assert 0<=n<=248
    if n<124:
        return n*(124-n)
    return -(n-124)*(248-n)

def test():
    assert JIN_YEAR==Fraction(365*5230+1274,5230)
    assert JIN_LUNATION==Fraction(29*5230+2775,5230)
    assert convert_to_10000(JIN_YEAR)==PERSIAN_KHITAY_YEAR
    assert convert_to_10000(JIN_LUNATION)==PERSIAN_KHITAY_LUNATION
    solar_diff=PERSIAN_KHITAY_YEAR-JIN_YEAR
    moon_diff=PERSIAN_KHITAY_LUNATION-JIN_LUNATION
    assert solar_diff==Fraction(7,1307500)
    assert moon_diff==Fraction(19,2615000)
    assert 0<solar_diff<Fraction(1,20000)
    assert 0<moon_diff<Fraction(1,20000)
    print("JIN (base 5230) -> Persian Khitay (base 10000) exact rounded transfer:")
    for label,source,target,diff in (
      ("solar-year",JIN_YEAR,PERSIAN_KHITAY_YEAR,solar_diff),
      ("synodic-month",JIN_LUNATION,PERSIAN_KHITAY_LUNATION,moon_diff),
    ):
        print(label,"source=",float(source),"transferred=",float(target),
              "fractional days residual=",diff,
              "residual seconds=",float(diff*86400))

    assert khitay_solar_piece(0)==0
    assert khitay_solar_piece(182)==0
    assert khitay_solar_piece(364)==0
    assert khitay_solar_piece(91)>0
    assert khitay_solar_piece(273)<0
    assert futian_solar_form(0)==0
    assert futian_solar_form(182)==0
    assert futian_solar_form(91)>0
    # IDENTICAL parabola motif, but NOT identical numerical coefficient/unit.
    assert khitay_solar_piece(91)!=futian_solar_form(91)
    print("PASS solar quadratic 0/182/364 zero points; coefficients differ by units.")
    assert khitay_moon_piece(0)==0
    assert khitay_moon_piece(124)==0
    assert khitay_moon_piece(248)==0
    assert khitay_moon_piece(62)>0
    assert khitay_moon_piece(186)<0
    reference_anomalistic_lunar=Fraction(275546,10000)
    ninefold=Fraction(248,9)
    delta=ninefold-reference_anomalistic_lunar
    assert Fraction(0)<delta<Fraction(1,1000)
    print("PASS lunar 248/9 approx anomalistic lunar month:",
          float(ninefold),"vs manuscript-associated",float(reference_anomalistic_lunar),
          "diff days",float(delta))
    print("PROVENANCE: JIN astronomy constants, FUTIAN base-10000/math form,"
          " Persian Khitay selective combination.")
    print("HISTORICAL CAVEAT: no independently sight-read Persian original; "
          "solar or lunar correction formulas in a calendar-conversion chapter do "
          "not imply wholesale transfer of Chinese horoscopic interpretation.")
if __name__=="__main__":
    test()
