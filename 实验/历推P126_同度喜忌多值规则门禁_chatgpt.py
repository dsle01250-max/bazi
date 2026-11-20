#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P126: rule-conflict guards for 《星學大成》卷五〈十二宫各度喜忌說〉.

This is a textual-computational audit, NOT historical ink verification or natal predictions.
Source: https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷05
Relevant electronic transcription lines 177, 183, 207.
Only the two explicitly co-located pairs are used to test ambiguity.
"""
from dataclasses import dataclass
import json
import unittest

SOURCE = '星學大成四庫電子轉錄/卷五/十二宫各度喜忌說'
CHEN_SOURCE = '星學大成四庫電子轉錄/卷五/陳都憲十二宫安命論'

@dataclass(frozen=True)
class TextRule:
    source: str
    palace: str
    lodge: str
    start: int
    end: int
    element: str
    favorable: tuple
    adverse: tuple
    qualifier: str = 'not_stated_in_this_clause'
    clause: str = ''

# Token parsing is explicitly modeled as an operational interpretation.
# The original punctuation does not prove these tokens must all be independent.
RULES = (
    TextRule(SOURCE,'卯','氐',2,10,'土',('火','羅'),('木','炁','孛'),
             clause='氐土二度至十度以土論忌木炁孛喜火羅發福'),
    TextRule(SOURCE,'卯','氐',10,16,'火',('木','炁'),('水','孛','羅'),
             clause='十度至十六度火垣忌水孛主夭折亦忌羅喜木炁發福'),
    TextRule(SOURCE,'酉','胃',0,13,'土',('火','羅','金'),('木','炁'),
             clause='胃土初度至十三度以土論忌木炁喜火羅金會命母主發福'),
    TextRule(SOURCE,'酉','胃',12,15,'金',('木','炁','土','計'),('火','羅','孛'),
             clause='十二度至十五度以金論木炁土計發福火羅孛主夭折'),
)
# An independently tagged neighboring subsection explicitly attaches natal qualifiers
# to a GOLD interpretation; it must NOT be used to impute a missing condition to RULES.
CHEN_CONDITIONAL = {
    'source':CHEN_SOURCE,'palace':'酉','lodge':'胃','start':9,'end':14,
    'surface_text':'胃九至十四度納音金又秋令庚辛生人金論',
    'condition_tokens':('納音金','秋令','庚辛生人'),
    'does_not_repair_prior_subsection':True,
}

POLICIES = {
    'closed_closed':(True,True), 'closed_open':(True,False),
    'open_closed':(False,True),'open_open':(False,False)
}

def degree_set(r,policy='closed_closed'):
    lc,rc=POLICIES[policy]
    lo=r.start+int(not lc)
    hi=r.end-int(not rc)
    return set(range(lo,hi+1)) if lo <= hi else set()

def rules_at(palace,lodge,degree,policy='closed_closed'):
    return tuple(r for r in RULES
                 if r.palace==palace and r.lodge==lodge
                 and degree in degree_set(r,policy))

def contradictions(palace,lodge,degree,policy='closed_closed'):
    entries=rules_at(palace,lodge,degree,policy)
    favorable=set().union(*(r.favorable for r in entries))
    adverse=set().union(*(r.adverse for r in entries))
    elements={r.element for r in entries}
    return {'matched_clauses':len(entries),'favorable_and_adverse':sorted(favorable&adverse),
            'element_labels':sorted(elements),'element_nonunique':len(elements)>1,
            'tags':sorted(set(r.source for r in entries))}

def partitions():
    out={}
    for label,palace,lodge,expected in [('氐','卯','氐',range(2,17)),
                                       ('胃','酉','胃',range(0,16))]:
        bypolicy={}
        for policy in POLICIES:
            counts={d:len(rules_at(palace,lodge,d,policy)) for d in expected}
            bypolicy[policy]={'zero':sorted(d for d,n in counts.items() if n==0),
                              'multiple':sorted(d for d,n in counts.items() if n>1)}
        out[label]=bypolicy
    return out

def report():
    cases=[(p,l,d,contradictions(p,l,d)) for p,l,d in
           [('卯','氐',10),('酉','胃',12),('酉','胃',13)]]
    return {'positive_negative_conflicts':[
              {'palace':p,'lodge':l,'degree':d,**c} for p,l,d,c in cases],
            'endpoint_policy_partitions':partitions(),
            'uniform_policy_no_gaps_and_no_overlaps_for_both':[
                policy for policy in POLICIES if all(not values['zero'] and not values['multiple']
                for values in (partitions()['氐'][policy],partitions()['胃'][policy]))],
            'chen_conditional_separate_source':CHEN_CONDITIONAL,
            'star_geometry_modified':False,'claimed_historical_natal_validation':False,
            'ink_verification_count':0,'remote_CI':'NOT_RUN'}

class P126Tests(unittest.TestCase):
    def test01(self):self.assertEqual(len(RULES),4)
    def test02(self):self.assertEqual(len(POLICIES),4)
    def test03(self):self.assertEqual({r.source for r in RULES},{SOURCE})
    def test04(self):self.assertEqual(len(rules_at('卯','氐',10)),2)
    def test05(self):self.assertEqual(len(rules_at('酉','胃',12)),2)
    def test06(self):self.assertEqual(len(rules_at('酉','胃',13)),2)
    def test07(self):self.assertEqual(len(rules_at('卯','氐',9)),1)
    def test08(self):self.assertEqual(len(rules_at('卯','氐',11)),1)
    def test09(self):self.assertEqual(len(rules_at('酉','胃',11)),1)
    def test10(self):self.assertEqual(len(rules_at('酉','胃',14)),1)
    def test11(self):self.assertEqual(contradictions('卯','氐',10)['favorable_and_adverse'],['木','炁','羅'])
    def test12(self):self.assertEqual(contradictions('酉','胃',12)['favorable_and_adverse'],['木','火','炁','羅'])
    def test13(self):self.assertEqual(contradictions('酉','胃',13)['favorable_and_adverse'],['木','火','炁','羅'])
    def test14(self):self.assertEqual(contradictions('卯','氐',10)['element_labels'],['土','火'])
    def test15(self):self.assertEqual(contradictions('酉','胃',12)['element_labels'],['土','金'])
    def test16(self):self.assertTrue(contradictions('卯','氐',10)['element_nonunique'])
    def test17(self):self.assertTrue(contradictions('酉','胃',12)['element_nonunique'])
    def test18(self):self.assertEqual(partitions()['氐']['closed_closed']['multiple'],[10])
    def test19(self):self.assertEqual(partitions()['胃']['closed_closed']['multiple'],[12,13])
    def test20(self):self.assertEqual(partitions()['氐']['closed_open']['multiple'],[])
    def test21(self):self.assertEqual(partitions()['胃']['closed_open']['multiple'],[12])
    def test22(self):self.assertEqual(partitions()['胃']['open_closed']['multiple'],[13])
    def test23(self):self.assertEqual(partitions()['氐']['open_open']['zero'],[2,10,16])
    def test24(self):self.assertEqual(partitions()['胃']['open_open']['multiple'],[])
    def test25(self):self.assertEqual(partitions()['胃']['open_open']['zero'],[0,15])
    def test26(self):self.assertEqual(report()['uniform_policy_no_gaps_and_no_overlaps_for_both'],[])
    def test27(self):self.assertEqual(CHEN_CONDITIONAL['source'],CHEN_SOURCE)
    def test28(self):self.assertTrue(CHEN_CONDITIONAL['does_not_repair_prior_subsection'])
    def test29(self):self.assertEqual(CHEN_CONDITIONAL['start'],9)
    def test30(self):self.assertEqual(CHEN_CONDITIONAL['end'],14)
    def test31(self):self.assertTrue(report()['star_geometry_modified'] is False)
    def test32(self):self.assertEqual(report()['ink_verification_count'],0)
    def test33(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')
    def test34(self):self.assertEqual(report()['claimed_historical_natal_validation'],False)
    def test35(self):self.assertTrue(all('度' in r.clause for r in RULES))
    def test36(self):self.assertTrue('庚辛' in CHEN_CONDITIONAL['surface_text'])

if __name__=='__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
    unittest.main(verbosity=2)
