#!/usr/bin/env python3
# coding: utf-8
"""P169 E1 conditional: 60-received qi -> major/minor -> 64 gua -> 6 lines -> month.
T public teaching example only; 1923 print OCR is not independently authenticated.
Run: python3 实验/历推P169_60与64双余数_动爻分型_古例文本回归_chatgpt.py
"""
import unittest
STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
NAYIN='金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水'
FIVE={'水':7,'火':9,'木':11,'金':13,'土':15}
STEM_T=[11,11,9,9,15,15,13,13,7,7]
BRANCH_T=[7,15,11,11,15,9,9,15,13,13,15,7]
HEXES='乾 坤 屯 蒙 需 訟 師 比 小畜 履 泰 否 同人 大有 謙 豫 隨 蠱 臨 觀 噬嗑 賁 剝 復 無妄 大畜 頤 大過 坎 離 咸 恆 遯 大壯 晉 明夷 家人 睽 蹇 解 損 益 夬 姤 萃 升 困 井 革 鼎 震 艮 漸 歸妹 豐 旅 巽 兌 渙 節 中孚 小過 既濟 未濟'.split()
assert len(HEXES)==64

def pillar_idx(p):
    matches=[i for i in range(60) if STEMS[i%10]+BRANCHES[i%12]==p]
    if len(matches)!=1:raise ValueError(p)
    return matches[0]

def sexagenary(i):return STEMS[i%10]+BRANCHES[i%12]
def t_value(p):
    i=pillar_idx(p)
    return STEM_T[i%10]+BRANCH_T[i%12]+FIVE[NAYIN[i//2]]

def hexa_number(n):
    r=n%64
    if r==0:raise ValueError('historical 0->64 remainder convention unverified')
    return r

def major_minor(age,minor_anchor=4,step=10):
    if age<1 or step<1:raise ValueError('one-based ages')
    i=5  # 巳 branch
    move=0 if age<=4 else 1+(age-5)//step
    within=age if age<=4 else 1+(age-5)%step
    return (BRANCHES[(i+move)%12],within,BRANCHES[(i-(age-minor_anchor))%12])

def month_pillar_for_jia_year(month_branch):
    # 甲己寅月丙寅，五虎遁
    n=(BRANCHES.index(month_branch)-2)%12
    return STEMS[(2+n)%10]+month_branch

def annual_palace_line(branch):
    b=BRANCHES.index(branch)
    if b%2:raise ValueError('yin palace needs separate policy')
    return 1+b//2

def natal_qian_line(age):
    if not 1<=age<=54:raise ValueError('model restricted to first 54 yang-line years')
    return (age-1)//9+1,(age-1)%9+1

def proof():
    p=['甲戌','辛未','甲子','丙寅']
    vals=[t_value(x) for x in p]
    received_n=(vals[2]+vals[3]+55)%60
    received=sexagenary(pillar_idx(p[2])-received_n+1)
    natal=hexa_number(sum(vals)+55)
    annual=hexa_number(natal+30)
    months=[{'month':m,'hex_number':hexa_number(annual+2+m),
             'name':HEXES[hexa_number(annual+2+m)-1]} for m in range(1,13)]
    return dict(four_pillars=p,values=vals,day_hour_n=received_n,
                received=received,four_sum_plus55=sum(vals)+55,
                natal_num=natal,natal_hex=HEXES[natal-1],
                annual_age=30,annual_num=annual,annual_hex=HEXES[annual-1],
                age20=major_minor(20),age30=major_minor(30),
                age31=major_minor(31),annual_palace_line=annual_palace_line('申'),
                natal_age30_line=natal_qian_line(30),natal_age54_line=natal_qian_line(54),
                transformed_hex_at_age55='姤',monthly=months)

class Checks(unittest.TestCase):
    def test_01_values(self):
        self.assertEqual(proof()['values'],[35,43,31,29])
    def test_02_month_validity(self):
        self.assertEqual(month_pillar_for_jia_year('未'),'辛未')
    def test_03_received(self):
        self.assertEqual((proof()['day_hour_n'],proof()['received']),(55,'庚午'))
    def test_04_193_qian(self):
        self.assertEqual((proof()['four_sum_plus55'],proof()['natal_num'],proof()['natal_hex']),(193,1,'乾'))
    def test_05_age30_xian(self):
        self.assertEqual((proof()['annual_num'],proof()['annual_hex']),(31,'咸'))
    def test_06_month1_2(self):
        self.assertEqual([(m['hex_number'],m['name']) for m in proof()['monthly'][:2]],[(34,'大壯'),(35,'晉')])
    def test_07_ages20_30_31(self):
        self.assertEqual((proof()['age20'],proof()['age30'],proof()['age31']),
                         (('未',6,'丑'),('申',6,'卯'),('申',7,'寅')))
    def test_08_yao_separate_domains(self):
        self.assertEqual((proof()['annual_palace_line'],proof()['natal_age30_line']),(5,(4,3)))
    def test_09_age54_boundary(self):
        self.assertEqual((proof()['natal_age54_line'],HEXES[43]),((6,9),'姤'))
    def test_10_age20_conflict(self):
        self.assertNotEqual(proof()['age20'][:2],('申',6))
    def test_11_no_implicit_zero(self):
        with self.assertRaises(ValueError):hexa_number(64)
    def test_12_month_index(self):
        self.assertEqual([x['hex_number'] for x in proof()['monthly']],list(range(34,46)))
if __name__=='__main__':
    import json
    print(json.dumps(proof(),ensure_ascii=False,sort_keys=True))
    unittest.main(verbosity=2)
