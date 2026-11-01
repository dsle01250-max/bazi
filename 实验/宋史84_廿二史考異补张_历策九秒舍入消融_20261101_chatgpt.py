#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理43：缺张传统补算与历策全周9秒舍入消融，标准库Fraction。
文献（数字化转录，非此轮影印目验）：
  《宋史》卷84 P=4383090/12000, 历策=15.2191，红宫11条（缺巳宫张）。
  《廿二史攷異》卷68引李銳补张15.0908。
控制：同28宿、同虚宿9.2575条件宽、同赤道起点，仅替换
A 发布四位历策 L=15.2191；B 精确平均半宫 P/24；C 整宫 P/12。
绝不可把本条件复算视作已拿到绍熙本年赤道28宿独立全宽。
"""
from fractions import Fraction as F
from math import floor

NAMES=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED=list(map(F,
    "25 7.25 11.25 9.2575 15.5 17 8.75 16.5 12 15 11.25 "
    "17.25 .5 10.5 33.25 2.5 13.75 6.75 17.25 18.75 17 12 "
    "9.25 16 5.75 6.25 19.25 10.5".split()))
P=F(4383090,12000)
L=F("15.2191")
L_EXACT=P/24
START=sum(RED[:3])+F(7)
RED_PRINT={
    0:("危",F("12.9616")),
    1:("奎",F("2.1498")),
    2:("胃",F("4.0880")),
    3:("毕",F("8.2762")),
    4:("井",F("10.4644")),
    5:("柳",F("5.1526")),
    7:("轸",F("9.5290")),
    8:("氐",F("1.7172")),
    9:("尾",F("4.1554")),
   10:("斗",F("4.8436")),
   11:("女",F("3.0318")),
}

def nearest_second(value):
    return F(floor(value*10000+F(1,2)),10000)

def locate(value):
    remain=value % sum(RED)
    for name,width in zip(NAMES,RED):
        if remain<width:
            return name,remain
        remain-=width
    raise AssertionError("outside")

def red_at(j,step):
    return locate(START+(2*j+1)*step)

def main():
    assert sum(RED)==P==F("365.2575")
    assert L_EXACT==F(48701,3200)==F("15.2190625")
    assert L-L_EXACT==F("0.0000375")
    assert 24*L-P==F("0.0009")
    assert 2*L-P/12==F("0.000075")
    assert len(RED_PRINT)==11

    matched_rounded=0
    matched_exact=0
    for j,(nm,v) in RED_PRINT.items():
        r=red_at(j,L)
        q=red_at(j,L_EXACT)
        assert r==(nm,v),(j,r,nm,v)
        matched_rounded+=1
        if (q[0],nearest_second(q[1]))==(nm,v):
            matched_exact+=1
        print(f"j={j:02d} red_rounded={nm}{float(v):.4f} "
              f"red_exact_P24={q[0]}{float(q[1]):.7f} "
              f"rounded_exact={float(nearest_second(q[1])):.4f}")
    assert matched_rounded==11
    assert matched_exact==1
    predicted=red_at(6,L)
    assert predicted==("张",F("15.0908"))
    assert F("5.1526")+2*L-F("13.75")-F("6.75")==F("15.0908")
    assert nearest_second(red_at(6,L_EXACT)[1])==F("15.0903")
    print("Li Rui's quoted 补张15.0908 = modern rounded-L local reconstruction.")
    print("P/24 exact:",L_EXACT,"published L:",L,"per-step difference",
           L-L_EXACT,"24-step drift",24*L-P)
    print("published-step model 11/11 exact; P/24 model 1/11 match on printed 0.0001 precision")
    print("PASS; this is a conditional numerical decoding, not an independent Song-era measurement.")
if __name__=="__main__":
    main()
