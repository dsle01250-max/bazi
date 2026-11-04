#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推74：卷104《推均分》第一法/又法的速度寄存器反证。

唐《开元占经》卷104《推月域》《推日域》《推节刻》《推均分》。
两项受控测试：
A 第一法 q=60E/r（日减暂按日域r解释），太阳校正q角分、
  月亮校正(E+q)角分，故同刻同黄经。
B 又法 solar=K*60*s/3600, lunar=K*60*r/3600（忠实读“日域”），
  未消余角 s*E/r；“月域”候选替代为m=r+s时该余角为0。
  B不是改定本，未取得异文就不可自动修正文献。
古法取整和“过去/未来”方向未实现，使用Fraction只验证代数及量纲。
此外 tithi 720角分相界与朔望整周事件不可混同；
不把 event root E/r 误当 bhujantara S/21600（太阳时间基准转换）。
"""
from fractions import Fraction

TICKS=60
PARTS_PER_TICK=60
PARTS_PER_DAY=TICKS*PARTS_PER_TICK

def run(E,s,r):
    E,s,r=map(Fraction,(E,s,r))
    assert r>0
    m=r+s
    dt=E/r                # fractional days; sign encodes past/future
    k=TICKS*dt            # 60 Indian ticks/day
    kparts=PARTS_PER_TICK*k
    # Original first variant, conditional on 以日减除之 naming same r.
    solar_first=k                    # equivalent solar speed 60 arcmin/day
    lunar_first=E+k                 # 以除得数加根法
    # Original second variant, literal 日域 as relative speed.
    solar_second=kparts*s/PARTS_PER_DAY
    lunar_second_literal=kparts*r/PARTS_PER_DAY
    # Explicit counterfactual 月域, NOT an attested variant.
    lunar_second_month=kparts*m/PARTS_PER_DAY

    # Initial Sun at 0', Moon at -E': positive time forward moves together.
    residual_first=solar_first-(-E+lunar_first)
    residual_second=solar_second-(-E+lunar_second_literal)
    residual_month=solar_second-(-E+lunar_second_month)
    # True solar position at same event time, to assess first's mean-day approx.
    first_common_abs_error=solar_first-s*dt
    return dt,k,residual_first,residual_second,residual_month,first_common_abs_error

def test():
    assert PARTS_PER_DAY==3600
    for s in (57,58,59,60,61):
        for E in (-700,-365,-100,0,100,365,700):
            t,k,res1,res2,resM,err=run(E,s,730)
            assert res1==0
            assert res2==Fraction(s*E,730) # analytic negative control
            assert resM==0
            assert err==Fraction((60-s)*E,730)
            assert k==60*t
    t,k,res1,res2,resM,err=run(365,60,730)
    assert t==Fraction(1,2) and k==30
    assert (res1,res2,resM,err)==(0,30,0,0)
    # Orthogonality of event phase root and Indian bhujantara time frame.
    solar_equation=Fraction(134)
    bh_dt=solar_equation/Fraction(21600)
    assert bh_dt*86400==536
    assert run(0,60,730)[0]==0 and bh_dt>0
    assert run(365,60,730)[0]>0 and Fraction(0,21600)==0
    print("at E=365', s=60'/day, m=790'/day, r=730'/day:")
    print("  t=0.5 civil day, K=30 Indian ticks")
    print("  first variant: Sun advances 30', Moon advances 395'; residual=0'")
    print("  second variant with printed 日域: Sun 30', Moon 365'; residual=30'")
    print("  counterfactual 月域: Sun 30', Moon 395'; residual=0'")
    print("solar rate variations: first common absolute position error at K=30:")
    for s in range(57,62):
        print(s, "=>",float(run(365,s,730)[5]),"arcminutes")
    print("bhujantara S=134' -> idealized time", float(bh_dt*86400),"seconds")
    print("PASS E1 conditional arithmetic, NOT a manuscript emendation or E3 ephemeris.")
if __name__=="__main__": test()
