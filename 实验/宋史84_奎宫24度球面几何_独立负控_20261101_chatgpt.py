#!/usr/bin/env python3
# coding: utf-8
"""历法推理41：独立于宋79 C(d)=d(101-d)/1000 的24度黄赤几何界限。
注意这是现代条件几何负控，不是已知绍熙1194本年黄赤全宽，也非古代算法。
"""
from fractions import Fraction as F
from math import acos, cos, degrees, radians

X_RED=F("2.1498")      # 宋84赤奎宫内
Y_YELLOW=F("1.3725")   # 宋84黄奎宫内
REFERENCE_R=F("16.5")  # 宋79赤奎宽；仅尺度敏感性，非绍熙实值
ROUNDING_HALF_QUARTER=F("0.125")

def main():
    rho=Y_YELLOW/X_RED
    assert rho==F(4575,7166)
    h_implied=rho*REFERENCE_R
    for eps in [23,24,25]:
        lower=cos(radians(eps))
        upper=1/lower
        hmin=REFERENCE_R*lower-ROUNDING_HALF_QUARTER
        gap=float(hmin-h_implied)
        assert float(rho)<lower<upper
        assert gap>4
        print(f"obliquity={eps} lower={lower:.10f} upper={upper:.10f} "
              f"min_H_with_rounding={float(hmin):.8f} gap={gap:.8f}")
    necessary_eps=degrees(acos(float((h_implied+ROUNDING_HALF_QUARTER)/REFERENCE_R)))
    assert 49.5<necessary_eps<50
    print(f"source_ratio={float(rho):.12f} required_H_for_reference_R={float(h_implied):.8f}")
    print(f"necessary_obliquity_if_same_boundary_and_rounding={necessary_eps:.8f} degrees")
    print("PASS: standard 23-25 degree projection cannot explain Song84 Kui ratio on stated assumptions.")

if __name__=="__main__":
    main()
