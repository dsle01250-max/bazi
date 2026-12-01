#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P168 太乙百六：八模型可识别域、同输出假阳性与受炁下游合化门禁。
E1全域合成；两条公开命例仅E2录文。绝不当古真人E3。
Run: python3 实验/历推P168_受炁到大小限整链_ChatGPT_Web.py
"""
from collections import Counter
import json
import unittest

STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
NAYIN='金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
FIVE={'水':7,'火':9,'木':11,'金':13,'土':15}
G_STEM=(9,8,7,6,5,9,8,7,6,5)
G_BRANCH=(9,8,7,6,5,4,9,8,7,6,5,4)
T_STEM=(11,11,9,9,15,15,13,13,7,7)
T_BRANCH=(7,15,11,11,15,9,9,15,13,13,15,7)
RULES=('FE','FI','RE','RI')
COMBINE={'甲':'土','己':'土','乙':'金','庚':'金','丙':'水','辛':'水',
         '丁':'木','壬':'木','戊':'火','癸':'火'}
FIRST_YEAR={'水':1,'火':2,'木':3,'金':4,'土':5}
LONGSHENG={'水':'申','火':'寅','木':'亥','金':'巳','土':'午'}
# G 卷698 p38〈陽九限/百六限〉先例：每十年一宮；
# p39〈起大限小限式〉電子文誤差候選：壬化水、亥宮起三年、每宮三年。
G_EXAMPLE_VERBATIM={'label_element':'水','start_branch':'亥',
                     'first_year':3,'move_each_palace':3}
GENERAL_TEN_YEAR_STEP=10

def pillar_name(p):
    if not 0<=p<60: raise ValueError("sexagenary index")
    return STEMS[p%10]+BRANCHES[p%12]

def pillar_index(name):
    found=[p for p in range(60) if pillar_name(p)==name]
    if len(found)!=1:raise ValueError("not a valid sexagenary pillar")
    return found[0]

def hour_pillar(day,hour_branch):
    if not 0<=day<60 or not 0<=hour_branch<12:raise ValueError("day/hour")
    s=(2*(day%5)+hour_branch)%10
    found=[p for p in range(60) if p%10==s and p%12==hour_branch]
    assert len(found)==1
    return found[0]

def element_sum(p,scheme):
    if scheme=='G': stem,branch=G_STEM,G_BRANCH
    elif scheme=='T':stem,branch=T_STEM,T_BRANCH
    else: raise ValueError("scheme")
    return stem[p%10]+branch[p%12]+FIVE[NAYIN[p//2]]

def remainder(day,hour,scheme):
    r=(element_sum(day,scheme)+element_sum(hour,scheme)+55)%60
    if r==0:raise ValueError("remainder zero needs independently attested policy")
    return r

def shift(day,n,rule):
    if rule not in RULES:raise ValueError("rule")
    if not 1<=n<=60:raise ValueError("n")
    delta={'FE':n,'FI':n-1,'RE':-n,'RI':-n+1}[rule]
    return (day+delta)%60

def outputs(day,hour):
    return {f'{scheme}_{rule}':pillar_name(shift(day,remainder(day,hour,scheme),rule))
            for scheme in ('G','T') for rule in RULES}

def all_720():
    histogram=Counter(); final_collisions=[]; same_remainders=[]
    for day in range(60):
        for branch in range(12):
            hour=hour_pillar(day,branch)
            r_g,r_t=remainder(day,hour,'G'),remainder(day,hour,'T')
            names=outputs(day,hour)
            histogram[len(set(names.values()))]+=1
            if r_g==r_t:same_remainders.append((pillar_name(day),pillar_name(hour)))
            if names['G_FE']==names['T_RI']:
                final_collisions.append(dict(day=pillar_name(day),hour=pillar_name(hour),
                                             g_remainder=r_g,t_remainder=r_t,
                                             output=names['G_FE']))
    return {
       'total':720,
       'distinct_output_histogram':dict(sorted(histogram.items())),
       'all_8_distinct':histogram[8],
       'same_G_T_remainders':same_remainders,
       'G_FE_equals_T_RI':len(final_collisions),
       'G_FE_T_RI_collisions':final_collisions,
       'pre_registered_synthetic_candidate':{
          'birth_day':'乙丑','birth_hour':'丙子',
          'outputs':outputs(pillar_index('乙丑'),pillar_index('丙子'))
       }
    }

def birth_month_pillar_for_jia_year(month_branch):
    """五虎遁：甲/己年寅月丙寅。仅用于验证两版辛未月形式合法，不断年代表真伪。"""
    n=(month_branch-2)%12
    return STEMS[(2+n)%10]+BRANCHES[month_branch]

def g_ganzhi_limit_check():
    stem='壬'
    element=COMBINE[stem]
    return {'stem':stem,'derived_element':element,
            'derived_first_year':FIRST_YEAR[element],
            'derived_longsheng':LONGSHENG[element],
            'G_recorded_label_element':G_EXAMPLE_VERBATIM['label_element'],
            'G_recorded_first_year':G_EXAMPLE_VERBATIM['first_year'],
            'G_recorded_start_branch':G_EXAMPLE_VERBATIM['start_branch'],
            'G_example_step':G_EXAMPLE_VERBATIM['move_each_palace'],
            'G_same_juan_general_step':GENERAL_TEN_YEAR_STEP,
            'label_conflicts':element!=G_EXAMPLE_VERBATIM['label_element'],
            'palace_compatible':LONGSHENG[element]==G_EXAMPLE_VERBATIM['start_branch'],
            'first_year_compatible':FIRST_YEAR[element]==G_EXAMPLE_VERBATIM['first_year'],
            'step_conflicts':GENERAL_TEN_YEAR_STEP!=G_EXAMPLE_VERBATIM['move_each_palace']}


# P168 strong typed conditional limit mapping (public T teaching case, not E3).
def limit_positions(received_stem, age, major_step=10, minor_anchor="DWELL_PHASE"):
    if received_stem not in COMBINE or not isinstance(age,int) or age < 1:
        raise ValueError("stem/one-based age")
    if not isinstance(major_step,int) or major_step < 1:raise ValueError("step")
    elem=COMBINE[received_stem]
    s=FIRST_YEAR[elem]
    z=BRANCHES.index(LONGSHENG[elem])
    nmajor=0 if age<=s else 1+(age-s-1)//major_step
    within=age if age<=s else 1+(age-s-1)%major_step
    if minor_anchor=="DWELL_PHASE":
        nminor=age-s
    elif minor_anchor=="BIRTH_YEAR":
        nminor=age-1
    else:raise ValueError("explicit minor anchor")
    return dict(element=elem,start=BRANCHES[z],first_years=s,
      major=BRANCHES[(z+nmajor)%12],within=within,major_moves=nmajor,
      minor=BRANCHES[(z-nminor)%12],minor_moves=nminor)

class Checks(unittest.TestCase):
    def test_P168_T_age30_full_chain(self):
        x=limit_positions("庚",30,10)
        self.assertEqual(tuple(x[k] for k in ("element","start","first_years","major","within","minor")),("金","巳",4,"申",6,"卯"))
    def test_P168_step_uniqueness(self):
        lengths=[n for n in range(1,61) if (lambda x:(x["major"],x["within"])==("申",6))(limit_positions("庚",30,n))]
        self.assertEqual(lengths,[10])
    def test_P168_step3_negative(self):
        x=limit_positions("庚",30,3)
        self.assertEqual((x["major"],x["within"]),("寅",2))
    def test_P168_minor_birth_anchor_negative(self):
        self.assertEqual(limit_positions("庚",30,10,"BIRTH_YEAR")["minor"],"子")
    def test_P168_G_hypothetical_not_attested(self):
        x=limit_positions("壬",30,10)
        self.assertEqual((x["element"],x["start"],x["major"],x["within"],x["minor"]),("木","亥","寅",7,"申"))
        y=limit_positions("壬",30,3)
        self.assertEqual((y["major"],y["within"]),("申",3))

    def test_public_anchor_not_blind(self):
        self.assertEqual(outputs(pillar_index('辛未'),pillar_index('庚寅'))['G_FE'],'壬戌')
        self.assertEqual(outputs(pillar_index('甲子'),pillar_index('丙寅'))['T_RI'],'庚午')
    def test_collisions_and_8way(self):
        d=all_720()
        self.assertEqual(d['distinct_output_histogram'],{4:12,6:22,7:68,8:618})
        self.assertEqual(d['G_FE_equals_T_RI'],11)
        self.assertEqual(d['same_G_T_remainders'],[('甲子','甲子')])
    def test_known_synthetic_prediction(self):
        out=all_720()['pre_registered_synthetic_candidate']['outputs']
        self.assertEqual(out,{'G_FE':'壬子','G_FI':'辛亥','G_RE':'戊寅','G_RI':'己卯',
                              'T_FE':'壬戌','T_FI':'辛酉','T_RE':'戊辰','T_RI':'己巳'})
    def test_downstream_counterexample(self):
        p=g_ganzhi_limit_check()
        self.assertTrue(p['label_conflicts'] and p['step_conflicts'])
        self.assertTrue(p['palace_compatible'] and p['first_year_compatible'])
    def test_calendar_wrapper_negative_control(self):
        self.assertEqual(birth_month_pillar_for_jia_year(7),'辛未')
        self.assertEqual((pillar_index('甲子'),pillar_index('甲戌')),(0,10))
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):pillar_index('甲丑')
        with self.assertRaises(ValueError):shift(0,0,'RI')

if __name__=='__main__':
    print(json.dumps({'domain':all_720(),'downstream':g_ganzhi_limit_check()},
                     ensure_ascii=False,sort_keys=True))
    unittest.main(verbosity=2)
