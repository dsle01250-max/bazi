#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推96L：更筹刻K与时钟起点O结构不可辨识，精确Fraction反证。
金21 WYG电子：内加昏明分；元56 WYG原叶：内加更筹刻。
本程序不是古元历完整算法，只审查一个六倍寄存器候选抽象。
作者 ChatGPT-Web 2026-11-08；不依赖外部库。
"""
from fractions import Fraction as F

D = F(5230)
B = F(523, 4)  # 130.75古分=36现代分钟；金史昏明分
R_SAMPLES = {"summer_table_conditional": F(104707, 100),
             "equinox_symmetric": D/4,
             "synthetic_short_day": F(1600)}

def regs(r):
    s = D-r
    c = r-B
    e = s+B
    g = 2*c/5
    return s,c,e,g

def hypothetical_clock(k,g,o,K):
    """An abstraction only: time = origin O + (6*k*G + addend K)/6."""
    return o+(6*F(k)*g+K)/6

def minutes(x):
    return x*1440/D

def test():
    for name, r in R_SAMPLES.items():
        s,c,e,g = regs(r)
        assert e+5*g == D+c  # first watch through fifth reaches next-day dawn
        for k in (0,1,5):
            target=e+k*g       # Song/Yuan55 explicit dusk-anchored REFERENCE
            # Three *mutually different*, completely equivalent constructions:
            candidates={
                "sunset_origin_add_6B": (s,6*B),
                "midnight_origin_add_6E": (F(0),6*e),
                "literal_B_shifted_origin": (s+5*B/6,B)
            }
            for origin,addend in candidates.values():
                assert hypothetical_clock(k,g,origin,addend) == target
            # 95L 30m failure only if both O=S and K=B have been assumed:
            conditional_95 = hypothetical_clock(k,g,s,B)
            assert minutes(target-conditional_95) == 30
            # Unknown origin and addend form a non-identifiable affine family.
            delta=F(777,10)
            assert hypothetical_clock(k,g,s,6*B) == \
                   hypothetical_clock(k,g,s+delta,6*B-6*delta)
        print(name, "R",r, "PASS: 3 candidate origins match k=0,1,5;",
              "O=S,K=B residual 30min")
    # Earliest Tang reference describes computing an eclipse's night-watch
    # label, not a proven numeric initializer for Yuan56's addend K.
    print("RESULT: one observed absolute watch time gives O+K/6,")
    print("not separately the historical register origin and 更籌刻.")
    print("REJECT: infer K=6E / 6B / B from numeric fit alone.")
    print("OPEN: Jin21 early printed wording; Yuan56 更籌刻 independent definition;")
    print("      1220 locally observed solstitial water-clock input / eclipse t.")
    print("PASS: algebraic identifiability and 95L conditional 30-minute regression.")

if __name__ == "__main__":
    test()
