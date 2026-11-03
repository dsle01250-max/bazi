#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理68：九执历每月朔虚330/703、657历首169与714记126的代数关系。
不调用现代真朔、不使用恒星岁差，严格检验来自文本的整数组合。
《畴人传》为清代二手记述；《新唐书》126为宋代史志。
算术匹配本身不能判定历史“断取近距”是否真实重置。
"""
from math import gcd

BASE=703
VOID_PER_MEAN_MONTH=330
DEFAULT_EPOCH_FRACTION=169
MONTHS=705

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def egress(month_count,initial=DEFAULT_EPOCH_FRACTION):
    n=30*month_count
    q,r=divmod(VOID_PER_MEAN_MONTH*month_count+initial,BASE)
    return {"months":month_count,"mean_lunar_days":n,
            "omitted_solar_days":q,"remainder":r,"elapsed_civil_days":n-q}

def main():
    assert 30*11==330
    assert 30-330/703 == 29+373/703
    assert gcd(VOID_PER_MEAN_MONTH,BASE)==1
    # 《开元占经》卷104：梵历一昼夜60刻，每刻60分；
    # 转换中国百刻时每刻36个梵历原分（同为3600分/昼夜）。
    assert 60*60==100*36==3600
    # Same chapter distinguishes India 360° and China 365¼ traditional
    # annual/astronomical degree convention; not a claim about precession.
    assert (365+1/4)-360==5.25

    assert ((57*12*7+132)//228)==21
    assert 57*12+21==705

    for m in (0,1,2,703,705):
        print("m",m,egress(m))
    assert egress(0)["remainder"]==169
    assert egress(2)=={"months":2,"mean_lunar_days":60,
                         "omitted_solar_days":1,"remainder":126,
                         "elapsed_civil_days":59}
    assert egress(705)=={"months":705,"mean_lunar_days":21150,
                           "omitted_solar_days":331,"remainder":126,
                           "elapsed_civil_days":20819}
    assert egress(703)["remainder"]==169
    assert egress(703)["elapsed_civil_days"]==20760
    assert 20760 % 60 == 0
    assert 20760 % 7 == 5
    # Two different JULIAN calendar dates are a model-predicted recurring
    # mean-lunar phase and six-day-cycle state, NOT independent star observations.
    source=julian_jdn(657,5,18)
    target=julian_jdn(714,3,20)
    assert target-source==20760
    assert (source+49)%60==(target+49)%60==54  # 戊午
    assert (target-source)%7==5
    print("703-month exact-cycle PASS: same r and 戊午, weekday shift 5")

    # If the CHINESE '朔虚' is a complement at BOTH epochs rather than the
    # direct empty-day residue, the mapping 169 -> 126 does not hold.
    initial_raw_if_comp=BASE-169
    after_705_raw=egress(705,initial_raw_if_comp)["remainder"]
    after_705_comp=BASE-after_705_raw
    assert (after_705_raw,after_705_comp)==(491,212)
    # The rival register choice c=620 gives void=126 at 714 but has
    # a DIFFERENT initial 657 direct void; texts must settle the meaning.
    assert egress(705,620)["remainder"]==577
    assert BASE-egress(705,620)["remainder"]==126
    for c in (160,169,429,598,620):
        state=egress(705,c)
        print("c",c,"714 r",state["remainder"],
              "714 comp",BASE-state["remainder"],
              "D",state["elapsed_civil_days"])
    assert egress(705,160)["remainder"]==117
    # Note: witness reading '一百六十加' is unverified paleographically;
    # c=160 here is hypothetical ONLY, not an established variant.
    print("PASS E1 only: raw-residue chain is coherent, historic register undetermined.")

if __name__=="__main__":
    main()
