#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推118L：金史22/庚午元历版本依赖门禁。
资料层：东里书斋《金史》22校勘记与《元史》57数字转录。
测试不是原刻叶的目读，也不证明金代实际算官原行此算法。
"""
from dataclasses import dataclass
from fractions import Fraction as F

@dataclass(frozen=True)
class Note:
    key: str
    original: str
    edited: str
    basis: str
    impact: str   # LABEL, VARIABLE_NAME, TABLE_REPAIR, DOWNSTREAM_INDEX

NOTES = (
    Note("jin_eclipse_limit","月蝕既一千七百","月蝕既限一千七百","庚午歷","LABEL"),
    Note("jin_entry_section","求交朔望加時入交","求定朔望加時入交","宋紀元歷","VARIABLE_NAME"),
    Note("jin_entry_result","為之日（且原脫定字）","為入交定日","文義及庚午歷","VARIABLE_NAME"),
    Note("jin_moon_day22","朒二千一百四十（三十九衍字）","朒二千一百四十","表內遞推及庚午歷","TABLE_REPAIR"),
    Note("jin_moon_denominator_1","如定朔入轉","如定望入轉","庚午歷","DOWNSTREAM_INDEX"),
    Note("jin_moon_denominator_2","如定朔入轉","如定望入轉","庚午歷","DOWNSTREAM_INDEX"),
)
JIN_NODE = F(1423199368,10000)
YUAN_NODE = F(142319930620,1000000)
D=F(5230); Y=F(1910224); L=F(154445); BASE=F(88639656)

def calc_1183():
    t=(BASE+3)*Y
    m0=t-t%L
    z=m0+6*L+L/2
    season=(z-t)//(Y/24)
    assert season==11
    age=(z-t)%(Y/24)
    n=age//D; rem=age%D
    assert n==6
    sun=F(276)-sum((F("16.7852")+i*F("0.19") for i in range(n)),F(0))
    sun-=(F("16.7852")+n*F("0.19"))*rem/D
    turn=F(1441106066,10000)
    assert (z%turn)//D+1==22
    moonx=z%turn%D
    moon=F(2140)-F(86)*moonx/D
    d=z%JIN_NODE+sun+F(10,127)*moon
    return z,sun,moon,d

def test():
    assert [x.impact for x in NOTES].count("DOWNSTREAM_INDEX")==2
    assert sum("庚午" in n.basis for n in NOTES)==5
    assert sum("宋紀元" in n.basis for n in NOTES)==1
    # 月食既限的校记只补“限”，并非从别书移入1700数值。
    assert "一千七百" in NOTES[0].original and "一千七百" in NOTES[0].edited
    # 第22日2140有同表递推约束：第21日2124+（初益27-末损11）；第23日2054=2140-86。
    assert 2124+27-11 == 2140 == 2054+86
    assert F(5100)==3*F(1700)
    assert F(1700)==5*F(340)
    assert F(5100)==15*F(340)
    z,sun,moon,d=calc_1183()
    assert abs(d-F("1859.57801085269"))<F(1,10**8)
    assert d-F(1700)>F(159)
    assert d<D  # 初日交后，非交中对称镜像
    # 独立宋纪元历卷80：交率324/交数4127，与金10/127同型但不完全相同
    song_factor=F(324,4127)
    jin_factor=F(10,127)
    assert song_factor != jin_factor
    d_song_candidate = z%JIN_NODE+sun+song_factor*moon
    assert d_song_candidate > F(1700)
    assert F(0) < d-d_song_candidate < F(1)
    # 两期交终数有差；不可拿元周期直接替换金参数，还沿用金积年。
    assert JIN_NODE-YUAN_NODE==F(618,100000)
    same_epoch_jin=z%JIN_NODE
    illegitimate_hybrid=z%YUAN_NODE
    assert abs(illegitimate_hybrid-same_epoch_jin)>F(10000)
    # 校勘记“定朔→定望”影响持续时间分母，不进入 d 的公式。
    assert all(n.impact=="DOWNSTREAM_INDEX" for n in NOTES[4:])
    # 不经原叶的版本判定仍不可升级。
    early_leaf_read=False
    jin_1183_original_used=False
    assert not (early_leaf_read and jin_1183_original_used)
    print("PASS: textual edits provenance/type + internal row controls")
    print("1183 cross",float(d), "excess over 1700",float(d-1700))
    print("Song 324/4127 substitute for Jin moon coefficient:",float(d_song_candidate),
          "distance from Jin result:",float(d-d_song_candidate))
    print("Jin/Yuan node-period difference",float(JIN_NODE-YUAN_NODE))
    print("hybrid using Jin epoch with Yuan node (INVALID):",float(illegitimate_hybrid))
    print("Original Jin operational program: UNKNOWN (not resolved by editorial collation)")

if __name__=="__main__":
    test()
