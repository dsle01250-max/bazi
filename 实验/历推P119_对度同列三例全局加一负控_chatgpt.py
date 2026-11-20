#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P119: 二级授时过宫图同列投影的新增文本负控，非实人E3。
Sources: 《星學大成》卷03/06, 《古今圖書集成》藝術典567,
https://lhttjdr.github.io/calendar/docs/folk/qizheng (P113 120格二级转录)
No original 360-glyph check. The source table is not itself titled 量天尺.
"""
import unittest, json
ROWS = {
 '子':[('危',i) for i in range(11,0,-1)]+[('虚',i) for i in range(9,0,-1)]+[('女',i) for i in range(11,1,-1)],
 '丑':[('女',1),('女',0)]+[('牛',i) for i in range(6,-1,-1)]+[('斗',i) for i in range(23,2,-1)],
 '午':[('张',i) for i in range(14,0,-1)]+[('星',i) for i in range(6,0,-1)]+[('柳',i) for i in range(13,3,-1)],
}
CASES = [('子',('虚',6),'午',('星',5),'first_P112'),
         ('子',('女',3),'午',('柳',4),'second_P112'),
         ('丑',('斗',19),'午',('张',1),'new_P118_holdout')]
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
def locate(house, degree):
    if house not in ROWS: raise NotImplementedError('untranscribed house')
    cols=[i for i,entry in enumerate(ROWS[house],1) if entry==degree]
    if len(cols)!=1: raise ValueError('missing/ambiguous degree')
    return cols[0]
def project(house, degree, target_house, shift=0):
    c=locate(house,degree)+shift
    if target_house not in ROWS: raise NotImplementedError('untranscribed house')
    if c<1 or c>30: raise ValueError('column outside 1..30')
    return (c, ROWS[target_house][c-1])
def reverse_hour(solar,ming):
    if solar not in BRANCHES or ming not in BRANCHES: raise ValueError('unknown house')
    return BRANCHES[(BRANCHES.index(solar)+3-BRANCHES.index(ming))%12]
def audit():
    data=[]
    for s,sd,m,md,label in CASES:
        c0,p0=project(s,sd,m); c1,p1=project(s,sd,m,1)
        data.append({'case':label,'source_column':locate(s,sd),
                     'same_column_prediction':p0,'same_column_match':p0==md,
                     'plus_one_prediction':p1,'plus_one_match':p1==md})
    return {'checks':data,'same_column_matches':sum(x['same_column_match'] for x in data),
            'uniform_plus_one_matches':sum(x['plus_one_match'] for x in data),
            'new_case_exact':data[2]['same_column_match'],
            'new_case_birth_hour_attested':False,'hour_if_P112_is_assumed':reverse_hour('丑','午'),
            'confirmed_180_degree_operator':False,
            'source_table_is_original_glyph_verified':False,
            'source_table_historically_named_liangtianchi':False,
            'P117_complete_same_version_holdout':False,
            'historical_birth_chart_E3':'OPEN','remote_CI':'NOT_RUN'}
class Tests(unittest.TestCase):
    def test_lengths(self):self.assertEqual([len(ROWS[k]) for k in ('子','丑','午')],[30,30,30])
    def test_zi_xu_col(self):self.assertEqual(locate('子',('虚',6)),15)
    def test_wu_xu_same(self):self.assertEqual(project('子',('虚',6),'午')[1],('星',6))
    def test_wu_xu_plusone(self):self.assertEqual(project('子',('虚',6),'午',1)[1],('星',5))
    def test_zi_nu_col(self):self.assertEqual(locate('子',('女',3)),29)
    def test_wu_nu_same(self):self.assertEqual(project('子',('女',3),'午')[1],('柳',5))
    def test_wu_nu_plusone(self):self.assertEqual(project('子',('女',3),'午',1)[1],('柳',4))
    def test_chou_dou19_col(self):self.assertEqual(locate('丑',('斗',19)),14)
    def test_wu_zhang1_col(self):self.assertEqual(locate('午',('张',1)),14)
    def test_new_case_exact(self):self.assertEqual(project('丑',('斗',19),'午')[1],('张',1))
    def test_new_case_plusone_fails(self):self.assertEqual(project('丑',('斗',19),'午',1)[1],('星',6))
    def test_same_matches(self):self.assertEqual(audit()['same_column_matches'],1)
    def test_plus_one_matches(self):self.assertEqual(audit()['uniform_plus_one_matches'],2)
    def test_reverse_conditional(self):self.assertEqual(reverse_hour('丑','午'),'戌')
    def test_hour_not_historic(self):self.assertFalse(audit()['new_case_birth_hour_attested'])
    def test_not_full_holdout(self):self.assertFalse(audit()['P117_complete_same_version_holdout'])
    def test_not_180(self):self.assertFalse(audit()['confirmed_180_degree_operator'])
    def test_not_original(self):self.assertFalse(audit()['source_table_is_original_glyph_verified'])
    def test_no_e3(self):self.assertEqual(audit()['historical_birth_chart_E3'],'OPEN')
    def test_no_ci(self):self.assertEqual(audit()['remote_CI'],'NOT_RUN')
    def test_unknown_house(self):
        with self.assertRaises(NotImplementedError):project('亥',('星',4),'午')
    def test_bad_degree(self):
        with self.assertRaises(ValueError):locate('丑',('危',4))
    def test_shift_outside(self):
        with self.assertRaises(ValueError):project('子',('女',3),'午',2)
    def test_bad_branch(self):
        with self.assertRaises(ValueError):reverse_hour('丑','?')
    def test_json(self):self.assertTrue(json.loads(json.dumps(audit(),ensure_ascii=False))['new_case_exact'])
if __name__ == '__main__':
    import sys
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=1)
    else: print(json.dumps(audit(),ensure_ascii=False,indent=2))
