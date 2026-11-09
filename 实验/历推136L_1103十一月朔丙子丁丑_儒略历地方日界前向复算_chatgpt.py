#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推136L: 1103宋崇宁二年十一月“丙子→丁丑”与现代真朔的同日判别。
NASA GSFC phases1101.html: 儒略历、Universal Time、1103年ΔT采用18分钟。
旧史《玉海》10: 观天推十一月丙子，官方将朔改定丁丑。
宋辽金元朔闰表与《中国历代朔闰表》作为后代历月对照，不当宋原本。
重要: 真朔日是本脚本的比较定义，不等于宣称古历使用了完全相同的日界或制度标准。
"""
from fractions import Fraction as F

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
LONGITUDE_E=F(11435,100)  # 汴京经度114.35°E；近似值
LMT_OFFSET_MIN=4*LONGITUDE_E
NASA_1103_DELTA_T_MIN=18   # NASA 表所用 TT-UT，不是观测到的真实确定值

def julian_jdn(year,month,day):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def gregorian_jdn(year,month,day):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045

def ganzhi(jdn):
    i=(jdn+49)%60
    return STEMS[i%10]+BRANCHES[i%12]

def hhmmss(minutes):
    mm=minutes%1440
    h=int(mm//60)
    m=int(mm%60)
    s=int((mm%1)*60)
    return "%02d:%02d:%02d"%(h,m,s)

# Calendar cross-check: Gregorian 2000-01-01 is 戊午, Julian 1103-02-09 辛巳.
assert gregorian_jdn(2000,1,1)==2451545
assert ganzhi(2451545)=="戊午"
assert julian_jdn(1103,2,9)==2123968
assert ganzhi(julian_jdn(1103,2,9))=="辛巳"
assert julian_jdn(1103,12,1)==gregorian_jdn(1103,12,8)
assert julian_jdn(1103,12,2)==gregorian_jdn(1103,12,9)

# NASA phase dates + UT clock; historical month-start dates are Julian dates (sexagenary-verified).
# The phase and historic table have different provenance; calendar table is a secondary reconstruction.
DATA=(
    ("十月", (1103,11,1), (19,49), (1103,11,2), "丁未", 0),
    ("十一月",(1103,12,1), (10,45), (1103,12,2), "丁丑",-1),
    ("十二月",(1103,12,30),(23,52), (1103,12,31),"丙午",0),
)
def classify(row,longitude=LONGITUDE_E,ut_shift_min=F(0)):
    name,utc_day,(hour,minute),recorded,recorded_gz,expected_error=row
    utc_jdn=julian_jdn(*utc_day)
    local=F(hour*60+minute)+4*longitude+ut_shift_min
    conjunction_jdn=utc_jdn+int(local//1440)
    record_jdn=julian_jdn(*recorded)
    assert ganzhi(record_jdn)==recorded_gz,(name,recorded_gz,ganzhi(record_jdn))
    assert conjunction_jdn-record_jdn==expected_error,(name,conjunction_jdn-record_jdn)
    return conjunction_jdn,record_jdn,hhmmss(local),conjunction_jdn-record_jdn

def run():
    assert LMT_OFFSET_MIN==F(2287,5)  # 457.4min=7h37m24s
    for row in DATA:
        cj,hj,local,delta=classify(row)
        print(row[0],"NASA local",local,"modern conjunction JDN",cj,
              "historic JDN",hj,"modern minus recorded day",delta,
              "historic ganzhi",ganzhi(hj),"modern ganzhi",ganzhi(cj))
    assert ganzhi(julian_jdn(1103,12,1))=="丙子"
    assert ganzhi(julian_jdn(1103,12,2))=="丁丑"
    assert ganzhi(julian_jdn(1103,11,2))=="丁未"
    assert ganzhi(julian_jdn(1103,12,31))=="丙午"
    assert classify(DATA[1])[2]=="18:22:24"
    assert classify(DATA[0])[2]=="03:26:24"
    assert classify(DATA[2])[2]=="07:29:24"
    assert [classify(r)[3] for r in DATA]==[0,-1,0]
    # ±4 hours is only a sensitivity test, NOT a measured ancient ΔT error interval.
    for dt_min in (-240,0,240):
        local_jdn,_,_,_=classify(DATA[1],ut_shift_min=F(dt_min))
        assert local_jdn==julian_jdn(1103,12,1)
    # ±2 hours leaves the two bracketing conjunction dates stable as well.
    for row in (DATA[0],DATA[2]):
        for dt_min in (-120,120):
            assert classify(row,ut_shift_min=F(dt_min))[0]==classify(row)[0]
    midnight_margin=F(1440)-(F(10*60+45)+LMT_OFFSET_MIN)
    assert midnight_margin==F(1688,5)  # 337.6 min = 5h37m36s
    # Calendrical 11th month includes the approximate mid-December winter solstice.
    assert julian_jdn(1103,12,2)<julian_jdn(1103,12,15)<julian_jdn(1103,12,31)
    print("Target Dec01 1103 Julian = Gregorian Dec08; "
          "modern conjunction local Bingzi, recorded revised Dingchou.")
    print("Target local-time margin to Dingchou midnight:",hhmmss(midnight_margin))
    print("PASS: historical correction later than modern conjunction civil day in this model.")
    print("SCOPE: actual Guantian and Zhantian intermediate algorithms UNKNOWN; "
          "old day-start rule and ΔT uncertainty require independent historical review.")
if __name__=="__main__":
    run()
