#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J7 | 明大德堂本卷104《推高月》原页定位后，未断句高月常数的可识别性测试。
证据：
NLC 大德堂明抄本《開元占經》第22册（PDF第7页、卷104推高月章，
本站实际逐页浏览同位影像）：https://commons.wikimedia.org/w/index.php?page=7&title=File%3ANLC892-411999014866-34267_%E9%96%8B%E5%85%83%E5%8D%A0%E7%B6%93_%E7%AC%AC22%E5%86%8A.pdf
注：第22册为大德堂“明代抄本”，不是唐代原件/明刻本；
馆藏标大德堂明[1368–1644]只表示宽泛原件时代。
实页连续大字：“恒加差十八相二十六度四十一分一相十三度四十五分置為高月位”。
未见可判的标点或注释分出两个常数的寄存器/来源/时代。
不能靠一组穿越657年的现代/古平均远地点拟合一个新相位零点来伪称历史起源。
此脚本只验证'同一动态算法 + 不同初相候选'的模型性质，不声称其为实际古算。
与 J6 研究区别：J6对照Mercier条件初相；本轮验证各候选对任何积日的区分不随N而消失，
尤其一日/5h时区变换不可能弥合不同候选的>162度相位差。
"""
from fractions import Fraction as F

DAYS=(0,1,8,9,29,30,60,703,20819,52239)
A=18*30+26+F(41,60)
B=30+13+F(45,60)
SPEED=F(401,3600)
LUNAR_SIX_SEGMENTS=(77,71,61,47,30,10)
MAX_MOON_EQUATION=F(sum(LUNAR_SIX_SEGMENTS),60)
MODERN_TIME_OFFSET=F('108.9401')/360-F('29.9187')/360 # geography only, not ancient input

def goa_dynamic(n):
    """N>=0, direct ancient operator's dynamic portion (not const A/B):
    N÷9 gives degree and remainder; 60*remainder÷9 is minute;
    N÷60 gives additional minute; minute carry is automatic.
    """
    assert isinstance(n,int) and n>=0
    q, r=divmod(n,9)
    return F(q)+(F((60*r)//9)+F(n//60))/60

def phase(n,radix):
    return (goa_dynamic(n)+radix)%360

def cyc(a,b):
    return (F(a)-F(b)+180)%360-180

def test():
    assert A==F(34001,60)  # 18相26度41分，原数可超过一周；mod360=206°41′
    assert B==F(175,4)     # B: 1相13度45分
    assert A>360 and (A%360)==F(12401,60)
    assert 0 < abs(cyc(A,B)) < 180
    assert cyc(A,B)==F(2444,15) # 162.933333...
    for n in DAYS:
        assert 0<=phase(n,A)<360 and 0<=phase(n,B)<360
        assert cyc(phase(n,A),phase(n,B))==cyc(A,B)
        # Full integer-day accumulating arithmetic loses <2 angular minutes
        # relative to exact continuous 401/3600° per day.
        assert -F(1,30) < goa_dynamic(n)-SPEED*n <=0
    # Even if A/B were hypothetical radices of the same body at two
    # epochs, a small geographic shift is not enough to reconcile them.
    geo_shift=SPEED*MODERN_TIME_OFFSET
    assert 0<geo_shift<F(1,30)
    assert 0<SPEED<F(1,8) and abs(cyc(A,B))>160
    need_days=abs(cyc(A,B))/SPEED
    assert 1462<need_days<1464
    # Max six-stage lunar correction 296'=4°56′, derived from same卷104 text;
    # two extreme anomalies cannot shift the corrected lunar position by
    # more than double its amplitude (9°52′) if mean Moon remains frozen.
    assert MAX_MOON_EQUATION==F(74,15)
    assert 2*MAX_MOON_EQUATION==F(148,15)
    print("PASS: 明大德堂卷104 PDF index page7 影印来源，原文大字初相无明确分隔")
    print("A=十八相二十六度四十一分，黄道规范化=",float(A%360),"°")
    print("B=一相十三度四十五分，黄道规范化=",float(B%360),"°")
    print("A−B circular gap=",float(cyc(A,B)),"°")
    print("Hypothetical same-object days to traverse gap=",float(need_days))
    print("Modern Alexandria-Chang'an longitude-only time fraction day=",float(MODERN_TIME_OFFSET),
          "⇒Jiuzhi high Moon phase",float(geo_shift),"°")
    print("Moon max correction single / double degrees=",
          float(MAX_MOON_EQUATION),float(2*MAX_MOON_EQUATION))
    for n in DAYS:
        print(f"N={n:5d} | high_month_dyn={float(goa_dynamic(n)%360):.6f}° | "
              f"ifA={float(phase(n,A)):.6f}° | ifB={float(phase(n,B)):.6f}° | "
              f"persistent signed gap={float(cyc(phase(n,A),phase(n,B))):.6f}°")
    print("TEXTUAL GATE: PDF source does not delimit A/B roles; actual radix/origin remains UNREAD.")
    print("HISTORICAL GATE: 1883 Gu 九执历解 actual internal pages still UNREAD.")
    print("NO inference of 唐朝月孛七政四余实盘 or source civilization.")
if __name__=="__main__":test()
