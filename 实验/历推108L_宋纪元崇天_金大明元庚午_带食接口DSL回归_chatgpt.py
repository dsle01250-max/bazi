#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推108L：宋纪元/崇天 vs 金大明/元庚午交食接口的可证伪DSL。
文本依据：宋史卷73、79-80；金史卷21-22；元史卷56-57。
只对来源明确的局部函数做断言，其他原法参数必须保留UNKNOWN。
作者 ChatGPT-Web | 2026-11-08
"""
from fractions import Fraction as F
from dataclasses import dataclass

@dataclass(frozen=True)
class CalendarParams:
    title: str
    day_rule: int
    year_rule: int
    synodic_rule: int
    node_rule: F | None

SONG_JIYUAN=CalendarParams("宋纪元",7290,2662626,215278,None)
JIN_DAMING=CalendarParams("金大明重修",5230,1910224,154445,F(1423199368,10000))
YUAN_GENGWU=CalendarParams("元庚午",5230,1910224,154445,F(142319930620,1000000))

# Source signature: Jin Shi 22 and Yuan Shi 57. Gold '35/望' is
# a collation variant; early Jin text 35/朔 and modern transcriptions 30/望.
GOLD_YUAN_LUNAR_SIGNATURE=(5100,1700,340,35,2100,15,4200)

def jin_yuan_partial_duration(m:F,moon_speed:F,constant:int=35)->F:
    m=F(m); moon_speed=F(moon_speed)
    if not (0<m<=10 and constant in (30,35) and moon_speed>0):
        raise ValueError("Require eclipse magnitude 0<M<=10, known C=30/35, moon velocity>0")
    return m*(constant-m)*2100/moon_speed

def song_chongtian_lunar_fan(distance:F, branch:str, opening_rate:int=1112)->F:
    """崇天历月食泛用分: 前后分退一等自乘; 交初935/交中1156.
    opening_rate=1112 for some transcriptions; other witness has 1111.
    This is NOT final 定用分 (multiply 1337 and divide monthly turn speed later).
    """
    x=F(distance)
    if x<0: raise ValueError("distance >= 0")
    if branch=="交初": return F(opening_rate)-x*x/(10*935)
    if branch=="交中": return F(900)-x*x/(10*1156)
    raise ValueError("branch must be 交初 or 交中")

def song_jiyuan_lunar_fan(distance:F)->F:
    """纪元历: 月食泛用分=656-(交前后分²退二位)/704.
    The final 定用分 needs lunar monthly gain/loss type and rate, not inferred.
    """
    d=F(distance)
    if d<0: raise ValueError("distance >=0")
    return F(656)-d*d/(100*704)

def partial_visible_magnitude(peak_time:F, horizon_time:F, maximum:F, half_duration:F)->F:
    """Common PARTIAL-eclipse interface in Song Jin Yuan sources.
    All time inputs are a single ancient day-unit scale: NO implicit longitude or UT conversion.
    The result is a FORMAL magnitude at a horizon, not a visibility guarantee.
    Total-eclipse/既 inner-outer regimes are excluded and require separate code.
    """
    t=F(peak_time); h=F(horizon_time); mag=F(maximum); u=F(half_duration)
    if not (mag>0 and u>0): raise ValueError("Magnitude and half-duration must be positive")
    d=abs(t-h)
    if d>=u: return F(0)
    return mag*(1-d/u)

def type_branch(peak_in_day:bool, horizon:str)->str:
    """Textual stage label only; solar/lunar horizon visibility must be decided separately."""
    if horizon not in ("晨","昏"): raise ValueError("horizon")
    return ("漸進" if horizon=="晨" else "已退") if peak_in_day else ("已退" if horizon=="晨" else "漸進")

def tests():
    s,j,y=SONG_JIYUAN,JIN_DAMING,YUAN_GENGWU
    assert s.day_rule==7290 and j.day_rule==y.day_rule==5230
    assert j.year_rule==y.year_rule==1910224 and j.synodic_rule==y.synodic_rule==154445
    assert s.year_rule!=j.year_rule and s.synodic_rule!=j.synodic_rule
    assert j.node_rule-y.node_rule==F(309,50000) # 0.00618, not identical
    assert abs(float(j.node_rule-y.node_rule)-0.00618)<1e-10
    assert abs(float(F(s.year_rule,s.day_rule)-F(j.year_rule,j.day_rule)))<F(1,10000)
    assert abs(float(F(s.synodic_rule,s.day_rule)-F(j.synodic_rule,j.day_rule)))<F(1,100000)

    assert jin_yuan_partial_duration(F(5),F(1000),35)==F(315)
    assert jin_yuan_partial_duration(F(5),F(1000),30)==F(525,2)
    assert jin_yuan_partial_duration(F(5),F(1000),35)>jin_yuan_partial_duration(F(5),F(1000),30)
    assert song_chongtian_lunar_fan(0,"交初")==1112
    assert song_chongtian_lunar_fan(0,"交中")==900
    assert song_chongtian_lunar_fan(0,"交初",1111)==1111
    assert song_jiyuan_lunar_fan(0)==656
    assert song_jiyuan_lunar_fan(100)==F(656)-F(10000,70400)
    assert song_jiyuan_lunar_fan(100)!=song_chongtian_lunar_fan(100,"交初")

    for u in (F(100),F(121),F(300)):
        assert partial_visible_magnitude(1200,1200,5,u)==5
        assert partial_visible_magnitude(1200,1200+u/2,5,u)==F(5,2)
        assert partial_visible_magnitude(1200,1200-u/2,5,u)==F(5,2)
        assert partial_visible_magnitude(1200,1200+u,5,u)==0
        assert partial_visible_magnitude(1200,1200-u-F(1),5,u)==0
        assert 0<=partial_visible_magnitude(1200,1250,5,u)<=5

    assert (type_branch(True,"晨"),type_branch(True,"昏"))==("漸進","已退")
    assert (type_branch(False,"晨"),type_branch(False,"昏"))==("已退","漸進")
    for f,args in ((jin_yuan_partial_duration,(F(0),F(100))),
                   (partial_visible_magnitude,(1,1,5,0))):
        try: f(*args)
        except ValueError: pass
        else: raise AssertionError("missing input contract violation")

    print("PASS: 108L source-typed components and source-boundary regression.")
    print("宋纪元 source day/year/lunation:",s.day_rule,s.year_rule,s.synodic_rule)
    print("金元 shared day/year/lunation:",j.day_rule,j.year_rule,j.synodic_rule)
    print("金元 lunar node period difference (old day units):",float(j.node_rule-y.node_rule))
    print("identical partial downstream kernel: M*(1-|peak-horizon|/U), if |...|<U else 0")
    print("NOT TESTED: full/total eclipses, geographic sunrise, source-genealogy direction, ancient print lineage")

if __name__=="__main__": tests()
