#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P165: 太乙百六受炁日四计数辨识 / 刻位分层的有限域实验
证据性质：E1 形式代数 + 两个已公开 E2 教学例；不是古真人盲测E3。
运行：python3 实验/历推P165_百六四规则判别与刻位强类型_ChatGPT_Web.py
"""
from dataclasses import dataclass
from enum import Enum
import unittest

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"

class Rule(Enum):
    FORWARD_EXCLUSIVE="forward_exclusive"
    FORWARD_INCLUSIVE="forward_inclusive"
    REVERSE_EXCLUSIVE="reverse_exclusive"
    REVERSE_INCLUSIVE="reverse_inclusive"

class Quarter(Enum):
    ORIGINAL="original"
    UPPER="upper"
    LOWER="lower"

def sexagenary_name(j:int)->str:
    if not isinstance(j,int) or not 0<=j<60:
        raise ValueError("干支序号必须为0..59（甲子为0）")
    return STEMS[j%10]+BRANCHES[j%12]

def branch_index(s:str)->int:
    if s not in BRANCHES: raise ValueError("非法地支")
    return BRANCHES.index(s)

def move(j:int,n:int,rule:Rule)->int:
    if not isinstance(rule,Rule): raise TypeError("必须显式指定计数规则")
    if not isinstance(j,int) or not 0<=j<60: raise ValueError("非法出生日序号")
    if not isinstance(n,int) or not 1<=n<=60:
        raise ValueError("余数须预先明确映射到1..60；0余数政策不许静默猜测")
    offset={Rule.FORWARD_EXCLUSIVE:n,Rule.FORWARD_INCLUSIVE:n-1,
            Rule.REVERSE_EXCLUSIVE:-n,Rule.REVERSE_INCLUSIVE:-n+1}[rule]
    return (j+offset)%60

def four_outputs(j:int,n:int)->dict:
    return {r.value:sexagenary_name(move(j,n,r)) for r in Rule}

@dataclass(frozen=True)
class ThreeCounts:
    heaven:int
    earth:int
    human:int

@dataclass(frozen=True)
class PublicExampleState:
    counts:ThreeCounts
    heaven_ming:int   # G698样例的「命宫在天盘」支序
    earth_shen:int    # G698样例的「顺/逆身宫在地盘」支序
    shen_direction:str # 顺/逆
    example_specific:bool=True

def apply_quarter(state:PublicExampleState,q:Quarter)->PublicExampleState:
    """只拟合G698印出的三个具体层级位移；不能推广为真实ASC连续运动。
    上/下刻只改宫位，绝不修改天/地/人数或受炁干支日。
    """
    if not isinstance(q,Quarter): raise TypeError("刻位枚举值必须显式")
    if not state.example_specific: raise ValueError("无普适刻位历史算法证明")
    if state.shen_direction not in ("顺","逆"): raise ValueError("身宫方向必须显式")
    step={Quarter.ORIGINAL:0,Quarter.UPPER:-1,Quarter.LOWER:1}[q]
    sign=1 if state.shen_direction=="顺" else -1
    return PublicExampleState(state.counts,
       (state.heaven_ming+2*step)%12,
       (state.earth_shen+sign*step)%12,
       state.shen_direction,state.example_specific)

def discriminate()->dict:
    distinct=colliding=0
    exceptions=set()
    fe_ri_equal=0
    for j in range(60):
        for n in range(1,61):
            outputs={move(j,n,r) for r in Rule}
            if len(outputs)==4:
                distinct+=1
            else:
                colliding+=1
                exceptions.add(n)
            fe_ri_equal += move(j,n,Rule.FORWARD_EXCLUSIVE)==move(j,n,Rule.REVERSE_INCLUSIVE)
            # 非同数比较: 余数补数的同构（历史上是否有变换仍待证）
            assert move(j,n,Rule.FORWARD_EXCLUSIVE)==move(j,61-n,Rule.REVERSE_INCLUSIVE)
    return dict(total=3600,all_distinct=distinct,with_pair_collision=colliding,
                exceptional_remainders=sorted(exceptions),fe_equals_ri_same_n=fe_ri_equal,
                complemented_equivalence=3600)

class Checks(unittest.TestCase):
    def test_training_g(self):
        self.assertEqual(four_outputs(7,51),{
          "forward_exclusive":"壬戌","forward_inclusive":"辛酉",
          "reverse_exclusive":"庚辰","reverse_inclusive":"辛巳"})
    def test_training_t(self):
        self.assertEqual(four_outputs(0,55),{
          "forward_exclusive":"己未","forward_inclusive":"戊午",
          "reverse_exclusive":"己巳","reverse_inclusive":"庚午"})
    def test_full_domain(self):
        self.assertEqual(discriminate(),dict(total=3600,all_distinct=3360,
         with_pair_collision=240,exceptional_remainders=[1,30,31,60],
         fe_equals_ri_same_n=0,complemented_equivalence=3600))
    def test_zero_remainder_requires_policy(self):
        with self.assertRaises(ValueError): move(7,0,Rule.REVERSE_INCLUSIVE)
    def test_rule_is_typed(self):
        with self.assertRaises(TypeError): move(7,51,"reverse")
    def test_quarter_separate_layers(self):
        counts=ThreeCounts(190,46,10) # 合成负控制，非某古盘原三数
        for direction in ("顺","逆"):
            s=PublicExampleState(counts,branch_index("午"),branch_index("寅"),direction)
            orig=apply_quarter(s,Quarter.ORIGINAL)
            upper=apply_quarter(s,Quarter.UPPER)
            lower=apply_quarter(s,Quarter.LOWER)
            for result in (orig,upper,lower):
                self.assertEqual(result.counts,counts)
                self.assertEqual(result.counts.heaven,190)
            self.assertEqual([BRANCHES[z.heaven_ming] for z in (orig,upper,lower)],
              ["午","辰","申"])
            self.assertEqual([BRANCHES[z.earth_shen] for z in (orig,upper,lower)],
              ["寅","丑","卯"] if direction=="顺" else ["寅","卯","丑"])
    def test_universal_quarter_forbidden(self):
        with self.assertRaises(ValueError):
            apply_quarter(PublicExampleState(ThreeCounts(1,2,3),6,2,"顺",False),Quarter.UPPER)

if __name__=="__main__":
    print("P165 E1 finite-domain discriminator:",discriminate())
    unittest.main(verbosity=2)
