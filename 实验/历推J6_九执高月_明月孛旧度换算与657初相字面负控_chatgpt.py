#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J6 | 高月、月孛：明古度自闭合、跨历速率、未判初相的预注册负控。

历史原文：
- 《开元占经》卷104，推高月章：18相26度41分、一相13度45分；
  两者怎样在原寄存器加差/并列仍不明确，不能先决为同一个相位。
- 《古今律历考》卷64：月孛「六十二日行七度，六十二年而七周天」；
  古中国度应先按365 1/4 度一周转换至360°（假设岁长365 1/4日）。
  同书卷二明确旧说周天365 1/4度且太阳日行一度。
- 顾观光之说（《畴人传三编》《清史稿》507）：高月即月孛。
- Mercier Romaka：505历元JD=1905588.75，月度及月近点角
  (38100t−1984)/1040953 rev、(110t+664)/3031 rev。

只做E1有理数预测，不替代实读早期古刻、历元初值和星宫零点。
"""
from fractions import Fraction as F

CHINESE_CIRCLE=F(1461,4)
MODERN_CIRCLE=F(360)
YEAR_OLD=F(1461,4)
MING_NATIVE=F(7,62) # traditional du/day
MING_MODERN=MING_NATIVE*MODERN_CIRCLE/CHINESE_CIRCLE
JIUZHI=F(1,9)+F(1,3600)
ROMAKA=F(38100*360,1040953)-F(110*360,3031)
ROMAKA_JD=F('1905588.75')
ROMAKA_P0=(F(-1984,1040953)-F(664,3031))*360
J_657=F(1961106) # conditional Julian 657-03-20 noon UT
A=18*30+26+F(41,60)
B=30+13+F(45,60)

def mod360(x): return F(x)%360

def angular_diff(a,b):return (F(a)-F(b)+180)%360-180

def romaka_apogee(jd):
    return mod360(ROMAKA_P0+ROMAKA*(jd-ROMAKA_JD))

def run():
    # Same old angular ruler as old 365¼-day year: consistency becomes exact.
    assert MING_NATIVE*62*YEAR_OLD==7*CHINESE_CIRCLE
    assert MING_MODERN*62*YEAR_OLD==7*MODERN_CIRCLE
    assert MING_MODERN==F(1680,15097)
    assert MING_MODERN != MING_NATIVE
    assert JIUZHI==F(401,3600)
    assert F('0.11138')<ROMAKA<F('0.11140')
    for n in (62,20819,52239):
        print('N',n,
              'Ming-olddu/day interpreted as MODERN 360°, delta vs Jiuzhi °',
              float(n*(MING_MODERN-JIUZHI)),
              'WRONG literal old du=modern degree delta °',
              float(n*(MING_NATIVE-JIUZHI)),
              'Romaka vs Jiuzhi Δ°',float(n*(ROMAKA-JIUZHI)))
    print('source speed old du/d',float(MING_NATIVE),
          'converted modern degrees/d',float(MING_MODERN))
    print('period days Ming/Jiuzhi/Romaka',float(360/MING_MODERN),
          float(360/JIUZHI),float(360/ROMAKA))
    print('Ming vs Jiuzhi cycle difference days',float(360/MING_MODERN-360/JIUZHI))
    # Conditional, NOT ancient translations, of the two unpunctuated
    # constants after the Gao-yue accumulator; report nontrivial mismatch.
    at657=romaka_apogee(J_657)
    variants={'A-alone':A, 'B-alone':B,'A+B':A+B,'A−B':A-B,'B−A':B-A}
    diffs={}
    for name,phase in variants.items():
        delta=angular_diff(phase,at657)
        diffs[name]=abs(delta)
        print('NAIVE PHASE',name,'°',float(mod360(phase)),
              'against conditional Romaka 657 mean apogee',float(at657),
              'circular offset°',float(delta))
    assert min(diffs.values())>F(59)
    assert ROMAKA<F(12,100) # one day cannot explain 59-degree gap
    print('NEGATIVE CONTROL: no naive parsing gives absolute match (<59°);')
    print('cannot infer historical initial phase before independent source/epoch.')
    print('PASS all exact rational tests')

if __name__=='__main__':run()
