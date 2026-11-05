#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推27：日《算曜直章》与《九执历》近距换元双相位与月内99/390反证。
这是受控整数比较，不是历史具名日期验证；见同名备忘证据级说明。
"""
from collections import Counter

def state(years, c, k=0, t=0, add132=True):
    m=12*years+k
    leap=(7*m+(132 if add132 else 0))//228
    N=30*(m+leap)+t
    q,r=divmod(11*N+c,703)
    return dict(N=N, leap=leap, q=q, r=r, D=N-q)

def run():
    jap0=state(1444,500)
    jap714=state(1501,500)
    chin714=state(57,169)
    assert (jap0["N"],jap0["D"],jap0["D"]%60,jap0["D"]%7)==(535800,527416,16,1)
    assert jap714["D"]==548235 and chin714["D"]==20819
    assert jap714["D"]-chin714["D"]==jap0["D"]
    assert (40+jap0["D"])%60==56   # 甲辰→庚申；从1还是0起数要按原文另核
    assert jap0["D"]%7==1            # 月曜→火曜
    assert jap0["D"]%420==316        # 两钟的组合相位（中国历法定义非现实星期E3）
    dist=Counter()
    first=[]
    for k in range(13):
        for t in range(30):
            J=state(1501,500,k,t)
            C=state(57,169,k,t)
            assert J["N"]-C["N"]==535800
            r=C["r"]
            delta=1 if r>=524 else 0
            diff=(J["D"]-jap0["D"])-C["D"]
            assert diff==-delta
            dist[diff]+=1
            if diff and len(first)<4:
                first.append((k,t,r,J["r"],J["D"]-jap0["D"],C["D"]))
            # In this 19yr-aligned test window, +132 in leap numerator has no effect.
            assert state(1501,500,k,t,False)["N"]==J["N"]
            assert state(57,169,k,t,False)["N"]==C["N"]
    assert dist==Counter({0:291,-1:99}),dist
    assert first[0]==(1,7,533,9,20855,20856),first
    for cj,expect in [(321,0),(500,99),(501,100)]:
        base=state(1444,cj)["D"]
        disagreements=sum(
            state(1501,cj,k,t)["D"]-base != state(57,169,k,t)["D"]
            for k in range(13) for t in range(30)
        )
        assert disagreements==expect,(cj,disagreements)
    print("PASS: 527416 mod60=16 mod7=1，甲辰/庚申和月/火相位闭合")
    print("PASS: 13个月×30平tithi，日本500相对中国169发生99次-1日")
    print("PASS: 远期c321零分歧；误读c501为100次分歧")
    print("HOLD: 干支/星期余0/1起法与真实民历日、原版影印未核，不作E3结论")

if __name__=="__main__":
    run()
