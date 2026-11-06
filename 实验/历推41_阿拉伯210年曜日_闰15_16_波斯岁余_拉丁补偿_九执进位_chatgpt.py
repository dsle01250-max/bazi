#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推41：库什雅尔Jāmiʿ Zīj阿拉伯曜日表、波斯旧新岁余、拉丁notae对消，
及中国九执floor进位的不可套用反证。标准库、整数运算、无外部依赖。
源典见：
  备忘/增量备忘_20261106_历推41_库什雅尔210年曜日_闰15与16_拉丁补偿换元_chatgpt.md
注意：算术表历月首 != 某地真实初见新月；无声称历史E3盲测。
"""
KUSH={2,5,7,10,13,15,18,21,24,26,29}
FAZARI={2,5,7,10,13,16,18,21,24,26,29}
EPOCH_ASTRONOMICAL_JDN=1948439 # Julian 622-07-15 Thu, note5
WEEK_FROM_SAT=("Sat","Sun","Mon","Tue","Wed","Thu","Fri")

def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def julian_ymd(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return d-4800+m//10, m+3-12*(m//10),e-(153*m+2)//5+1

def nota(j):
    # JDN%7: Mon0...Sun6; Kūshyār table has Saturday0...Friday6
    return (j+2)%7

def is_leap(year,pattern):
    return ((year-1)%30)+1 in pattern

def year_start(year,pattern):
    assert year>=1
    return EPOCH_ASTRONOMICAL_JDN+354*(year-1)+sum(
        is_leap(k,pattern) for k in range(1,year))

def month_offset(month):
    assert 1<=month<=12
    return sum(30 if m%2 else 29 for m in range(1,month))

def month_start(year,month,pattern):
    return year_start(year,pattern)+month_offset(month)

def omit(n,c):
    return (11*n+c)//703, (11*n+c)%703

def main():
    assert julian_jdn(622,7,15)==EPOCH_ASTRONOMICAL_JDN
    assert nota(EPOCH_ASTRONOMICAL_JDN)==5 # Thursday
    assert len(KUSH)==len(FAZARI)==11
    assert len(KUSH.symmetric_difference(FAZARI))==2
    assert sum(354+is_leap(y,KUSH) for y in range(1,31))==10631
    assert (10631%7,7*10631,7*10631%7)==(5,74417,0)
    assert (28*365+7)%7==0
    assert (7*365)%7==0

    # Exact numbers from van Dalen 2021 Part II table 5 (p.93).
    assert {y:nota(year_start(y,KUSH)) for y in (1,16,22,31,211,421)}=={
        1:5,16:1,22:6,31:3,211:5,421:5}
    assert (month_offset(1)%7,month_offset(2)%7,month_offset(9)%7)==(0,2,5)
    assert nota(month_start(22,9,KUSH))==(6+5)%7==4
    assert (julian_ymd(month_start(22,9,KUSH)),
            WEEK_FROM_SAT[nota(month_start(22,9,KUSH))])==(
                (643,7,23),"Wed")

    # Year 16 is the sharp discriminator; year 17 resets.
    assert year_start(15,KUSH)==year_start(15,FAZARI)
    assert (year_start(16,KUSH),year_start(16,FAZARI))==(1953755,1953754)
    assert (julian_ymd(year_start(16,KUSH)),
            julian_ymd(year_start(16,FAZARI)))==(
                (637,2,2),(637,2,1))
    assert (nota(year_start(16,KUSH)),nota(year_start(16,FAZARI)))==(1,0)
    assert year_start(17,KUSH)==year_start(17,FAZARI)
    for y in range(1,421):
        diff=year_start(y,KUSH)-year_start(y,FAZARI)
        assert diff==(1 if (y-1)%30+1==16 else 0)

    # Persian Table 6 (old after 8th month vs later end-of-year)
    # First-year Farwardin note3 Tuesday; month9 3/5; month12 2/4.
    persian_epoch_week=3
    for month,old,new in [(9,3,5),(12,2,4)]:
        offset=(month-1)*30
        assert (persian_epoch_week+offset+5)%7==old
        assert (persian_epoch_week+offset)%7==new
        assert (old-new)%7==5

    # Latin Toledan table in manuscript C (Nothaft 2023): year+1, month-1
    # is additive redistribution preserving the final weekday for every argument.
    seen=0
    for y in range(1,211):
        for month in range(1,13):
            Y=nota(year_start(y,KUSH))
            M=month_offset(month)%7
            assert (Y+M)%7 == ((Y+1)+(M-1))%7
            seen+=1
    assert seen==2520

    # Chinese Jiuzhi floor operator is *not* same gauge:
    # At fixed N, phase169→429 changes the omitted-day quotient at 260/703.
    diff_counts={0:0,1:0}
    for n in range(703):
        a,_=omit(n,169);b,_=omit(n,429)
        assert (b-a) in diff_counts
        diff_counts[b-a]+=1
    assert diff_counts=={0:443,1:260}
    assert (omit(0,169)[0],omit(0,429)[0])==(0,0)
    assert (omit(25,169)[0],omit(25,429)[0])==(0,1)
    # No universal constant correction q429 - k == q169 can exist.

    # The *legitimate* alternative in 历推36 is a simultaneous shift in the
    # accumulated tithi, not only adjusting a final table entry.
    assert 11*2580+169==40*703+429
    for n in range(10000):
        qa,ra=omit(n+2580,169)
        qb,rb=omit(n,429)
        assert (qa-qb,ra-rb)==(40,0)

    print("PASS source Table5: y1=5,y16=1,y22=6,y31=3,y211=5,y421=5")
    print("PASS AH22 Ramadan1 = 643-07-23 Julian Wed: 6+5 mod7=4")
    print("PASS KUS leap year15 vs FAZARI year16: AH16 one day; AH17 resets")
    print("PASS lunar weekday full recurrence 210y; Julian28y; Persian7y")
    print("PASS Persian old/new month9 3/5 and month12 2/4 encode a 5d shift")
    print("PASS Latin split notae +/-1 cancels for all 2520 y/m combinations")
    print("PASS Jiuzhi 169→429 same-N floor carry differs on 260/703; no constant post-fix")
    print("PASS Jiuzhi tithi+2580 phase169 vs phase429 gives constant quotient shift40")
    print("HOLD ancient manuscript facsimiles, external observed crescents, 429 Chinese register E3/E5")

if __name__=="__main__":
    main()
