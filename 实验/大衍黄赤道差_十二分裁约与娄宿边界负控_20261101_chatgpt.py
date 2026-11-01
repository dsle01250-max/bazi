#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理28：固定开元二十八宿黄赤转换，检验中间余分裁约的反证。
Standard library only. Signed-floor and tie-low are EXPLORATORY, NOT ancient proof.
Source tables: 新唐书卷28上、旧唐书卷34; 旧唐四库网页异文需影印核验。
"""
import math
from fractions import Fraction as F

P=F(4441519,12160)
XU=F(3119,12160)
ORDER=list('斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕')
RED=list(map(F,[26,8,12,10,17,16,9,16,12,14,11,17,1,10,
                33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
RED[3]+=XU
TARGET=list(map(F,['23.5','7.5','11.25','10','17.75','17.25','9.75',
    '17.5','12.75','14.75','11','16.25','1','9.25','30','2.75','14.25',
    '6.75','18.75','19.25','18.75','13','9.5','15.75','5','4.75','17','10.25']))
assert len(ORDER)==len(RED)==len(TARGET)==28
assert sum(RED)==P and sum(TARGET)==F(1461,4)

def correction(t):
    t%=P
    quarter=P/4
    sector=int(t//quarter)
    x=t-sector*quarter
    d=min(x,quarter-x,F(45))
    steps=min(9,int(d//5))
    numerator=sum(5*(12-i) for i in range(steps))
    if steps<9:
        numerator+=(12-steps)*(d-5*steps)
    c=F(numerator,120)
    return c if sector%2==0 else -c

def quantize(c,mode):
    if mode=='exact':return c
    unit=F(1,12) if 'twelfth' in mode else F(1,120)
    if mode.endswith('signed_floor'):return math.floor(c/unit)*unit
    if mode.endswith('magnitude_trunc'):
        return (1 if c>=0 else -1)*math.floor(abs(c)/unit)*unit
    if mode.endswith('nearest'):
        return (1 if c>=0 else -1)*math.floor(abs(c)/unit+F(1,2))*unit
    if mode.endswith('floor'):return math.floor(c/unit)*unit
    raise ValueError(mode)

def quarter(p,tie_low=False):
    q=4*p
    if tie_low:return F(math.ceil(q-F(1,2)),4)
    return F(math.floor(q+F(1,2)),4)

def evaluate(dou,mode='exact',tie_low=False,target=None):
    target=TARGET if target is None else target
    t=-F(dou)
    bad=[];rows=[]
    for name,want,red in zip(ORDER,target,RED):
        p=red-(quantize(correction(t+red),mode)-quantize(correction(t),mode))
        shown=quarter(p,tie_low)
        rows.append((name,p,want,shown))
        if shown!=want:bad.append(name)
        t+=red
    return len(ORDER)-len(bad),bad,rows

def main():
    modes=[('exact',False),('twelfth_signed_floor',False),
           ('twelfth_magnitude_trunc',False),('twelfth_nearest',False),
           ('one120_floor',False),('one120_floor',True)]
    for d in [F(10),F(19,2),F('10.484457236842106')]:
        for mode,tie_low in modes:
            n,bad,rows=evaluate(d,mode,tie_low)
            print('winter_Dou',float(d),'mode',mode,'tie_low',tie_low,
                  'matched',n,'of28','bad',','.join(bad),
                  'Lou',round(float(rows[8][1]),9))
    assert evaluate(10)[0:2]==(27,['娄'])
    assert evaluate(10,'twelfth_signed_floor')[0]==28
    assert evaluate(10,'twelfth_magnitude_trunc')[0]==25
    assert evaluate(10,'twelfth_nearest')[0]==22
    assert evaluate(10,'one120_floor')[0]==27
    assert evaluate(10,'one120_floor',True)[0]==28
    assert evaluate(F(19,2))[0]==28
    assert evaluate(F('10.484457236842106'))[0]==25
    lou=evaluate(10)[2][ORDER.index('娄')][1]
    excess=lou-F(103,8)
    assert excess>0 and excess<F(1,1000)
    print('Lou over quarter threshold',float(excess),
          'in 3040 small units',float(excess*3040))
    wiki_siku=list(TARGET)
    wiki_siku[ORDER.index('房')]=F(23,4)
    wiki_siku[ORDER.index('心')]=F(4)
    assert sum(wiki_siku)==sum(TARGET)
    assert evaluate(F(19,2),target=wiki_siku)[:2]==(26,['房','心'])
    print('PASS: A arithmetic exact; discretization scenarios remain historical hypotheses')

if __name__=='__main__':main()
