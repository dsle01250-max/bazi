#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推151L｜春后进日全区间负控、相减符号反事实、刻法三重闭合。
数学计算可复现；不把通行电子转录升级为元明古刻实字。
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext

D=F(12030)
Q=F(9131,100)
HALF=F(601,1)+F(1,2)
TWILIGHT=F(300)+F(3,4)
H1116=F("9720.025020")
H1790=H1116-F(674)
T0=F(3,4)*D

def m(x):
    x=F(x)
    assert F(0)<=x<=Q
    a=F(700)*x*x/9703
    return a+a*(HALF-a)/2670

def sunrise_summer(x):
    return F(2401)+m(x)

def noon_from_original_day(day_from_solstice,solstice_fraction):
    """仅执行古文'减二至约分，乃加半日之分五十'的昼中桥接，
    输入都须以同一历元与日法正规化，尚未替代原朔/气大余。
    """
    return F(day_from_solstice)-F(solstice_fraction)+F(1,2)

def full_day_k(total_day_units,engraving_k):
    return F(10)*total_day_units/engraving_k

def twilight_quotient(k):
    return F(10)*TWILIGHT/k

def twilight_encoded(k):
    # 昏明刻二，余六百一半 (601.5)
    return F(2)+HALF/k

def verify():
    # 百刻与十二时辰独立缩放
    assert D==F(12030)
    K=F(1203)
    assert full_day_k(D,K)==100
    assert F(8)+F(401,K)==F(100,12)
    assert twilight_quotient(K)==F(5,2)
    assert twilight_encoded(K)==F(5,2)
    assert F(10)*TWILIGHT==2*K+HALF
    # 三条逆推出的K完全一致
    assert F(10)*D/F(100)==F(401)*3==(F(10)*TWILIGHT-HALF)/2==K
    K2=F(1202)
    assert full_day_k(D,K2)!=100
    assert F(8)+F(401,K2)!=F(100,12)
    assert twilight_quotient(K2)!=twilight_encoded(K2)
    assert F(10)*TWILIGHT-(2*K2+HALF)==F(2)
    # m(x)显式范围，导数dm/da = 1+(601.5-2a)/2670>0
    mq=m(Q)
    assert F(601)<mq<HALF
    assert 1-HALF/F(2670)>0
    for x in (0,F(1,100),1,20,50,80,Q):
        delta=mq-m(x)
        assert F(0)<=delta<=mq
        good=T0-delta/3
        assert H1790>T0>=good
        assert H1116>good
    assert (T0-mq/3)>F(8822)
    assert H1790>T0
    # 负号反事实: old on, repaired off iff 70.57506 < delta <=2092.57506.
    lower=F(3)*(H1790-T0)
    upper=F(3)*(H1116-T0)
    assert lower==F("70.575060")
    assert upper==F("2092.575060")
    assert mq<upper
    # 保留文本符号门禁，找出若反号情况下的月份界限
    with localcontext() as ctx:
        ctx.prec=35
        q=Decimal(Q.numerator)/Decimal(Q.denominator)
        crit=Decimal(lower.numerator)/Decimal(lower.denominator)
        def md(x):
            a=Decimal(700)*x*x/Decimal(9703)
            return a+a*(Decimal("601.5")-a)/Decimal(2670)
        mq_dec=md(q)
        l=Decimal(0);r=q
        for _ in range(120):
            mid=(l+r)/2
            if mq_dec-md(mid)>crit:l=mid
            else:r=mid
        cut=(l+r)/2
        assert Decimal(84)<cut<Decimal(85)
        assert Decimal(6)<q-cut<Decimal(7)
        assert mq_dec-md(Decimal("1.1862020538515865"))>crit
        print("CUTOVER negative-sign x =",str(cut))
        print("BEFORE equinox folded days =",str(q-cut))
    print("K=1203 3-way PASS; K=1202 fails 3 independent module identities")
    print("K=1202 full day刻 =",float(full_day_k(D,K2)))
    print("max positive spring delta =",float(mq),"good gate range =",float(T0-mq/3),float(T0))
    print("negative sign flips for x<cut (excluding the no-flip boundary)")
    print("MIDDAY original +50/100 bridge stands as textual operation; epoch/舍位未证")
    print("NO historical 1116/1790 resolution; no second early-print cell read")

if __name__=="__main__":
    verify()
