#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J70: Yuan/Ming calendar-house phase and Huang OCR arithmetic checks. E1 not E3."""
from fractions import Fraction as F
import json

def main():
    ty, tm = F("365.2575"), F("365.2578")
    y, m = F("17.35")-ty/24, F("17.35")-tm/24
    assert y == F("2.1309375") and m == F("2.130925")
    assert ty/12 == F("30.438125") and tm/12 == F("30.43815")
    wy = F("0.4")+F("25.2")+F("7.2")+y
    wm = F("5.3608")+F("25.2")+F("7.2")+m
    assert wy == F("34.9309375")
    assert wm == F("39.891725")
    assert wm-wy == F("4.9607875")
    assert wm-wy == (F("5.3608")-F("0.4"))+(m-y)
    tail = F("11.35")-y
    assert tail == F("9.2190625")
    hai = ty/12-tail-F("8.9575")
    assert hai == F("12.2615625")
    assert ty/12-F("9.1290625")-F("8.9575")==F("12.3515625")
    assert F("10.4")+F("25.2")+F("7.2")+y==F("44.9309375")
    assert F("15.2290625")!=ty/24 and F("15.1290625")!=ty/24
    print(json.dumps({
        "evidence":"E1 exact rational computations over E2 transmitted text, not E3 print",
        "Yuan_Zi_boundary_in_Nu":str(y),"Ming_Zi_boundary_in_Nu":str(m),
        "Yuan_winter_after_sum":str(wy),"Ming_winter_after_sum":str(wm),
        "winter_reference_difference":str(wm-wy),
        "Huang_Nu_tail_expected":str(tail),"Huang_Hai_Wei_expected":str(hai),
        "warnings":["Huang scan leaf unread; OCR suggestions are NOT verified original glyphs",
                    "Winter-relative difference is NOT a measured precession angle",
                    "Xing compiled, Wei edited; unique technical inventor unproven",
                    "Same generator and phraseology do not prove direct author-to-author transfer",
                    "No remote GitHub Actions CI"]
    }, ensure_ascii=False, indent=2))
if __name__=="__main__":main()
