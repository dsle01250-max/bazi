#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推49 / standard-library exact tests for 1458 retrospective 1447 eclipse examples.

E1 arithmetic only. Sources are transcriptions of 交食推步法/假令上、假令下.
NOT a modern astronomical ephemeris or same-location time-scale validation.
"""
from decimal import Decimal as D, ROUND_DOWN

DAY= D("10000")
SECOND_PER_DAY=D("86400")

def seconds(part):
    return D(str(part))*SECOND_PER_DAY/DAY

def clock(s):
    h,m,sec=map(int,s.split(":"))
    return D(h*3600+m*60+sec)

def main():
    # 1447 solar: 定朔小余 + 时差 = 食甚定分
    solar_n=D("6869.09")
    solar_corr=D("609.57")
    max_s=solar_n+solar_corr
    assert max_s==D("7478.66")
    duration=D("576.35")
    first=max_s-duration
    last=max_s+duration
    sunrise=D("2453.59")
    sunset=DAY-sunrise
    assert (first,last,sunset)==(D("6902.31"),D("8055.01"),D("7546.41"))
    assert seconds(sunset-max_s)==D("585.3600")
    assert seconds(max_s)==D("64615.6224")
    assert seconds(first)==D("59635.9584")
    assert seconds(last)==D("69595.2864")
    assert seconds(sunset)==D("65200.9824")
    assert max_s<sunset<last

    # The original sunset 'unrecovered light' is a staged-truncation fingerprint:
    # 8.1239 - trunc4(67.75*8.1239/576.35) = 7.1690.
    magnitude=D("8.1239")
    intermediate=(sunset-max_s)*magnitude/duration
    truncated=intermediate.quantize(D("0.0001"),rounding=ROUND_DOWN)
    assert truncated==D("0.9549")
    assert magnitude-truncated==D("7.1690")
    assert intermediate.quantize(D("0.0001"))==D("0.9550")

    # 1447 lunar: 月食卯酉时差 has contradictory transcribed 88/87.
    phase=D("6214.625")
    before_you=phase-D("5000")
    assert before_you==D("1214.625")
    corr=(DAY-before_you)/D(100)
    assert corr==D("87.85375")
    transcribed_correct=D("87.8537")
    transcribed_wrong=D("88.8537")
    total=phase+transcribed_correct
    assert total==D("6302.4787")
    assert total.quantize(D("0.01"),rounding=ROUND_DOWN)==D("6302.47")
    assert phase+transcribed_wrong==D("6303.4787")
    assert seconds(transcribed_wrong-transcribed_correct)==D("8.6400")
    assert seconds(D("6302.47"))==D("54453.3408")

    # Raw cross-book clock differences are NOT validated observational errors.
    sun_delta=seconds(max_s)-clock("17:53:10")
    moon_delta=seconds(D("6302.47"))-clock("17:29:54")
    assert sun_delta==D("225.6224")
    assert moon_delta==D("-8540.6592")
    assert moon_delta-sun_delta==D("-8766.2816")

    # Conditional ancient degrees -> modern degrees using this book's 365.2575.
    anc_circle=D("365.2575")
    lat38=D("38")*D("360")/anc_circle
    lat38125=D("38.125")*D("360")/anc_circle
    assert D("37.45")<lat38<D("37.46")
    assert D("37.57")<lat38125<D("37.58")
    print("PASS solar 7478.66; ingress 6902.31; egress 8055.01")
    print("PASS sunset 7546.41, eclipse max before sunset by 585.36 s")
    print("PASS lunar (10000-1214.625)/100 = 87.85375; 88.8537 inconsistent")
    print("PASS lunar max from 87.8537 truncation: 6302.47; 8.64 s variant gap")
    print("PASS raw two-book time differences and difference-of-differences")
    print("HOLD: original manuscript image / local eclipse circumstances / UT-TT / time origins")
    print("HOLD: evidence of transmission, forecast accuracy or ancient latitude value")

if __name__=="__main__":
    main()
