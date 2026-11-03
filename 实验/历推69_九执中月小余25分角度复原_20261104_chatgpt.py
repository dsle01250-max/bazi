#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理69：九执《推中月》“二十五”算位的量纲与余数穷举。

This checks a PRE-REGISTERED candidate interpretation rather than claiming a
settled manuscript reading. No modern new-moon times, places or ayanamsa used.
References: 《开元占经》卷104《推积日及小余章》《推中月章》;
《新唐书》卷28下; 《畴人传·瞿昙悉达》.
"""
from fractions import Fraction
from collections import Counter

BASE=703
VOID_PER_MONTH=330
FIRST_REMAINDER=169
EPOCH_MONTHS=705

def month_state(months, first=FIRST_REMAINDER):
    q,r=divmod(VOID_PER_MONTH*months+first,BASE)
    return 30*months-q,r

def angle_min_candidate(r):
    """Only if '下位二十五餘之，得者加上位' = add floor(r/25)."""
    assert 0<=r<BASE
    return r+r//25

def synodic_angle_min_exact(r):
    """Mean elongation for a physical fraction r/703 civil day."""
    return Fraction(180*r,173)

def prove():
    mean_month=Fraction(30*BASE-VOID_PER_MONTH,BASE)
    assert mean_month==Fraction(20760,703)
    assert Fraction(360,1)/mean_month==Fraction(2109,173) # deg/civil-day
    assert Fraction(360,1)/(mean_month*BASE)*60==Fraction(180,173)
    # A=1+1/25 is a 0.044444...% LOW approximation to the
    # 180/173 arcminutes per residue unit; not an astronomical ephemeris.
    assert Fraction(26,25)/Fraction(180,173)-1==Fraction(-1,2250)

    results=Counter()
    absolute_error=Fraction(0)
    max_abs=Fraction(0)
    for r in range(BASE):
        got=angle_min_candidate(r)
        exact=synodic_angle_min_exact(r)
        # Relative to truncation at whole arcminutes, this candidate
        # is either equal or one arcminute low for ALL 703 cases.
        results[got-(exact.numerator//exact.denominator)]+=1
        err=abs(Fraction(got)-exact)
        absolute_error+=err
        max_abs=max(max_abs,err)
    assert results==Counter({0:599,-1:104}),results
    assert max_abs==Fraction(222,173) # 1.28323699 arcmin

    day657,r657=month_state(0)
    day714,r714=month_state(EPOCH_MONTHS)
    assert (day657,r657)==(0,169)
    assert (day714,r714)==(20819,126)
    # Competing candidates at same integer D, from rounds 65--68:
    rems={"H-R: direct 169":126,"H-C: complementary r0=620":577,
          "H-598: 429+169 in one numerator":555}
    pred={name:angle_min_candidate(r) for name,r in rems.items()}
    assert pred=={"H-R: direct 169":131,
                  "H-C: complementary r0=620":600,
                  "H-598: 429+169 in one numerator":577}
    assert pred["H-C: complementary r0=620"]-pred["H-R: direct 169"]==469
    assert pred["H-598: 429+169 in one numerator"]-pred["H-R: direct 169"]==446

    print("mean lunar month in civil days =",float(mean_month))
    print("theoretical arcmin/r =",float(Fraction(180,173)))
    print("candidate untruncated arcmin/r =",float(Fraction(26,25)))
    print("all 703 remainders floor-control:",dict(results))
    print("max abs error in arcmin =",float(max_abs))
    print("mean abs error in arcmin =",float(absolute_error/BASE))
    print("candidate 714 angular increments (arcmin):",pred)
    print("PASS E1. Candidate reading of '二十五餘之' is NOT established.")
if __name__=="__main__":prove()
