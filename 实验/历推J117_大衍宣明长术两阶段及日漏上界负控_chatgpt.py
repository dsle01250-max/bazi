#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J117 conditional historical lunar two-stage rate and leak diagnostic.
E1 Fraction arithmetic only; E2 manuscript words, E3 original facsimile OPEN.
This is NOT a complete ancient Xuanming long method or eclipse computation.
"""
from fractions import Fraction as F
import json

def run():
    T = F(8400)
    x = F("0.2763089285714285714")
    r0, r1, cum = F(628), F(740), F(2014)
    f = F(".7312585764828643")
    D = F(".02432614132353352")
    threshold = F(3, 4) - D / 3
    simple = r0 * x
    through = (r0 + r1) / 2
    diff = r1 - r0
    first = (through + diff * x / 2) * x
    variants = []
    for sign in (-1, +1):
        after_half = x + sign * first / (2*T)
        final = first - first * (through + diff * after_half)/T
        delta = (final - simple)*1440/T
        gap = (threshold - f)*1440 - delta
        assert F("0.55") < delta < F("0.58") and gap > F("14.7")
        variants.append(dict(sign=sign,final_count=float(final),shift_minutes=float(delta),remaining_minutes=float(gap)))
    max_D = (F("22.42") - F("19.75")) / 100
    min_gap = (F(3, 4) - max_D/3 - f)*1440
    assert min_gap > F(14)
    return dict(check="J117_CONDITIONAL_TWO_STAGE_PASS",simple_count=float(simple),
                first_count=float(first),first_only_shift_min=float((first-simple)*1440/T),
                variants=variants,initial_gap_min=float((threshold-f)*1440),
                conditional_monotone_max_D=float(max_D),
                conditional_monotone_remaining_min=float(min_gap),
                E3="OPEN",remote_CI="NOT_RUN")
if __name__ == "__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
