#!/usr/bin/env python3
"""P66: Total-Turtle Jupiter phase test on the 1113 and 1268 historical charts.

Stdlib only.
Key design:
- stage classification uses N-74 and P60 frozen period/combined boundaries;
- no absolute lodge zero is required;
- quantitative elongation is a conditional E2+ model using average segment rates,
  not declared a strict blind E3 result.
"""
from decimal import Decimal as D, getcontext
getcontext().prec = 40

P = D("398.8861")
F = D("17")
R = D("46.94105")
SL = P / D(2) - F - R
TT_CIRC = D("365.2550")
CH_CIRC = D(365)

CH_WIDTHS = tuple(map(D, (
    17,13,14,11,16,1,10,30,3,14,7,19,19,19,
    13,9,16,5,5,17,10,23,8,11,10,18,17,10
)))

B0 = D(0)
B1 = F
B2 = F + SL
B3 = B2 + R
B4 = B3 + R
B5 = B4 + SL
B6 = P

def positive_mod(x, m):
    y = x % m
    return y if y >= 0 else y + m

def remainder(N):
    d = D(N) - D(74)
    q = d // P
    return int(q), d - q * P

def coarse_stage(r):
    if B0 <= r < B1:
        return "晨伏"
    if B1 <= r < B2:
        return "晨顺/晨留联合段"
    if B2 <= r < B3:
        return "晨逆"
    if B3 <= r < B4:
        return "夕退"
    if B4 <= r < B5:
        return "夕留/夕顺联合段"
    if B5 <= r < B6:
        return "夕伏"
    raise ValueError(r)

def ch_start(index_one_based):
    return sum(CH_WIDTHS[:index_one_based-1], D(0))

def main():
    assert SL == D("135.50200")
    assert (B1,B2,B3,B4,B5,B6) == (
        D("17"), D("152.50200"), D("199.44305"),
        D("246.38410"), D("381.88610"), D("398.8861")
    )
    assert sum(CH_WIDTHS) == CH_CIRC

    q1113,r1113 = remainder(165428)
    q1268,r1268 = remainder(222245)
    assert (q1113,r1113) == (414,D("215.1546"))
    assert (q1268,r1268) == (556,D("390.3284"))
    assert coarse_stage(r1113) == "夕退"
    assert coarse_stage(r1268) == "夕伏"

    # ±1 accumulated-day sensitivity.
    for n in (165427,165428,165429):
        assert coarse_stage(remainder(n)[1]) == "夕退"
    for n in (222244,222245,222246):
        assert coarse_stage(remainder(n)[1]) == "夕伏"

    # Yano fixed-Ch coordinates.
    # Chinese lodge sequence starts Kui=1; Ching/井=8, Chang/张=12, Nu/女=24.
    start_ching = ch_start(8)
    start_chang = ch_start(12)
    start_nu = ch_start(24)
    assert start_ching == D(82)
    assert start_chang == D(136)
    assert start_nu == D(299)

    sun1113 = start_nu + D("5.19")
    jup1113 = start_ching + D("21.30")
    sep1113 = positive_mod(jup1113 - sun1113, CH_CIRC)

    sun1268 = start_chang + D(3)
    jup1268 = start_chang + D(10)
    sep1268 = positive_mod(jup1268 - sun1268, CH_CIRC)

    assert sun1113 == D("304.19") and jup1113 == D("103.30")
    assert sep1113 == D("164.11")
    assert sep1268 == D(7)

    # Conditional interpolation: 1113, after the inferred opposition boundary.
    t_after_opp = r1113 - B3
    retro_rate = D("4.91855") / R
    sun_rate_1113 = D("1.03")  # 大寒 from P61/TT solar rate table
    pred1113_tt = TT_CIRC / D(2) - (sun_rate_1113 + retro_rate) * t_after_opp
    pred1113_ch = pred1113_tt * CH_CIRC / TT_CIRC
    resid1113 = pred1113_ch - sep1113

    # Conditional interpolation: 1268, count backward from final conjunction.
    to_conj = P - r1268
    direct_rate = D(4) / F
    sun_rate_1268 = D("0.98")  # 立秋 from P61/TT solar rate table
    pred1268_tt = (sun_rate_1268 - direct_rate) * to_conj
    pred1268_ch = pred1268_tt * CH_CIRC / TT_CIRC
    resid1268 = pred1268_ch - sep1268

    assert t_after_opp == D("15.71155")
    assert to_conj == D("8.5577")
    assert abs(pred1113_ch - D("164.6832722418122370021594292539126426091")) < D("1e-30")
    assert abs(resid1113 - D("0.5732722418122370021594292539126426091")) < D("1e-30")
    assert abs(pred1268_ch - D("6.368520289209714083714278582167011443255")) < D("1e-30")
    assert abs(resid1268 - D("-0.631479710790285916285721417832988556745")) < D("1e-30")

    # Repair-lattice ranking against Shoushi parameters; no textual emendation.
    def shoushi_l1(S):
        L = SL - S
        score = (abs(F-D("16.86")) + abs(S-D(112))
                 + abs(L-D(24)) + abs(R-D("46.58")))
        return L, score
    L112,s112 = shoushi_l1(D(112))
    L113,s113 = shoushi_l1(D(113))
    assert (L112,s112) == (D("23.50200"),D("0.99905"))
    assert (L113,s113) == (D("22.50200"),D("2.99905"))

    # P67 preregistration: conditional P4071 N from P58.
    _,r930 = remainder(98848)
    after_retro_930 = r930 - B4
    assert r930 == D("249.1333")
    assert after_retro_930 == D("2.74920")
    assert after_retro_930 < L112 and after_retro_930 < L113

    print("ALL_ASSERTIONS_PASS")
    print("boundaries =", (B0,B1,B2,B3,B4,B5,B6))
    print("1113:", q1113,r1113,coarse_stage(r1113), "historical east elongation Ch=",sep1113)
    print("1268:", q1268,r1268,coarse_stage(r1268), "historical east elongation Ch=",sep1268)
    print("1113 conditional linear prediction Ch=",pred1113_ch,"residual=",resid1113)
    print("1268 conditional linear prediction Ch=",pred1268_ch,"residual=",resid1268)
    print("repair lattice: S112 L=",L112,"score=",s112,"; S113 L=",L113,"score=",s113)
    print("P67 prereg 930 remainder=",r930,"days after evening-retro end=",after_retro_930)
    print("PHASE_CLASSIFICATION_INDEPENDENT_OF_S_L_SPLIT")
    print("H_LINEAR_IS_E2_PLUS_NOT_STRICT_E3")
    print("NO_ABSOLUTE_JUPITER_LODGE_PREDICTION")

if __name__ == "__main__":
    main()
