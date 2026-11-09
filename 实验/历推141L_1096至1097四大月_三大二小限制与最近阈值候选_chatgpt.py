#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""141L: 冻结H1太阳+月转，重建1096九月至1097二月的连续大月，以及两个合规单次朔日编辑。
研究用途：月大小三大二小约束及阈值邻近最小编辑，非历史历官真实优化器证明。
古参数与数学候选承 137-140L，太阳“进二位”原字/原刻仍未判。
史料：https://zh.wikisource.org/wiki/宋史/卷077 （朔进日、三大二小、月转表）
历史日期：https://ytliu0.github.io/ChineseCalendar/LiaoJinYuan_calendars_simp.html
本纪：https://zh.wikisource.org/wiki/宋史/卷018 1097正月丙戌朔
"""
from fractions import Fraction as Q
from datetime import date, timedelta

D, Y, LUN = 12030, 4393880, 355253
TURN = Q(3314820389, 10000)
SOLAR_L = Q(88) + Q(10958, D)
THRESH = Q(3*D, 4)
STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"

def ganzhi(n):
    n %= 60
    return STEMS[n%10] + BRANCHES[n%12]

def lunar_turn(day, r, day27_first=1116):
    # The ordinary rows 1,3,5,25,27 and the original special 7-day split.
    regular = {1:(0,1187,+1),3:(2276,945,+1),5:(3986,560,+1),
               25:(3644,-846,-1),27:(day27_first,-1116,-1)}
    if day == 7:
        # 原文七日：初數10690、末數1340；初益99、末損9；朒積4869。
        if r <= 10690:
            return Q(4869) + Q(99)*r/10690
        return Q(4869+99) - Q(9)*(r-10690)/1340
    base, rate, polarity = regular[day]
    return polarity*(Q(base) + Q(rate)*r/D)

def moon_sun_for_k(k, day27_first=1116):
    age = 5944808 + (1096-1092) + 1  # same conditional annual ordinal as 137L
    T = age*Y
    M = T-T%LUN + k*LUN
    turn = Q(M)%TURN
    td = int(turn//D) + 1
    moon = lunar_turn(td, turn%D, day27_first)
    x = abs(Q(T-M, D))
    assert x <= SOLAR_L, "not an all-season model"
    direction = +1 if M>=T else -1
    f = lambda v: direction*Q(100,366)*v*(2*SOLAR_L-v)
    n = int(x)
    u = x-n
    solar = (1-u)*f(n)+u*f(n+1)
    full = Q(M%D)+moon+solar
    carried = full//D
    remainder = full%D
    forward = (remainder >= THRESH)
    serial = M//D + carried + int(forward)
    return {"k":k,"turn_day":td,"mean":ganzhi(M//D), "date_gz":ganzhi(serial),
            "serial":serial,"solar":solar,"moon":moon,"small":remainder,
            "margin":remainder-THRESH, "forward":forward}

def lengths(dates):
    return [(dates[i+1]-dates[i]).days for i in range(len(dates)-1)]

def longest(seq, target):
    longest_run = cur = 0
    for v in seq:
        cur = cur+1 if v==target else 0
        longest_run = max(cur,longest_run)
    return longest_run

entries = {k:moon_sun_for_k(k) for k in (-2,-1,0,1,2,3)}
# Use just one historical absolute-day anchor (1096-11-18); all modeled month
# offsets emerge from the ancient integer serials and are checked afterwards.
anchor = date(1096,11,18)
anchor_serial = entries[0]["serial"]
modeled = {k:anchor+timedelta(days=int(v["serial"]-anchor_serial))
           for k,v in entries.items()}
expected = {-2:date(1096,9,19),-1:date(1096,10,19),
            0:date(1096,11,18),1:date(1096,12,18),
            2:date(1097,1,17),3:date(1097,2,15)}
assert modeled == expected
assert entries[2]["date_gz"] == "丁亥"
assert abs(float(entries[2]["margin"])-14.592583907659275)<1e-9
assert abs(float(entries[-2]["margin"])+614.3162974260821)<1e-9

# 27日朏積 is a documented old-text anomaly: current table has 1116,
# but adjacent running sums 2798-1008=1790 and 1790-1116=674 imply 1790.
# Avoid silently substituting the conjectural value.
assert 2798-1008 == 1790 and 1790-1116 == 674
alt = moon_sun_for_k(-1,day27_first=1790)
assert alt["serial"] == entries[-1]["serial"]  # Oct 19 robust both ways.

# Include one historical preceding anchor for the 29-day August month.
starts = [date(1096,8,21)] + [modeled[k] for k in (-2,-1,0,1,2,3)]
baseline = lengths(starts)
assert baseline == [29,30,30,30,30,29]
assert longest(baseline,30) == 4

# The two single-boundary edits preserving 29/30 months & 3-big/2-small cap.
candidates=[]
for i in range(1,len(starts)-1):
    for step in (-1,+1):
        v=starts.copy()
        v[i]+=timedelta(days=step)
        ls=lengths(v)
        if all(n in (29,30) for n in ls) and longest(ls,30)<=3 and longest(ls,29)<=2:
            # Only compare old-rule threshold distance for H1 candidate moon-start.
            source_k = (-2,-1,0,1,2,3)[i-1]
            cost=abs(entries[source_k]["margin"])
            candidates.append({"i":i,"step":step,"k":source_k,
                               "changed_to":v[i], "lengths":ls,"cost":cost})
assert {(c["i"],c["step"]) for c in candidates} == {(1,1),(5,-1)}
best=min(candidates,key=lambda v:v["cost"])
assert (best["i"],best["step"]) == (5,-1)
assert best["changed_to"] == date(1097,1,16)
assert best["lengths"] == [29,30,30,30,29,30]
assert float(entries[-2]["margin"]*-1/entries[2]["margin"])>42

# The historical month-start labels give the same corrected lengths.
published = [date(1096,8,21),date(1096,9,19),date(1096,10,19),
             date(1096,11,18),date(1096,12,18),
             date(1097,1,16),date(1097,2,15)]
assert lengths(published)==best["lengths"]

if __name__ == "__main__":
    for k,e in entries.items():
        print("k",k,"turn",e["turn_day"],"modeled",modeled[k],
              e["date_gz"],"margin古分",float(e["margin"]),
              "forward",e["forward"])
    print("H1 unsmoothed lengths:",baseline,"four consecutive big months")
    for c in candidates:
        print("admissible single-boundary edit:",c["changed_to"],
              "delta day",c["step"],"threshold distance 古分",float(c["cost"]),
              "minutes",float(c["cost"])*1440/D)
    print("WINNER among THESE two hypotheses:",best["changed_to"],
          "matches independent Songshi annal 丙戌朔.")
    print("PASS: conditional E1 structure and local minimax edit.")
    print("HISTORICAL EXECUTION STILL UNPROVEN; 27-day row has unresolved source-text anomaly.")
