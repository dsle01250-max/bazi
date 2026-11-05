#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推34：九执历429/169竞争读法的可证伪整数测试（不冒充历日/天象E3）。"""
from fractions import Fraction

DEN = 703
PHASES = {"A_169":169, "B_429":429, "C_598":598}

def leap(m, phase=132):
    return (7 * m + phase) // 228

def avama(n, initial):
    return divmod(11 * n + initial, DEN)

def mid_moon_remainder_arc(initial):
    """推中月章小余寄存器单独转换成度分；不含中日/日序。"""
    z = initial + initial // 25
    return divmod(z, 60)

def civil_days(n, initial):
    return n - avama(n, initial)[0]

def main():
    # 657→714：同名月序，57积年；朔虚126是否同寄存器须另校原典。
    m = 57 * 12
    intercalations = leap(m)
    n = 30 * (m + intercalations)
    assert (m, intercalations, n) == (684, 21, 21150)
    expected = {"A_169":(331,126), "B_429":(331,386), "C_598":(331,555)}
    assert {k:avama(n,c) for k,c in PHASES.items()} == expected
    assert all(civil_days(n,c)==20819 for c in PHASES.values())
    # 双寄存器D与单初余A最终积日严格恒等
    for t in range(2*DEN):
        u=t+429
        l=429+avama(t,169)[0]
        assert u-l==civil_days(t,169)
    # 同一N下的商/余值：N=10排C；N=25才首次区别A与B。
    assert avama(10,169)==(0,279)
    assert avama(10,429)==(0,539)
    assert avama(10,598)==(1,5)
    assert avama(25,169)==(0,444)
    assert avama(25,429)==(1,1)
    assert avama(25,598)==(1,170)
    assert next(i for i in range(703) if avama(i,169)[0] != avama(i,429)[0]) == 25
    for a,b,num in ((169,429,260),(169,598,429),(429,598,169),(165,169,4)):
        assert sum(avama(t,a)[0]!=avama(t,b)[0] for t in range(DEN)) == num
    # 小余不单决定积日，还进入中月（整除25后加原数；60进为度）。
    assert mid_moon_remainder_arc(169)==(2,55)
    assert mid_moon_remainder_arc(429)==(7,26)
    assert mid_moon_remainder_arc(598)==(10,21)
    # 同一19年章中+132置闰初相等于Romaka普通月m+84再扣两个闰。
    for m in range(5*228):
        assert leap(m,132) == leap(m+84,0)-2
    # Romaka 505→657恰8章，置闰相位不产生132。
    assert (7*(8*228))%228 == 0
    assert Fraction(260,703)*24*60 == Fraction(374400,703)  # 仅模量日占比
    print("PASS 57y -> N=21150 -> (c169) q=331 r=126 ; c429 r386 ; c598 r555")
    print("PASS N10仅排除相加模型；N25始区别169/429；双寄存器D对积日等价A")
    print("PASS r→中月修正169=2°55', 429=7°26', 598=10°21'")
    print("PASS 中国+132闰相位恒等Romaka平移84普通月减2闰；不能由152年八章直接产生")
    print("HOLD 小余/朔虚分是否同一寄存器、原文429/169版式、独立天文朔日盲测")

if __name__=="__main__":
    main()
