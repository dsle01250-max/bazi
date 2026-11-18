#!/usr/bin/env python3
"""P58: Jupiter Zonggui synodic-phase audit and editorial divergence.
Source recensions: 《星学大成》卷14 versus 《图书集成》艺术典卷578;
independent CONTROL is Song 《观天历法下》 segment table.
This does NOT reconstruct a Jupiter longitude, since the printed sunrise
solar medium-true position, phase table, and interpolation are missing.
No third-party packages.
"""
from decimal import Decimal as D, getcontext
import csv,sys
getcontext().prec=32
CYCLE=D("398.8861")
CONSTANT_SHIFT=D(74)
REVERSE_DAYS_WITH_HALF_MIAO=D("46.94105")
CONTROL=[
("晨伏",17,3),("晨疾初",28,6),("晨疾末",28,5),
("晨迟初",28,4),("晨迟末",28,1),("晨留",24,0),
("晨退",46,-5),("夕退",46,-5),("夕留",24,0),
("夕迟初",28,1),("夕迟末",28,4),
("夕疾初",28,5),("夕疾末",28,6),("夕伏",17,3)
]
def cycle(N):
    T=D(N)-CONSTANT_SHIFT
    # Decimal's remainder for negative values follows dividend; floor
    # division plus explicit correction makes modulo range nonnegative.
    q=int(T//CYCLE)
    r=T-D(q)*CYCLE
    if r<0:
        q-=1
        r+=CYCLE
    assert D(0)<=r<CYCLE
    assert D(q)*CYCLE+r==T
    return q,r
def impossible_readings():
    # Treat “夕顺同上” as same duration; two separate 213-day
    # direct phases alone exceed the entire 398.8861-day synodic cycle.
    assert D(2)*D(213)+D(2)*D(17)==D(460)>CYCLE
    conservative=D(2)*(D(17)+D(213)+REVERSE_DAYS_WITH_HALF_MIAO)
    assert conservative==D("553.88210")
    A=D(2)*(D(17)+D(213)+D(113)+REVERSE_DAYS_WITH_HALF_MIAO)
    B=D(2)*(D(17)+D(213)+D(213)+D("46.9410"))
    assert A==D("779.88210")
    assert B==D("979.8820")
    # Even after committing to 2伏 and 2逆, only 271.0040 days
    # remain for two direct and two station phases.
    remaining=CYCLE-D(34)-D(2)*REVERSE_DAYS_WITH_HALF_MIAO
    each=(remaining/D(2))
    assert remaining==D("271.0040") and each==D("135.5020")
    # Contradiction does not certify which digit or segmentation is corrupt.
    return conservative,A,B,remaining,each
def control_check():
    assert len(CONTROL)==14
    times=sum(days for _,days,_ in CONTROL)
    advance=sum(degree for _,_,degree in CONTROL)
    assert times==398
    assert advance==28
    # The separate 观天历 table uses a distinct 398-day integer
    # segmentation; 0.8861 day remainder cannot be transplanted from
    # Zonggui or silently treated as a fifteenth phase.
    assert CYCLE-D(times)==D("0.8861")
    assert sum(d for name,d,deg in CONTROL if name in ("晨留","夕留"))==48
    return times,advance
class HistoricalInputMissing(ValueError):
    pass
def absolute_jupiter_longitude(N, solar_true_longitude=None,
                               verified_phase_table=None, initial_phase=None):
    if (solar_true_longitude is None or verified_phase_table is None
        or initial_phase is None):
        raise HistoricalInputMissing("Cannot infer historical Jupiter absolute "
               "longitude from synodic residue alone: solar true longitude, "
               "validated piecewise phase law and zero reference all required")
    raise HistoricalInputMissing("Complete formula not yet specified; no "
                                 "fabricated interpolation permitted")
def run():
    impossible_readings()
    control_check()
    out=[]
    for label,N in [("1129_formal",171300),("930_natal_Julian_conditional",98848),
                    ("1531_anchor_Julian_conditional",318122),
                    ("1113_Japan_conditional",165428),
                    ("1268_Japan_conditional",222245)]:
        q,r=cycle(N)
        out.append((label,N,q,str(r),str(r/CYCLE),
                    "E1 synodic residual only, NOT an absolute zodiac lodge"))
    try: absolute_jupiter_longitude(171300)
    except HistoricalInputMissing:pass
    else:raise AssertionError("partial algorithm must not invent longitude")
    return out
if __name__=="__main__":
    out=run()
    if "--csv" in sys.argv:
        writer=csv.writer(sys.stdout)
        writer.writerow(["sample","N","cycles_q","synodic_day_remainder",
                         "fraction_of_cycle","scope"])
        writer.writerows(out)
    else:
        print("ALL_ASSERTIONS_PASS")
        for row in out:print(*row)
        print("P58_TWO_213_DIRECT_PHASES_PLUS_2_FU_DAYS = 460 > 398.8861")
        print("P58_XING_113_STATION_TOTAL 779.88210 > 398.8861")
        print("P58_JITU_213_STATION_TOTAL 979.8820 > 398.8861")
        print("CONTROL_观天历: 14 phases 398 whole days, net 28 old degrees")
        print("UNRESOLVED: original station/day segmentation, Sun degree, phase zero")
