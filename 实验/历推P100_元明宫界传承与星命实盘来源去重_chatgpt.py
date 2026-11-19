#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P100: source lineage and historical natal-degree evidence gates.
Yuan Shi 54 https://zh.wikisource.org/wiki/元史/卷054
Ming Shi 35 https://zh.wikisource.org/zh-hans/明史/卷35
Xingming Suyuan 4 https://zh.wikisource.org/wiki/星命溯源_(四庫全書本)/卷4
Wuxing Yujing 6 https://www.shidianguji.com/zh/book/NA06419/chapter/1m451g7myk4y2
Gujin Tushu Jicheng 575 https://www.shidianguji.com/zh/book/GJTS17/chapter/1lpxdgu5u73n7
CAS https://ihns.cas.cn/yjcg/xszz/zztj/202212/t20221207_6570741.html
A shared printed number is NOT independent observational verification.
The exploratory 960-1599 year window is not an inferred historical dating.
"""
from decimal import Decimal
from collections import Counter
import sys, json, unittest

# lodge / Yuan Shoushi value / MingShi value / classification
# No silent emendation of corrupt digital strings for 胃 and 尾.
BOUNDARIES = [
 ('危','12.6491','12.6491','EXACT'),
 ('奎','1.7363','1.7362','VARIANT'),
 ('胃','3.7456',None,'RAW_AMBIGUOUS'),
 ('毕','6.8805','6.8805','EXACT'),
 ('井','8.3494','8.3494','EXACT'),
 ('柳','3.8680','3.8680','EXACT'),
 ('张','15.2606','15.2606','EXACT'),
 ('轸','10.0797','10.0797','EXACT'),
 ('氐','1.1452','1.1452','EXACT'),
 ('尾','3.0115',None,'RAW_AMBIGUOUS'),
 ('斗','3.7685','3.7685','EXACT'),
 ('女','2.0638','2.0638','EXACT')]
RAW_MING = {'胃':'胃三七度七四五六','尾':'尾三度一一五'}
# case, textual witness, 60-year year, lunar month, day, hours, degree, career age
# The case ID is stable across literary witnesses: never count two as two births.
CASES = [
 ('XINMAO_BI13','星命溯源卷四','辛卯',10,15,('戌',),'毕十三度',26),
 ('XINMAO_BI13','图书集成卷575电子文','辛卯',10,15,('戌',),'毕十三度',16),
 ('YIYOU_WEI0','新刻五星玉镜卷六','乙酉',9,30,('辰',),'尾初',41),
 ('YIYOU_WEI0','星命溯源卷四','乙酉',9,30,('辰',),'尾初',41),
 ('WUCHEN_ZHANG7','星命溯源卷四','戊辰',1,None,('酉',),'张七度',None),
 ('YIMAO_WEI_UNKNOWN','星命溯源卷四','乙卯',9,14,('戌','亥'),None,None)]
E3_FIELDS = ('absolute_year','lunar_month','lunar_day','single_birth_hour',
 'birthplace','time_standard','same_epoch_solar_frame','unambiguous_natal_degree',
 'early_original_leaf','independent_chart','frozen_model')
STEMS='甲乙丙丁戊己庚辛壬癸'; BRANCHES='子丑寅卯辰巳午未申酉戌亥'
CYCLE=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]

def year_candidates(label, start=960, end=1599):
    if label not in CYCLE or start>end:
        raise ValueError('invalid year name or interval')
    return [year for year in range(start,end+1) if (year-1984)%60==CYCLE.index(label)]

def witness_merge(case_id):
    group=[r for r in CASES if r[0]==case_id]
    if not group: return {'status':'UNKNOWN_CASE'}
    tuples={(r[2],r[3],r[4],r[5],r[6]) for r in group}
    if len(tuples)!=1: return {'status':'NATAL_TUPLE_CONFLICT'}
    ages=sorted(set(r[7] for r in group if r[7] is not None))
    return {'status':'SAME_NATAL_EXAMPLE_WITH_AGE_VARIANT' if len(ages)>1 else 'SAME_NATAL_EXAMPLE',
            'witnesses':len(group),'distinct_birth_cases':1,'career_age_readings':ages,
            'not_independent_E3':True}

def e3_gate(case_id):
    group=[r for r in CASES if r[0]==case_id]
    if not group:return {'status':'UNKNOWN_CASE','missing':list(E3_FIELDS)}
    r=group[0]
    known={'lunar_month':r[3] is not None,'lunar_day':r[4] is not None,
           'single_birth_hour':len(r[5])==1,'unambiguous_natal_degree':r[6] is not None}
    missing=[k for k in E3_FIELDS if not known.get(k,False)]
    return {'status':'BLOCKED_E3','known_fields':len(E3_FIELDS)-len(missing),
            'missing':missing,'possible_years_960_1599':year_candidates(r[2]),
            'warning':'Do not fit an unknown absolute birth year using target natal degree'}

def report():
    categories=Counter(b[3] for b in BOUNDARIES)
    return {'table':{'yuan_ming_exact':categories['EXACT'],
          'one_digit_variant':categories['VARIANT'],
          'ambiguous_digital_transcription':categories['RAW_AMBIGUOUS'],
          'independent_1599_sky_measurements':0,
          'provenance':'Yuan Shoushi -> Ming Datong transmitted boundary family'},
        'cases':{cid:{'merge':witness_merge(cid),'gate':e3_gate(cid)}
                for cid in dict.fromkeys(r[0] for r in CASES)}}

class Tests(unittest.TestCase):
    def test_lodges(self):
        self.assertEqual(len(BOUNDARIES),12)
        self.assertEqual(len(set(b[0] for b in BOUNDARIES)),12)
    def test_nine_exact(self):
        self.assertEqual(sum(b[3]=='EXACT' for b in BOUNDARIES),9)
        self.assertTrue(all(Decimal(b[1])==Decimal(b[2]) for b in BOUNDARIES if b[3]=='EXACT'))
    def test_kuixiu(self):
        self.assertEqual(abs(Decimal(BOUNDARIES[1][1])-Decimal(BOUNDARIES[1][2])),Decimal('.0001'))
    def test_fails_closed_on_raw(self):
        self.assertTrue(all(next(b for b in BOUNDARIES if b[0]==key)[2] is None for key in RAW_MING))
    def test_zen(self):
        self.assertEqual(next(b for b in BOUNDARIES if b[0]=='轸')[2],'10.0797')
    def test_xinmao_merge_age(self):
        r=witness_merge('XINMAO_BI13')
        self.assertEqual((r['distinct_birth_cases'],r['career_age_readings']),(1,[16,26]))
    def test_yiyou_merge(self):
        r=witness_merge('YIYOU_WEI0')
        self.assertEqual((r['witnesses'],r['distinct_birth_cases']),(2,1))
    def test_candidate_years(self):
        self.assertEqual((len(year_candidates('辛卯')),len(year_candidates('乙酉'))),(11,11))
    def test_xinmao_is_not_E3(self):
        r=e3_gate('XINMAO_BI13')
        self.assertEqual(r['known_fields'],4)
        self.assertIn('absolute_year',r['missing'])
    def test_yiyou_is_not_E3(self):
        self.assertIn('birthplace',e3_gate('YIYOU_WEI0')['missing'])
    def test_wuchen_missing_day(self):
        self.assertIn('lunar_day',e3_gate('WUCHEN_ZHANG7')['missing'])
    def test_yimao_hour_and_degree_ambiguous(self):
        r=e3_gate('YIMAO_WEI_UNKNOWN')
        self.assertIn('single_birth_hour',r['missing'])
        self.assertIn('unambiguous_natal_degree',r['missing'])
    def test_never_score_missing_E3(self):
        self.assertTrue(all(e3_gate(r[0])['status']=='BLOCKED_E3' for r in CASES))
    def test_invalid_label(self):
        with self.assertRaises(ValueError): year_candidates('辛')
    def test_unknown_case(self):
        self.assertEqual(witness_merge('not_found')['status'],'UNKNOWN_CASE')

if __name__=='__main__':
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=2)
    else: print(json.dumps(report(),ensure_ascii=False,indent=2))
