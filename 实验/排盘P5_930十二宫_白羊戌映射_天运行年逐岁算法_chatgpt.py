#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P5 historical-chart operators, independent executable cross-check.

History: Ge 2025 Table 1 = scholarly reconstruction, NOT original P.Ch.4071
wheel; Niu 2015 section-by-section and age-year text; Ming shi j.37
12 zodiac/earthly-branch correspondence. Swiss Moshier outputs MODERN
conditional sky: 930-10-03 Julian, assumed Dunhuang 40.14N 94.66E,
local mean solar time. Not 930 historical stellar ephemeris and not E3 blind.
"""
from math import floor
import swisseph as swe
ZODIAC='白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼'.split()
BRANCHES=list('子丑寅卯辰巳午未申酉戌亥')
TOPICS='命宫 财帛 兄弟 田宅 男女 僮仆 夫妻身宫 病厄 迁移 官禄 福德 困穷'.split()
# Scholar's retrospective Table 1 derived from ONE P.Ch.4071 witness.
GE_ZODIAC='天蝎 人马 摩羯 宝瓶 双鱼 白羊 金牛 双子 巨蟹 狮子 室女 天秤'.split()
GE_BRANCH=list('卯寅丑子亥戌酉申未午巳辰')
# Ming shi j.37 Huihui-calendar independent printed convention.
MING_BRANCH=list('戌酉申未午巳辰卯寅丑子亥')
# Reported 930 manuscript planet-sign labels; from earlier J37.
BODIES=[('太阳',swe.SUN,6),('水星',swe.MERCURY,5),
        ('金星',swe.VENUS,6),('火星',swe.MARS,5),
        ('木星',swe.JUPITER,10),('土星',swe.SATURN,9)]
def zodiac_index(deg): return floor((deg%360)/30)
def branch(sign_index): return (10-sign_index)%12
def house(sign_index,first_index=7): return (sign_index-first_index)%12+1
def yearly(age): return (7+age-1)%12
def sky(hour):
    jd=swe.julday(930,10,3,hour-94.66/15,swe.JUL_CAL)
    p={name:swe.calc_ut(jd,k,swe.FLG_MOSEPH)[0][0]%360 for name,k,_ in BODIES}
    moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]%360
    asc=swe.houses_ex(jd,40.14,94.66,b'P')[1][0]%360
    return p,moon,asc

def run():
    table=[(n+1,TOPICS[n],ZODIAC[(7+n)%12],BRANCHES[branch((7+n)%12)])
           for n in range(12)]
    assert [x[2] for x in table]==GE_ZODIAC
    assert [x[3] for x in table]==GE_BRANCH
    assert [BRANCHES[branch(i)] for i in range(12)]==MING_BRANCH
    # b=10-z (mod12): one fixed anchor+orientation determines whole table;
    # its twelve entries are NOT twelve independent ancient observations.
    transforms={(offset,slope):sum((offset+slope*i)%12==branch(i)
                      for i in range(12)) for offset in range(12) for slope in (-1,1)}
    assert [k for k,v in transforms.items() if v==12]==[(10,-1)]
    assert max(v for k,v in transforms.items() if k!=(10,-1))==2
    # 21 selected scholarly-transcribed ages, all one ancient manuscript.
    ages={1:7,2:8,42:0,43:1,44:2,45:3,46:4,47:5,48:6,49:7,
          50:8,51:9,52:10,53:11,54:0,55:1,56:2,57:3,58:4,59:5,60:6}
    assert len(ages)==21 and all(yearly(a)==v for a,v in ages.items())
    # House anchor+calendar age produces 930+(age-1), but not planets' annual degrees.
    assert [(a,ZODIAC[yearly(a)],930+a-1) for a in (49,50,55,60)]==[
        (49,'天蝎',978),(50,'人马',979),(55,'金牛',984),(60,'天秤',989)]
    # Negative-control: one age-40 phrase 卯/命宫 is NOT the yearly sign!
    assert ZODIAC[yearly(40)]=='宝瓶' and BRANCHES[branch(7)]=='卯'
    p,moon,asc=sky(16)
    _,_,asc8=sky(8)
    assert [zodiac_index(p[name])==ancient for name,_,ancient in BODIES]==[True]*6
    assert ZODIAC[zodiac_index(asc)]=='双鱼' and ZODIAC[zodiac_index(asc8)]=='天蝎'
    assert abs(asc-337.223666)<0.02 and abs(asc8-216.620)<0.03
    moon_regs={'birth_day_duty_房':house(7),'cited_翼_室女':house(5),
               'modern_true_moon':house(zodiac_index(moon))}
    assert moon_regs=={'birth_day_duty_房':1,'cited_翼_室女':11,'modern_true_moon':3}
    assert house(6)==12 and house(5)==11 and house(10)==4 and house(9)==3
    print('P5 PASS: GE 12 houses, Ming 12 branch labels, 21 selected ages')
    print('12 houses from Scorpio:')
    for h,label,z,b in table: print(h,label,z,b)
    print('Annual age anchor: 49 Scorpio; 50 Sagittarius; 55 Taurus; 60 Libra')
    print('NEGATIVE age40: 年行宝瓶 vs 卯命宫 (different fields)')
    for name,_,obs in BODIES:
        print('NATAL_PLANET',name,'modern_sign',ZODIAC[zodiac_index(p[name])],
              'historical_sign',ZODIAC[obs], 'reconstructed_house',house(obs))
    print('MOON_REGISTERS',moon_regs,'modern_moon_lon',round(moon,6))
    print('ASC_AT_ORIGINAL_SHEN16',round(asc,6),'ASC_AT_EMENDED_CHEN08',round(asc8,6))
    print('EVIDENCE: all textual ages same manuscript; NOT E3 blind; 1268 original natal palace still unread')
if __name__=='__main__':run()
