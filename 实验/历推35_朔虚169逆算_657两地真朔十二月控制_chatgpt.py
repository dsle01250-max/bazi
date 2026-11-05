#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推35：703候选空日初余与657两地12真朔的日界反例/负对照。
史料：参见同名备忘；所有历日差为探索性，不宣称E3历史盲测。
注意：event中儒略历年月日只是名义标签；657/658都不是闰年，
仅做相邻日期差，不将此datetime转换为现代格里历或JD。
"""
from datetime import datetime, timedelta
from collections import Counter

# 657-03-20至658-03-09，Astrodienst/Swiss Ephemeris 2026-01-27, p11.
# Julian calendar date + published UT; historical Delta-T uncertainties remain.
NEW_MOONS = [
    (657,3,20,20,51,42),
    (657,4,19,12,42,31),
    (657,5,19,1,54,58),
    (657,6,17,12,42,31),
    (657,7,16,21,55,22),
    (657,8,15,6,32,40),
    (657,9,13,15,22,10),
    (657,10,13,0,54,8),
    (657,11,11,11,28,22),
    (657,12,10,23,25,4),
    (658,1,9,13,4,6),
    (658,2,8,4,26,58),
    (658,3,9,20,58,40),
]
LONGITUDES = {"Alexandria":29.9187, "Changan":108.958}

def leap(m):
    return (7*m + 132)//228

def civil_count(m, c):
    n=30*(m+leap(m))
    return n - (11*n + c)//703

def model_month_lengths(c, count=12):
    return [civil_count(i,c) - civil_count(i-1,c) for i in range(1,count+1)]

def local_calendar_lengths(lon_east_deg, boundary_hour=0):
    # Date strings are Julian dates, used consistently for date subtraction only.
    # Shift by longitude hours, then subtract boundary clock hours (not true sunrise).
    dt=[datetime(*d)+timedelta(seconds=lon_east_deg*240,hours=-boundary_hour)
        for d in NEW_MOONS]
    return [(b.date()-a.date()).days for a,b in zip(dt,dt[1:])]

def matches(pred, truth):
    return sum(x==y for x,y in zip(pred,truth))

def main():
    assert 703-373 == 330
    m=57*12
    I=leap(m)
    N=30*(m+I)
    assert (m,I,N)==(684,21,21150)
    assert (11*N)%703 == 660
    possible=[c for c in range(703) if (11*N+c)%703==126]
    assert possible==[169], possible
    assert [((11*(30*(12*y+leap(12*y)))+169)%703) for y in [0,19,38,57]]==[169,389,609,126]
    assert model_month_lengths(169)[0]==30
    assert model_month_lengths(429)[0]==29
    assert model_month_lengths(598)[0]==29

    alex=local_calendar_lengths(LONGITUDES["Alexandria"])
    chang=local_calendar_lengths(LONGITUDES["Changan"])
    assert alex==[30,30,29,29,30,29,30,29,30,29,30,29]
    assert chang==[29,30,29,30,29,29,30,29,30,29,30,30]
    scores={
        c:(matches(model_month_lengths(c),alex),
           matches(model_month_lengths(c),chang))
        for c in [165,169,429,598]
    }
    assert scores=={165:(5,3),169:(5,3),429:(10,10),598:(2,6)}
    baseline={
        name:Counter(matches(model_month_lengths(c),real) for c in range(703))
        for name,real in [("Alexandria",alex),("Changan",chang)]
    }
    assert sum(v for k,v in baseline["Alexandria"].items() if k>=10)==201
    assert sum(v for k,v in baseline["Changan"].items() if k>=10)==86
    a6=local_calendar_lengths(LONGITUDES["Alexandria"],6)
    c6=local_calendar_lengths(LONGITUDES["Changan"],6)
    assert (matches(model_month_lengths(169),a6),matches(model_month_lengths(429),a6))==(9,4)
    assert (matches(model_month_lengths(169),c6),matches(model_month_lengths(429),c6))==(5,10)
    # Earlier historical correction F(r)=r+floor(r/25) demands emendation of 餘 to 除.
    # A literal modulo interpretation would have a discontinuity:
    fmod=lambda r:r+r%25
    assert (fmod(24),fmod(25))==(48,25)
    print("PASS 57年714朔虚126唯一逆推657初余169；月朔虚固定330/703另计")
    print("PASS 657首月：A169=30日，B429/C598=29日（同一平tithi及月名条件）")
    print("PASS 657两地午夜真朔12月：169=(5,3),429=(10,10),598=(2,6)；探索非E3")
    print("PASS 703随机初余控制：≥10/12 Alexandria=201/703 Chang'an=86/703")
    print("PASS 06:00边界控制：169=(9,5)，429=(4,10)，真实日出另算")
    print("HOLD 古UT误差、明大德堂异文、429寄存器、餘/除、平朔/定朔、别年盲测")

if __name__=="__main__":
    main()
