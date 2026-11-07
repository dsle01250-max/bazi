#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推85L: 宋金元月转“四七日”初末数生成和有符号朓朒分段闭合。
作者：ChatGPT-Web，2026-11-08。标准库 Fraction；不依赖网络。
史料：宋史79、金史22、元史56的电子校本文字，并非古版原叶实字认证。
本脚本的连续分段插值是满足古文「初率/末率」与表内整数端点的
E1一致性重建，未模拟历书整数分秒进退、完整朔弦望及真实日食。
"""
from fractions import Fraction as F
from dataclasses import dataclass

@dataclass(frozen=True)
class Cycle:
    name: str
    day_method: int
    turn: F
    initials: tuple
    rounding: str

SONG = Cycle("宋纪元", 7290, F(200873) + F(990,10000),
             (6478,5666,4854,4043),"floor")
JIN  = Cycle("金大明", 5230, F(144110) + F(6066,10000),
             (4648,4065,3483,2901),"nearest")
YUAN = Cycle("元庚午", 5230, F(144110) + F(6020,10000) + F(60,1000000),
             (4648,4065,3483,2901),"nearest")

def floor(x): return x.numerator // x.denominator
def nearest(x): return floor(x+F(1,2))

def boundaries(c):
    # Original "四七日" is 7,14,21,28, not the 4th and 7th days.
    phases=tuple((c.turn*k/4)%c.day_method for k in range(1,5))
    ints=tuple((floor if c.rounding=="floor" else nearest)(x) for x in phases)
    assert ints==c.initials, (c.name,phases,ints,c.initials)
    return phases

S_SIGNED = (0,513,982,1393,1725,1968,2109,2148,2085,1921,1663,
            1311,884,403,-117,-622,-1084,-1479,-1788,-2007,-2124,
            -2140,-2054,-1870,-1592,-1224,-786,-293)
# All normal-day changes in signed correction C (朓 positive, 朒 negative).
N_DELTA = (513,469,411,332,243,141,None,-63,-164,-258,
           -352,-427,-481,None,-505,-462,-395,-309,-219,-117,
           None,86,184,278,368,438,493,None)

# Special 7, 14, 21, 28: (initial, tail, signed initial rate, signed tail rate).
# For day28 there is no physical tail after initial=2901 because the cycle ends
# at x≈2900.6. The gold textual "末数2329" is the formal 5230−2901 complement.
LIMITS={
    7: (4648,582,+43,-4),
    14:(4065,1165,-403,-117),
    21:(3483,1747,-27,+11),
    28:(2901,2329,+293,None),
}

def special(day,x):
    a,b,p,q=LIMITS[day]
    x=F(x)
    assert 0<=x<=5230
    if x<=a: return F(S_SIGNED[day-1])+F(p)*x/a
    if day==28:
        raise ValueError("day28 tail outside actual anomalistic turn")
    return F(S_SIGNED[day-1]+p)+F(q)*(x-a)/b

def normal(day,x):
    assert day in range(1,29) and day not in LIMITS
    x=F(x)
    assert 0<=x<=5230
    return F(S_SIGNED[day-1])+F(N_DELTA[day-1])*x/5230

def verify_full_table():
    assert len(S_SIGNED)==len(N_DELTA)==28
    for day in range(1,28):
        last=special(day,5230) if day in LIMITS else normal(day,5230)
        assert last==S_SIGNED[day],("inconsistent cumulative next day",day,last)
    assert S_SIGNED[1]==513 and S_SIGNED[2]==982
    assert S_SIGNED[15]==-622 and S_SIGNED[18]==-1788
    assert S_SIGNED[21]==-2140 and S_SIGNED[22]==-2054
    # Witness variants 512 and 2139 fail the canonically tabulated next-day state.
    assert 512+469 != 982 and 2139-86 != 2054
    assert 513+469 == 982 and 2140-86 == 2054

def verify_special():
    for k,(a,b,p,q) in LIMITS.items():
        assert a+b==5230
        assert special(k,0)==S_SIGNED[k-1]
        assert special(k,a)==S_SIGNED[k-1]+p
        if k!=28:
            assert special(k,5230)==S_SIGNED[k]
            # Two halves separately linearly interpolate into adjacent endpoint.
            assert special(k,F(a,2)) == S_SIGNED[k-1] + F(p,2)
            assert special(k,a+F(b,2)) == S_SIGNED[k-1]+p+F(q,2)
    assert special(7,4648)==2152 and special(7,5230)==2148
    assert special(14,4065)==0 and special(14,5230)==-117
    assert special(21,3483)==-2151 and special(21,5230)==-2140

def verify_period_end():
    # Fractional end occurs before rounded day-28 initial; no four-fifths day28.
    for c in (JIN,YUAN):
        day28_x=c.turn-27*c.day_method
        assert F(2900)<day28_x<F(2901)
        assert day28_x<c.initials[3]
        edge=special(28,day28_x)
        assert F(-1,10)<edge<F(0)
        print(c.name,"turn end day28 x",float(day28_x),
              "signed correction at end",float(edge))
    assert JIN.turn-YUAN.turn==F(227,50000)

def main():
    for c in (SONG,JIN,YUAN):
        p=boundaries(c)
        print(c.name,"quarter fractions:",[str(v) for v in p],
              "rounded/truncated:",c.initials)
    assert tuple(SONG.day_method-x for x in SONG.initials[:3])==(812,1624,2436)
    assert tuple(JIN.day_method-x for x in JIN.initials)==(582,1165,1747,2329)
    assert tuple(YUAN.day_method-x for x in YUAN.initials[:3])==(582,1165,1747)
    verify_full_table()
    verify_special()
    verify_period_end()
    print("PASS: four quarter-turn fractions reconstruct Song initial via FLOOR and Jin/Yuan via NEAREST.")
    print("PASS: all 27 signed daily transitions including day7,14,21 custom branches.")
    print("PASS: day22 -2140 and day2 +513 required by internal cumulative series.")
    print("PASS: day16/19 negative 朒 direction required by signed series.")
    print("CAUTION: Source '四七日' means days 7,14,21,28; ancient rounding implementation unconfirmed.")
    print("CAUTION: Diagram E1 interpolates fractions; not original historical subfraction rounding.")
    print("OPEN: original printed leaves of variant characters; 1297 phase input & local time state.")

if __name__=="__main__":
    main()
