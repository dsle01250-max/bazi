#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P166 太乙百六：G太玄混合六数与T五行生成六数，四计数共8模型。
E1 数学/输入合同；源文案例为公开训练E2，720条合法日时为合成非E3。
Run: python3 实验/历推P166_双数生成器四计数八模型鉴别_chatgpt.py
"""
from collections import Counter
import json
import unittest

STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
# 60甲子顺序中每两个干支为一对，共30对；顺序映射纳音元素。
NAYIN_PAIR_ELEMENTS='金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
FIVE={'水':7,'火':9,'木':11,'金':13,'土':15}
G_STEM=dict(zip(STEMS,[9,8,7,6,5,9,8,7,6,5]))
G_BRANCH=dict(zip(BRANCHES,[9,8,7,6,5,4,9,8,7,6,5,4]))
T_STEM=dict(zip(STEMS,[11,11,9,9,15,15,13,13,7,7]))
T_BRANCH=dict(zip(BRANCHES,[7,15,11,11,15,9,9,15,13,13,15,7]))
GENS=('G_TAIXUAN_MIXED','T_FIVE_ELEMENTS')
RULES=('FE','FI','RE','RI')

def name(i):
    if not isinstance(i,int) or not 0<=i<60:raise ValueError("invalid Jiazi index")
    return STEMS[i%10]+BRANCHES[i%12]

def nayin(p):
    if not isinstance(p,int) or not 0<=p<60:raise ValueError("invalid Jiazi index")
    return FIVE[NAYIN_PAIR_ELEMENTS[p//2]]

def hour_pillar(d,b):
    if not isinstance(d,int) or not 0<=d<60 or not isinstance(b,int) or not 0<=b<12:
        raise ValueError("invalid day/hour branch")
    stem=(2*(d%5)+b)%10  # 日上起时（五鼠遁）；只生成合法时柱
    choices=[i for i in range(60) if i%10==stem and i%12==b]
    assert len(choices)==1
    return choices[0]

def part(p,g):
    s,b=STEMS[p%10],BRANCHES[p%12]
    if g==GENS[0]:return G_STEM[s]+G_BRANCH[b]+nayin(p)
    if g==GENS[1]:return T_STEM[s]+T_BRANCH[b]+nayin(p)
    raise ValueError("generator must be explicit")

def residue(day,hour,gen):
    return (part(day,gen)+part(hour,gen)+55)%60

def shifted(day,n,rule):
    if not isinstance(n,int) or not 1<=n<=60:raise ValueError("n=0 requires explicit historical remainder policy")
    shifts={'FE':n,'FI':n-1,'RE':-n,'RI':-n+1}
    if rule not in shifts:raise ValueError("rule must be explicit")
    return (day+shifts[rule])%60

def all8(day,hour):
    return {g+'/'+r:name(shifted(day,residue(day,hour,g),r))
            for g in GENS for r in RULES}

def domain():
    pairs=[]; offsets=Counter()
    for d in range(60):
        for b in range(12):
            h=hour_pillar(d,b)
            g_sum=part(d,GENS[0])+part(h,GENS[0])
            t_sum=part(d,GENS[1])+part(h,GENS[1])
            offsets[t_sum-g_sum]+=1
            pairs.append({'day':name(d),'hour':name(h),
              'G_remainder_mod60':(g_sum+55)%60,'T_remainder_mod60':(t_sum+55)%60})
    g_even=sum(x['G_remainder_mod60']%2==0 for x in pairs)
    t_even=sum(x['T_remainder_mod60']%2==0 for x in pairs)
    coincident=[(x['day'],x['hour']) for x in pairs
      if x['G_remainder_mod60']==x['T_remainder_mod60']]
    return {'total':len(pairs),'different':len(pairs)-len(coincident),
      'same':len(coincident),'coincident_pairs':coincident,
      'G_even':g_even,'G_odd':len(pairs)-g_even,
      'T_even':t_even,'T_odd':len(pairs)-t_even,
      'G_zero_remainders':sum(x['G_remainder_mod60']==0 for x in pairs),
      'T_zero_remainders':sum(x['T_remainder_mod60']==0 for x in pairs),
      'raw_delta_min':min(offsets),'raw_delta_max':max(offsets),
      'raw_delta_distribution':dict(sorted(offsets.items()))}

class TestInputAndCounter(unittest.TestCase):
    def test_nayin_anchors(self):
        self.assertEqual(len(NAYIN_PAIR_ELEMENTS),30)
        self.assertEqual([nayin(p) for p in (0,2,7,26)],[13,9,15,11])
    def test_valid_hours(self):
        self.assertEqual(name(hour_pillar(7,2)),'庚寅')
        self.assertEqual(name(hour_pillar(0,2)),'丙寅')
    def test_public_G(self):
        self.assertEqual((part(7,GENS[0]),part(26,GENS[0])),(30,26))
        self.assertEqual(residue(7,26,GENS[0]),51)
        self.assertEqual(residue(7,26,GENS[1]),13)
        self.assertEqual([k for k,v in all8(7,26).items() if v=='壬戌'],['G_TAIXUAN_MIXED/FE'])
    def test_public_T(self):
        self.assertEqual((part(0,GENS[1]),part(2,GENS[1])),(31,29))
        self.assertEqual(residue(0,2,GENS[1]),55)
        self.assertEqual(residue(0,2,GENS[0]),49)
        self.assertEqual([k for k,v in all8(0,2).items() if v=='庚午'],['T_FIVE_ELEMENTS/RI'])
    def test_720(self):
        z=domain()
        self.assertEqual((z['total'],z['same'],z['different']),(720,1,719))
        self.assertEqual(z['coincident_pairs'],[('甲子','甲子')])
        self.assertEqual((z['raw_delta_min'],z['raw_delta_max']),(0,33))
        self.assertEqual(sum(z['raw_delta_distribution'].values()),720)
        self.assertEqual((z['G_even'],z['G_odd'],z['T_even'],z['T_odd']),(360,360,0,720))
        self.assertEqual((z['G_zero_remainders'],z['T_zero_remainders']),(0,0))
    def test_zero_policy(self):
        with self.assertRaises(ValueError):shifted(0,0,'RI')

if __name__=='__main__':
    print(json.dumps(domain(),ensure_ascii=False,sort_keys=True))
    unittest.main(verbosity=2)
