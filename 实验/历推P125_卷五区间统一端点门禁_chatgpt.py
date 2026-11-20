#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P125: 星學大成卷五同节危/氐/胃/井区间端点门禁。
电子四库转录，不是原刻校字。只测无重无缺能否共用一套统一端点法。
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷05
"""
from dataclasses import dataclass
import json
import unittest

@dataclass(frozen=True)
class Span:
    palace: str
    lodge: str
    lo: int
    hi: int

WEI = (Span('子','危',0,12),Span('亥','危',13,18))
DI = (Span('卯','氐',2,10),Span('卯','氐',10,16))
WEI_STOMACH = (Span('酉','胃',0,13),Span('酉','胃',12,15))
JING = (Span('申','井',2,8),Span('未','井',9,15),Span('未','井',16,30))
POLICIES = {'closed':(True,True),'left_closed_right_open':(True,False),
            'left_open_right_closed':(False,True),'open':(False,False)}

def cells(span,policy='closed'):
    lc,rc=POLICIES[policy]
    lo=span.lo+(0 if lc else 1)
    hi=span.hi-(0 if rc else 1)
    return set(range(lo,hi+1)) if lo<=hi else set()

def audit(group,policy='closed'):
    sets=[cells(s,policy) for s in group]
    union=set().union(*sets)
    overlap=set()
    for i in range(len(sets)):
        for j in range(i+1,len(sets)):overlap |= sets[i]&sets[j]
    gap=set(range(min(union),max(union)+1))-union if union else set()
    return {'coverage':len(union),'min':min(union) if union else None,
            'max':max(union) if union else None,
            'overlap':sorted(overlap),'gaps':sorted(gap)}

def universal_policies():
    return [p for p in POLICIES if all(not audit(g,p)['overlap'] and not audit(g,p)['gaps']
                      for g in (WEI,DI,WEI_STOMACH))]

def report():
    return {'closed':{name:audit(g) for name,g in
       (('危',WEI),('氐',DI),('胃',WEI_STOMACH),('井',JING))},
       'four_policies':{p:{n:audit(g,p) for n,g in (('危',WEI),('氐',DI),('胃',WEI_STOMACH))}
                        for p in POLICIES},
       'globally_valid_unambiguous_endpoint_policy':universal_policies(),
       'original_ink_verified_count':0,'historical_E3_full_natal_count':0,
       'P120_holdouts_verified':0,'remote_CI':'NOT_RUN'}

class Tests(unittest.TestCase):
    def test01(self):self.assertEqual(len((WEI,DI,WEI_STOMACH)),3)
    def test02(self):self.assertEqual({x.lodge for x in WEI},{'危'})
    def test03(self):self.assertEqual({x.lodge for x in DI},{'氐'})
    def test04(self):self.assertEqual({x.lodge for x in WEI_STOMACH},{'胃'})
    def test05(self):self.assertEqual(len(cells(WEI[0])),13)
    def test06(self):self.assertEqual(len(cells(WEI[1])),6)
    def test07(self):self.assertEqual(audit(WEI)['coverage'],19)
    def test08(self):self.assertEqual(audit(WEI)['overlap'],[])
    def test09(self):self.assertEqual(audit(WEI)['gaps'],[])
    def test10(self):self.assertEqual(audit(DI)['overlap'],[10])
    def test11(self):self.assertEqual(audit(WEI_STOMACH)['overlap'],[12,13])
    def test12(self):self.assertEqual(audit(DI,'left_closed_right_open')['overlap'],[])
    def test13(self):self.assertEqual(audit(WEI_STOMACH,'left_closed_right_open')['overlap'],[12])
    def test14(self):self.assertEqual(audit(WEI_STOMACH,'left_open_right_closed')['overlap'],[13])
    def test15(self):self.assertEqual(audit(WEI_STOMACH,'open')['overlap'],[])
    def test16(self):self.assertEqual(audit(DI,'open')['gaps'],[10])
    def test17(self):self.assertTrue(audit(WEI,'left_closed_right_open')['gaps'])
    def test18(self):self.assertEqual(universal_policies(),[])
    def test19(self):self.assertEqual(len(POLICIES),4)
    def test20(self):self.assertEqual(audit(JING)['min'],2)
    def test21(self):self.assertEqual(audit(JING)['max'],30)
    def test22(self):self.assertEqual(audit(JING)['coverage'],29)
    def test23(self):self.assertEqual(report()['historical_E3_full_natal_count'],0)
    def test24(self):self.assertEqual(report()['original_ink_verified_count'],0)
    def test25(self):self.assertEqual(report()['P120_holdouts_verified'],0)
    def test26(self):self.assertEqual(report()['closed']['胃']['coverage'],16)
    def test27(self):self.assertEqual(report()['closed']['氐']['coverage'],15)

if __name__=='__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
    unittest.main()
