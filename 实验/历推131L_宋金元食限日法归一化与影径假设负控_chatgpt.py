#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推131L：宋纪元、金大明、宋统天、元庚午月食食限的原生日法归一化。
只比较文本参数；不拿宋参数套金历元，不拟合NASA事件或古月影几何。
资料：宋史79-80/84，金史21-22，元史57现行电子本；早版原叶未读。
"""
from dataclasses import dataclass
from fractions import Fraction as F

@dataclass(frozen=True)
class Calendar:
    name: str
    daylaw: int
    total_limit: int
    outer_limit: int
    tenth_divisor: int

SONG_JIYUAN=Calendar("宋纪元",7290,2400,6800,440)
JIN_DAMING=Calendar("金大明",5230,1700,5100,340)
SONG_TONGTIAN=Calendar("宋统天",12000,3900,11200,730)
YUAN_GENGWU=Calendar("元庚午",5230,1700,5100,340)

def normalized(c):
    # Units of the historical mean day (NOT eclipse durations).
    return F(c.total_limit,c.daylaw),F(c.outer_limit,c.daylaw),F(c.tenth_divisor,c.daylaw)

def midpoint(c):
    return F(c.outer_limit+c.total_limit,2*c.daylaw)

def halfwidth(c):
    return F(c.outer_limit-c.total_limit,2*c.daylaw)

def naive_shadow_ratio(c):
    # Only if ancient distance-to-node d=κ·physical center separation s:
    # T=κ(Ushadow−Rmoon), outer=κ(Ushadow+Rmoon).
    # It is NOT a historically demonstrated correspondence.
    return F(c.outer_limit+c.total_limit,c.outer_limit-c.total_limit)

def as_minutes(f):
    return float(1440*f)

def main():
    all_cal=[SONG_JIYUAN,JIN_DAMING,SONG_TONGTIAN,YUAN_GENGWU]
    for c in all_cal:
        assert c.outer_limit-c.total_limit==10*c.tenth_divisor,(c.name,"10-step invariant failed")
        t,u,q=normalized(c)
        assert u-t==10*q
        print(c.name,"D",c.daylaw,"T/U/q",c.total_limit,c.outer_limit,c.tenth_divisor,
              "T/D",float(t),"U/D",float(u),"q/D",float(q),
              "mid/D",float(midpoint(c)),"halfwidth/D",float(halfwidth(c)),
              "naive_shadow_to_moon_radius",str(naive_shadow_ratio(c)))
    assert (SONG_JIYUAN.outer_limit,SONG_JIYUAN.total_limit,SONG_JIYUAN.tenth_divisor)!=(JIN_DAMING.outer_limit,JIN_DAMING.total_limit,JIN_DAMING.tenth_divisor)
    # Yuan and Jin here share identical three limits AND the daylaw.
    assert normalized(JIN_DAMING)==normalized(YUAN_GENGWU)
    # But this is one shared numerical module, not two independent astronomical witnesses.
    t_s,u_s,_=normalized(SONG_JIYUAN)
    t_j,u_j,_=normalized(JIN_DAMING)
    t_t,u_t,_=normalized(SONG_TONGTIAN)
    dt_sj=t_j-t_s
    du_sj=u_j-u_s
    dt_st=t_t-t_s
    du_st=u_t-u_s
    assert dt_sj<0<du_sj  # DIFFERENT SIGNS: historical change not pure co-translation.
    assert abs(u_t-u_s)<F(1,1000)
    assert abs(t_t-t_j)<F(1,10000)
    print("Song Jiyuan -> Jin Daming, delta T minutes",as_minutes(dt_sj),
          "delta U minutes",as_minutes(du_sj))
    print("Song Jiyuan -> Song Tongtian, delta T minutes",as_minutes(dt_st),
          "delta U minutes",as_minutes(du_st))
    # Pure change of units would preserve T/D, U/D, q/D. It does not.
    assert (t_s,u_s)!=(t_j,u_j)
    assert naive_shadow_ratio(SONG_JIYUAN)==F(23,11)
    assert naive_shadow_ratio(JIN_DAMING)==F(2)
    assert naive_shadow_ratio(SONG_TONGTIAN)==F(151,73)
    # The naive ratios are conditional outputs, not real measurements.
    # 130L delta=70 is post-hoc mathematics, NEVER evidence of a Jin historical variant.
    delta_in_day=F(70,JIN_DAMING.daylaw)
    print("130L hypothetical delta=70 in day fractions/minutes",float(delta_in_day),as_minutes(delta_in_day))
    print("PASS: exact Fraction ten-step structure; unit-only and same-shift historical counterexamples")
    print("HISTORY: Jin early exemplar, Yuan original target folio and transmission attribution UNKNOWN")
if __name__=="__main__":
    main()
