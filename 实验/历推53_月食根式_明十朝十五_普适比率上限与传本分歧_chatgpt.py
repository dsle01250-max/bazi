#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推53：古月食全食半历时“十/十五”异文的严格可复算反证。

Reference texts:
  明史卷36: https://zh.wikisource.org/zh/明史/卷36 (余与十分)
  世宗实录七政算内篇: https://zh.wikisource.org/zh/朝鮮王朝實錄/世宗實錄/七政算內外篇 (余与十五分)
  1458交食推步法假令下: https://zh.wikisource.org/wiki/交食推步法/假令下 (余与一十五分)
  金史卷22 & 四库本 & 元史卷57 have 30/35 and no explicit square root.
  NASA LEcat5 1447-09-24 T event: umbral duration 211.3min,
  totality 80.5min.

No claim that Ming or Jin actually forecast the 1447 event using these values.
M=11.0110/v=1.046791 are only from 1458 example, used as fixed-parameter
counterfactual on two DIFFERENT literal formulas.
"""
from decimal import Decimal as D, getcontext
getcontext().prec=50

M=D("11.0110")
V=D("1.046791")
K=D("49.1992")
SCALE=D("0.288")*K/V
NASA_U=D("211.3")
NASA_T=D("80.5")

def ancient_durations(m, variant=15, v=V, k=K):
    assert variant in (10,15)
    assert D("10")<=m<=D("15") and v>0 and k>0
    prefactor=D("0.288")*k/v
    outer=(m*(D(30)-m)).sqrt()*prefactor
    inner=((m-D(10))*(D(10+variant)-m)).sqrt()*prefactor
    return outer,inner

def main():
    umbral,inner15=ancient_durations(M,15)
    _,inner10=ancient_durations(M,10)
    assert abs(umbral-D("195.7289098797484"))<D("0.0000001")
    assert abs(inner15-D("50.9048851105179"))<D("0.0000001")
    assert abs(inner10-D("40.8057924915915"))<D("0.0000001")
    assert abs(inner15-inner10-D("10.0990926189264"))<D("0.0000001")
    ratio=NASA_T/NASA_U
    assert ratio>D(1)/D(3)
    # 10-form invariant: (M-10)(20-M) = M(30-M)-200
    for m in (D("10"),D("11.011"),D("12.55416"),D("15")):
        o,t=ancient_durations(m,10)
        expected_squared=D(1)-D(200)/(m*(D(30)-m))
        assert abs((t/o)**2-expected_squared)<D("0.00000000001")
        assert t/o<=D(1)/D(3)
    # No real M can solve NASA ratio: required m(30-m) exceeds its max 225.
    product_required=D(200)/(D(1)-ratio*ratio)
    assert product_required>D(225)
    assert abs(product_required-D("233.9569538853012"))<D(".0000001")
    max_total_if_umbra_fixed=NASA_U/D(3)
    assert max_total_if_umbra_fixed==D("70.433333333333333333333333333333333333333333333333")
    assert max_total_if_umbra_fixed<NASA_T

    # The tiny 4920 vs 4919.92 source-constant difference cannot drive
    # 10.099-minute inner duration difference.
    k_change=D("49.2")/K-D(1)
    assert k_change<D("0.00002")
    # 朝鲜 variant M>=10 has some room to reach modern duration ratio.
    o15,t15=ancient_durations(D(15),15)
    assert t15/o15>ratio

    print("PASS 1458 15-variant: umbral",umbral,"totality",inner15)
    print("PASS Ming 10-variant counterfactual totality",inner10)
    print("PASS 10 vs15 full-totality difference minutes",inner15-inner10)
    print("PASS literal Ming model has universal ratio bound <=1/3")
    print("NASA ratio",ratio,"impossible required product",product_required,
          "> 225 max, NASA totality even if umbral fit >",
          max_total_if_umbra_fixed)
    print("HOLD original editions for 10/15 and Jin/Yuan 30/35")
    print("HOLD no independent second ancient eclipse example yet")

if __name__=="__main__":
    main()
