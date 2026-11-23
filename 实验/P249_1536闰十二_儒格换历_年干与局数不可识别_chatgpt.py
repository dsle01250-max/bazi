#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P249 reproducible historical counterexample; no ancient chart S1 assertion.

Sources E2: Ming Shilu reign Jiajing 15, leap 12 壬子朔 (vol195),
Jiajing 16 first month 辛巳朔 (vol196); Ziwei Doushu Quanshu
vol3 起五寅例, 花甲納音歌; 進士之命 prose '陽男木三局'.
Calendar rule: the cited modern historical table uses JULIAN before 1582;
this program supplies BOTH proleptic Gregorian and Julian, never unlabeled.
"""
from datetime import date, timedelta
from itertools import product
from math import isclose
import swisseph as swe

GAN = '甲乙丙丁戊己庚辛壬癸'
ZHI = '子丑寅卯辰巳午未申酉戌亥'

def jdn(y, m, d, cal):
    a = (14-m)//12
    yy = y+4800-a
    mm = m+12*a-3
    base = d + (153*mm+2)//5 + 365*yy + yy//4
    if cal == 'GREGORIAN':
        return base - yy//100 + yy//400 - 32045
    if cal == 'JULIAN':
        return base - 32083
    raise ValueError(cal)

def gz(j):
    i = (j+49)%60
    return GAN[i%10]+ZHI[i%12]

def ziwei(m, h):
    # m=1 -> first lunar month. h=子0 ... 亥11
    return ((m+1-h)%12, (m+1+h)%12)

def board(year_stem, life_branch):
    # Printed five-tiger mapping 寅 start: 甲己丙; 乙庚戊; 丙辛庚;
    # 丁壬壬; 戊癸甲; then next branch + next heavenly stem.
    bases={'甲':'丙','己':'丙','乙':'戊','庚':'戊',
           '丙':'庚','辛':'庚','丁':'壬','壬':'壬','戊':'甲','癸':'甲'}
    start=GAN.index(bases[year_stem]); idx=ZHI.index(life_branch)
    assert idx>=2  # only 寅 and 卯 in this case
    palace_gan=GAN[(start+idx-2)%10]
    pair=palace_gan+life_branch
    pair_wood={'庚寅','辛卯'}
    pair_gold={'壬寅','癸卯'}
    if pair in pair_wood:return pair,'木三局'
    if pair in pair_gold:return pair,'金四局'
    raise AssertionError(('unpredeclared Nayin pair',pair))

# Book-boundary test: the same physical day has two Western labels.
for G, J, claim in [((1536,12,23),(1536,12,13),'壬午'),
                    ((1537,1,22),(1537,1,12),'壬子'),
                    ((1537,1,31),(1537,1,21),'辛酉'),
                    ((1537,2,20),(1537,2,10),'辛巳')]:
    jg=jdn(*G,'GREGORIAN'); jj=jdn(*J,'JULIAN')
    assert jg == jj and gz(jg)==claim
    print('DATE',claim,'GREGORIAN','%04d-%02d-%02d'%G,
          'JULIAN','%04d-%02d-%02d'%J,'JDN',jg)

lunar_12=jdn(1536,12,23,'GREGORIAN')
leap_12=jdn(1537,1,22,'GREGORIAN')
next_newyear=jdn(1537,2,20,'GREGORIAN')
assert leap_12-lunar_12==30 and next_newyear-leap_12==29
assert jdn(1537,1,31,'GREGORIAN')-leap_12==9
print('MING_SHILU_INTERVALS regular_12th_month_days=30 leap_12_days=29',
      'leap12_day10_western_Gregorian=1537-01-31')
print('HISTORICAL_YEAR_AT_1537_GREG_JAN31=1536_CYCLICAL_丙申',
      'NEXT_YEAREND=1537-02-20_GREG_丁酉')

# Real astronomical conjunction is near the historical leap month's start.
def elong(jd):
    m=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
    s=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
    return (m-s+180)%360-180
low=swe.julday(1537,1,21,0,swe.GREG_CAL)
high=low+2
assert elong(low)<0<elong(high)
for _ in range(48):
    middle=(low+high)/2
    if elong(middle)<0:low=middle
    else:high=middle
root=(low+high)/2
y,mo,d,h=swe.revjul(root,swe.GREG_CAL)
assert (y,mo,d)==(1537,1,21)
print('ASTRONOMY_E1_MOSEPH_TRUE_CONJUNCTION',swe.version,
      'GREG_1537-01-21','UT_hour',round(h,6),
      'Beijing_UTC_plus_8_is_Jan22',h+8>24,
      'NOT official Ming ping_shuo calculation')

h=ZHI.index('亥')
results=[]
for stem, month in product(('丙','丁'),(12,1)):
    M,B=ziwei(month,h)
    life=ZHI[M]; body=ZHI[B]
    gzpalace,bureau=board(stem,life)
    year_label=('丙申' if stem=='丙' else '丁酉')
    results.append((stem,month,life,body,gzpalace,bureau))
    print('COUNTERFACTUAL',year_label,'month',month,'hour亥',
          '命',life,'身',body,'命宫干支',gzpalace,'纳音局',bureau,
          '阳男' if stem=='丙' else '阴男')
assert results==[
 ('丙',12,'寅','子','庚寅','木三局'),
 ('丙',1,'卯','丑','辛卯','木三局'),
 ('丁',12,'寅','子','壬寅','金四局'),
 ('丁',1,'卯','丑','癸卯','金四局')]

for h in range(12):
    m12,b12=ziwei(12,h)
    m1,b1=ziwei(1,h)
    assert (m1-m12)%12==1 and (b1-b12)%12==1
    # Year's cyclical sign is an independent variable; don't mutate it via m.
print('IDENTIFIABILITY_PASS 12/12 birth hours: m12→m1 shifts 命+1, 身+1;',
      'but 亥时 both 丙年 cases have 木三局')
print('HISTORICAL_GATES 進士之命 title/E2 prose 阳男木三局 alone cannot choose 寅 vs 卯;',
      'ancient chart S1/M/B unavailable; no real E4 chart confirmed')
print('STATUS SOURCE-E1-PASS E2-DOCS-YES S1-CHART-BLOCKED E3-BIRTH-0 E4-0 E5-OPEN')
