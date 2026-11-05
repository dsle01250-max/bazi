#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《算曜直章》远期上元703余数条件反证：只测同寄存器模型，绝非历史定本。"""
from dataclasses import dataclass

@dataclass(frozen=True)
class State:
    ordinary: int
    leap: int
    tithi: int
    omitted: int
    residue: int
    days: int
    weekday: int

def state(years: int, c: int, month_offset: int=0, tithi_offset: int=0) -> State:
    ordinary=12*years+month_offset
    leap=(7*ordinary+132)//228
    tithi=30*(ordinary+leap)+tithi_offset
    q,r=divmod(11*tithi+c,703)
    D=tithi-q
    return State(ordinary,leap,tithi,q,r,D,D%7)

def run():
    assert (1444,1501,57)==(76*19,79*19,3*19)
    assert state(1444,0).tithi==535800
    assert state(1501,0).tithi==556950
    assert (11*535800)%703==551
    assert (11*556950)%703==508
    c=(169-551)%703
    assert c==321
    assert state(1444,c).residue==169
    assert state(1501,c).residue==126
    assert state(1501,c).days-state(1444,c).days==20819
    differences=[]
    for m in range(13):
        a,b=state(1501,321,m),state(1501,501,m)
        if b.days != a.days: differences.append(m)
        assert b.days-a.days==(-1 if a.residue>=523 else 0)
    assert differences==[6,8,10,12],differences
    q500,q501=state(1501,500,3,10),state(1501,501,3,10)
    assert (q500.tithi,q500.residue,q500.days,q500.weekday)==(557050,702,548334,3)
    assert (q501.tithi,q501.residue,q501.days,q501.weekday)==(557050,0,548333,2)
    print("E1 PASS: 远期c321 ⇔ 657 r169 → 714 r126 （共同寄存器假设）")
    print("E1 PASS: c321 vs c501 分离的理论月序偏移:",differences)
    print("E1 PASS: 预先冻结k=3 tithi+10可在理论上区别c500和c501")
    print("HOLD: 500/501的原文字形、r与朔虚同义、起月日界均未证")
if __name__=="__main__":
    run()
