#!/usr/bin/env python3
"""P248: 1599 大統曆 leap-four and 紫微月序 competitors; E1, not E4 births.
The original 《紫微斗數全書》 leap-month->next rule is E2 transcription.
Swiss Ephemeris MOSEPH computations are modern controls, not Ming 平氣.
"""
from datetime import date,timedelta
from math import acos,cos,sin,radians,degrees
import swisseph as swe
B='子丑寅卯辰巳午未申酉戌亥'; T='甲乙丙丁戊己庚辛壬癸'
origin=date(1599,5,24)
def jdn(d):
 a=(14-d.month)//12;y=d.year+4800-a;m=d.month+12*a-3
 return d.day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045
def ganzhi(d):
 k=(jdn(d)+49)%60
 return T[k%10]+B[k%12]
def lon(j,p):return swe.calc_ut(j,p,swe.FLG_MOSEPH)[0]
def angle(j):
 x,y=lon(j,swe.MERCURY),lon(j,swe.VENUS)
 a,b,c,d=map(radians,(x[0],x[1],y[0],y[1]))
 return degrees(acos(max(-1,min(1,sin(b)*sin(d)+cos(b)*cos(d)*cos(a-c)))))
def binary_solar75():
 a=swe.julday(1599,6,6,0,swe.GREG_CAL);b=a+2
 for _ in range(52):
  m=(a+b)/2
  if lon(m,swe.SUN)[0]<75:a=m
  else:b=m
 return (a+b)/2

def month(policy,n,j,jie):
 return (5 if policy==0 else 4 if policy==1 else
         4 if policy==2 and n<15 else
         4 if policy==3 and n<=15 else
         4 if policy==4 and j<jie else 5)
# Explicit conditional branches, not universal historical attribution.
assert ganzhi(origin)=='己卯' and ganzhi(date(1599,6,4))=='庚寅'
assert origin+timedelta(days=29)==date(1599,6,22)
print('MONTH_BOUNDARY',origin,'閏四初一',date(1599,6,22),'五月初一')
print('HISTORICAL_EVENT 1599-06-04 閏四月十二 庚寅: 辰星犯太白 (明史卷26)')
j0=swe.julday(1599,6,4,12,swe.GREG_CAL)
sep=angle(j0)
assert .12<sep<.14
print('SWISS_2.10.03_MOSEPH noonUT angular_distance_deg',f'{sep:.6f}')
jie=binary_solar75();yr,mo,dy,h=swe.revjul(jie,swe.GREG_CAL)
assert (yr,mo,dy)==(1599,6,6)
print('MODERN_TRUE_QI lambda75 UTC',f'{yr}-{mo:02}-{dy:02}',f'{h:.5f}h','NOT_MING_PINGQI')
counts=[0]*5; trials=0
for n in range(1,30):
 d=origin+timedelta(days=n-1)
 j=swe.julday(d.year,d.month,d.day,12,swe.GREG_CAL)
 for policy in range(5):
  m=month(policy,n,j,jie)
  assert m in (4,5)
  counts[policy]+=(m==5)
  for H in range(12):
   life=B[(m+1-H)%12];body=B[(m+1+H)%12]
   assert life in B and body in B
   trials+=1
assert counts==[29,0,15,14,16] and trials==1740
print('MONTH_MODELS five_month_day_counts',counts,'CHECKED',trials)
print('HOUR_寅 m4 -> 命卯身未; m5 -> 命辰身申')
print('HISTORICAL_GATES S1_rule_ink_open E3_birth_0 E4_fivefield_0 E5_transmission_open')
