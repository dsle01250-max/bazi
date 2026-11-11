#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J23 fixed P4071 930-10-03 房日兔 to Tangut 1171 (vs 1047),
Dunhuang P3403 986 and Yuan 1368. Python standard library only.
Retrospective checks: Tangut/Yuan dating partially involved lodge weekdays.
"""
from math import lcm

LODGES = tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
# (Julian month,day, sexagenary, lodge, is original legible).
MONTHS_1171=(
(7,5,"甲辰","毕",False),   # originally illegible; reconstructed in 2009
(8,4,"甲戌","参",True),
(9,2,"癸卯","井",True),
(10,1,"壬申","鬼",True),
(10,31,"壬寅","星",True),
(11,29,"辛未","张",True),
(12,29,"辛丑","轸",True),
)
MONTHS_1047=(
(6,26,"甲辰","毕",False),
(7,26,"甲戌","参",True),
(8,24,"癸卯","井",True),
(9,22,"壬申","鬼",True),
(10,22,"壬寅","星",True),
(11,20,"辛未","张",True),
(12,20,"辛丑","轸",True),
)

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy,mm=y+4800-a,m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

ANCHOR=julian_jdn(930,10,3)

def ganzhi(j):
    k=(j+49)%60
    return STEMS[k%10]+BRANCHES[k%12]

def day_lodge(j):
    return LODGES[(LODGES.index("房")+j-ANCHOR)%28]

def verify():
    assert ANCHOR==2061016 and ganzhi(ANCHOR)=="己巳" and ANCHOR%7==6
    assert day_lodge(ANCHOR)=="房" and lcm(28,60)==420
    original_good=original_wrong=0
    for a,b in zip(MONTHS_1171,MONTHS_1047):
        m,d,g,s,original=a
        m2,d2,g2,s2,original2=b
        assert (g,s,original)==(g2,s2,original2)
        j1,j0=julian_jdn(1171,m,d),julian_jdn(1047,m2,d2)
        assert j1-j0==45300 and (j1-j0)%60==0 and (j1-j0)%28==24
        assert ganzhi(j1)==ganzhi(j0)==g
        assert day_lodge(j1)==s and day_lodge(j0)!=s
        if original:
            original_good+=1
            original_wrong+=int(day_lodge(j0)==s)
        print(f"Month {g}: 1171 {s}={day_lodge(j1)} | "
              f"1047 predicted {day_lodge(j0)} | "
              f"{'ORIGINAL' if original else 'RECONSTRUCTED'}")
    assert (original_good,original_wrong)==(6,0)
    # 986 P3403 New Year's Day; no source month-first day lodge reported.
    j=julian_jdn(986,2,12)
    assert j==2081237 and ganzhi(j)=="庚午" and j%7==4
    assert day_lodge(j)=="牛"  # unobserved, prediction only
    # 1368 month 11, first day Julian Dec 11, cyclic calendar.
    first=julian_jdn(1368,12,11)
    assert ganzhi(first)=="戊戌"
    attested={21:("戊午","星"),22:("己未","张"),
              23:("庚申","翼"),24:("辛酉","轸"),
              25:("壬戌","角"),26:("癸亥","亢"),
              28:("乙丑","房"),29:("丙寅","心")}
    for day,(g,s) in attested.items():
        j=first+day-1
        assert ganzhi(j)==g and day_lodge(j)==s
    day27=first+26
    assert ganzhi(day27)=="甲子" and day_lodge(day27)=="氐"
    assert (first+27)%7==6  # 28th day: Sunday 房
    # A naive 27-day *continuous* counter, NOT lunar-month-reset 27宿.
    no_niu=tuple(s for s in LODGES if s!="牛")
    assert all(no_niu[(no_niu.index("房")+julian_jdn(1171,m,d)-ANCHOR)%27]!=s
               for m,d,g,s,original in MONTHS_1171 if original)
    print("PASS J23: 1171 6/6 original, 1047 0/6, 986 庚午 Friday")
    print("PASS J23: 1368 8/8 source lodges; Jan6 1369 甲子 => 氐 (ILLEGIBLE)")
    print("CAUTION: 1171 and 1368 were partially dated by 28宿/week constraints.")
    print("CAUTION: 1368 甲子金/乙丑金 = NAYIN, NOT 金曜日.")
    print("UNRESOLVED: original 實仇15873/積日22073 generators; 877 line-level errors.")

if __name__=="__main__":
    verify()
