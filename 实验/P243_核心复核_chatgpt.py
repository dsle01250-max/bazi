#!/usr/bin/env python3
"""P243 E1 negative controls; source textual witness E2, not historical E3/E4/E5."""
from itertools import product
from math import atan2, asin, sin, cos, radians, degrees
R='子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬'
T=[('甲','寅','卯'),('丙','巳','午'),('庚','申','酉'),('壬','亥','子'),('乾','戌','亥'),('坤','未','申'),('艮','丑','寅'),('巽','辰','巳'),('乙','卯','辰'),('丁','午','未'),('辛','酉','戌'),('癸','子','丑')]
for name,before,after in T:
 i=R.index(name); assert R[(i-1)%24]==before and R[(i+1)%24]==after
print('E2_TABLE 12/12 structure PASS (Wu Yu 2017 p259 comparison, not Yuan original ink)')
def az(phi,dec,hour_angle):
 p,d,h=map(radians,(phi,dec,hour_angle))
 east=-cos(d)*sin(h);north=cos(p)*sin(d)-sin(p)*cos(d)*cos(h)
 up=sin(p)*sin(d)+cos(p)*cos(d)*cos(h)
 a=(degrees(atan2(east,north))+360)%360
 alt=asin(up)
 b=(degrees(atan2(-cos(d)*sin(h)/cos(alt),(sin(d)-sin(p)*sin(alt))/(cos(p)*cos(alt))))+360)%360
 assert abs(a-b)<1e-9
 return a
for phi,dec in product((20,40,55),(-23.44,0,23.44)):
 a=az(phi,dec,15)
 print('GEOM',phi,dec,f'{a:.5f}',R[round(a/15)%24])
assert R[round(az(40,-23.44,15)/15)%24]=='丁'
assert R[round(az(40,23.44,15)/15)%24]=='坤'
print('AZ_CONTROL phi40 winter',f'{az(40,-23.44,15):.5f}','summer',f'{az(40,23.44,15):.5f}','delta',f'{az(40,23.44,15)-az(40,-23.44,15):.5f}')
num=0;zero=[0]*12
for mc,mz,h,S in product(range(1,13),range(1,13),range(12),range(12)):
 c=(4-mc-h)%12;s=(S+3-h)%12;b=(mz+1+h)%12
 r1=(s-c)%12;r2=(c+b-5)%12;r3=(s+b-5)%12
 assert (r1,r2,r3)==((S+mc-1)%12,(mz-mc)%12,(S+mz-1)%12)
 assert (r1+r2)%12==r3
 if r3==0:zero[mc-1]+=1
 num+=1
assert num==20736 and zero==[144]*12
print('MONTH_RANK',num,'PASS mC and H canceled from r3; zeros_each_mC',zero[0])
for solar_jump,lunar_jump in product((0,1),repeat=2):
 S=(1-4-solar_jump)%12;mz=4+lunar_jump
 assert (S+mz-1)%12==(lunar_jump-solar_jump)%12
 print('TWO_CUT',solar_jump,lunar_jump,(S+mz-1)%12)
print('E1_PASS; S1_original_ink_0 E3_birth_0 E4_complete_chart_0 E5_lineage_OPEN')
