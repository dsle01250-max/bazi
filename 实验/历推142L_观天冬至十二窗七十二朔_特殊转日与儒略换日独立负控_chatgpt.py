#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推142L: 12个冬至窗口/72朔日、全部月转特殊行与儒略JDN负控。
本模型仅是冻结的137-141L H1数学候选。非宋代官历真实执行的已证算法。
《宋史》77: https://zh.wikisource.org/wiki/宋史/卷077
后出朔闰表: https://ytliu0.github.io/ChineseCalendar/LiaoJinYuan_calendars_simp.html
"""
from fractions import Fraction as Q

D=12030
Y=4393880
SYNODIC=355253
TURN=Q(3314820389,10000)
LIMIT=Q(88)+Q(10958,D)
THRESHOLD=Q(3*D,4)
ORD={
1:(0,1187,1),2:(1187,1089,1),3:(2276,945,1),
4:(3221,765,1),5:(3986,560,1),6:(4546,322,1),
8:(4959,-154,1),9:(4805,-369,1),10:(4436,-594,1),
11:(3842,-810,1),12:(3032,-979,1),13:(2053,-1099,1),
15:(270,1161,-1),16:(1431,1052,-1),17:(2483,900,-1),
18:(3383,711,-1),19:(4094,512,-1),20:(4606,279,-1),
22:(4922,-198,-1),23:(4724,-423,-1),24:(4301,-657,-1),
25:(3644,-846,-1),26:(2798,-1008,-1),27:(1116,-1116,-1),
}
def lunar_correction(t,row27=1116):
    day=int(t//D)+1
    r=t%D
    if day==7:
        return Q(4869)+Q(99)*r/10690 if r<=10690 else Q(4968)-Q(9)*(r-10690)/1340
    if day==14:
        return Q(954)-Q(954)*r/9351 if r<=9351 else -Q(270)*(r-9351)/2679
    if day==21:
        return -(Q(4885)+Q(82)*r/8011 if r<=8011 else Q(4967)-Q(45)*(r-8011)/4019)
    if day==28:
        assert 0<=r<=6672
        return -(Q(674)-Q(674)*r/6672)
    initial,rate,sgn=ORD[day]
    if day==27:
        initial=row27  # 1116 literal; 1790 conjectured continuity (not verified original)
    return sgn*(Q(initial)+Q(rate)*r/D)

def candidate(y,k,row27=1116):
    winter=(5944808+(y-1092)+1)*Y  # conditional ordinal; original 算外 unverified
    mean=winter-winter%SYNODIC+k*SYNODIC
    x=abs(Q(winter-mean,D))
    assert x<=LIMIT,"Not a year-round solar model!"
    lunar=lunar_correction(Q(mean)%TURN,row27)
    sgn=1 if mean>=winter else -1
    f=lambda u:sgn*Q(100,366)*u*(2*LIMIT-u)
    n=int(x);u=x-n
    sun=f(n)+(f(n+1)-f(n))*u
    total=Q(mean%D)+lunar+sun
    return mean//D+total//D+int(total%D>=THRESHOLD)

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jdn_julian(jdn):
    c=jdn+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

BASE=candidate(1096,0)
BASE_JDN=julian_jdn(1096,11,18)
def label(serial):
    return "%04d-%02d-%02d"%jdn_julian(BASE_JDN+serial-BASE)

# Date labels are from ONE modern reconstruction, not 72 independent Song records.
# 1103-12-02 is the amended official date, whereas H1 is the preceding 观天 model.
REF={
1092:"1092-10-04 1092-11-02 1092-12-02 1092-12-31 1093-01-30 1093-02-28",
1093:"1093-09-24 1093-10-23 1093-11-22 1093-12-21 1094-01-19 1094-02-18",
1094:"1094-10-12 1094-11-11 1094-12-11 1095-01-09 1095-02-08 1095-03-09",
1095:"1095-10-01 1095-10-31 1095-11-30 1096-01-28 1096-02-27",
1096:"1096-09-19 1096-10-19 1096-11-18 1096-12-18 1097-01-16 1097-02-15",
1097:"1097-10-08 1097-11-07 1097-12-07 1098-01-06 1098-02-04 1098-03-06",
1098:"1098-09-28 1098-10-27 1098-11-26 1098-12-26 1099-01-24 1099-02-23",
1099:"1099-10-17 1099-11-15 1099-12-15 1100-01-13 1100-02-12 1100-03-13",
1100:"1100-10-05 1100-11-04 1100-12-03 1101-01-02 1101-01-31 1101-03-02",
1101:"1101-09-25 1101-10-24 1101-11-23 1101-12-22 1102-01-21 1102-02-19",
1102:"1102-10-14 1102-11-12 1102-12-12 1103-01-10 1103-02-09 1103-03-10",
1103:"1103-10-03 1103-11-02 1103-12-02 1103-12-31 1104-01-30 1104-02-28",
}
def evaluate(row27=1116):
    errors=[]
    conflicts=[]
    badlengths=[]
    checked=0
    for y,txt in REF.items():
        seq=[candidate(y,k,row27) for k in range(-2,4)]
        for k,s,date_expected in zip(range(-2,4),seq,txt.split()):
            checked+=1
            predicted=label(s)
            if predicted!=date_expected:
                errors.append((y,k,predicted,date_expected))
        length=[b-a for a,b in zip(seq,seq[1:])]
        badlengths.extend((y,x) for x in length if x not in (29,30))
        for size,num in ((30,4),(29,3)):
            for i in range(len(length)-num+1):
                if length[i:i+num]==[size]*num:
                    conflicts.append((y,size,i-2))
    return checked,errors,conflicts,badlengths

n,errors,conflicts,badlengths=evaluate(1116)
assert n==72 and not badlengths
assert errors==[
 (1096,2,"1097-01-17","1097-01-16"),
 (1103,0,"1103-12-01","1103-12-02"),
]
assert conflicts==[(1096,30,-2)]
assert evaluate(1790)==(n,errors,conflicts,badlengths)
y1103=[candidate(1103,k) for k in range(-2,4)]
assert [b-a for a,b in zip(y1103,y1103[1:])]==[30,29,30,30,29]
y1095=[candidate(1095,k) for k in range(-2,4)]
assert [b-a for a,b in zip(y1095,y1095[1:])]==[30,30,30,29,30]
assert julian_jdn(1100,3,1)-julian_jdn(1100,2,28)==2
assert julian_jdn(1103,12,1)-julian_jdn(1096,11,18)==2569

if __name__=="__main__":
    print("PASS conditional H1 candidate:",n-len(errors),"/",n)
    print("unamended mismatches:",errors)
    print("illegal runs:",conflicts,"illegal month-lengths:",badlengths)
    print("1095 triple big (allowed), 1103 change without four big.")
    print("27th-day 1116 vs mathematical candidate 1790: 72 month-start labels invariant.")
    print("141L nearest-threshold smoothing has NO second independent positive test.")
