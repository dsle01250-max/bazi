"""Known textual branches plus counterexamples to lossy formalization.

These are development tests, not blinded textual extraction or prediction tests.
"""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from engine import InputError, QualitativeStateEngine

HERE = Path(__file__).resolve().parent


class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = QualitativeStateEngine()
        cls.cases = {c['id']: c for c in json.loads((HERE/'cases.json').read_text(encoding='utf-8'))['cases']}

    def case(self, cid):
        return deepcopy(self.cases[cid])

    def rows(self, case):
        return {r['rule_id']: r for r in self.engine.evaluate(case)['rules']}

    def add(self, case, predicate, args, value=True, fid='added'):
        case['facts'].append(dict(id=fid, predicate=predicate,args=args,value=value,
                                 basis='controlled counterexample',evidence_kind='hypothetical'))

    def test_explicit_source_branches(self):
        # Direct quotations supplied the conditions; this does not test deriving them.
        for n in range(1,20):
            with self.subTest(case=n):
                self.assertEqual(self.rows(self.case(f'C{n:02}'))[f'R{n:02}']['status'],'matched')

    def test_missing_comparison_is_not_balance(self):
        rows = self.rows(self.case('C20'))
        self.assertTrue(all(rows[r]['status']=='undetermined' for r in ['R01','R02','R03']))

    def test_opposite_comparisons_remain_conflicting(self):
        rows = self.rows(self.case('C21'))
        self.assertEqual(rows['R01']['status'],'conflict')
        self.assertEqual(rows['R02']['status'],'conflict')
        self.assertNotEqual(rows['R03']['status'],'matched')

    def test_direct_assertion_and_denial_do_not_vote(self):
        case = self.case('C01')
        self.add(case,'sha_heavy_shi_light',['K1','S1'],False)
        for n in range(5):
            self.add(case,'sha_heavy_shi_light',['K1','S1'],True,'extra'+str(n))
        self.assertEqual(self.rows(case)['R01']['status'],'conflict')

    def test_exception_cancels_only_declared_general_rule(self):
        rows = self.rows(self.case('C06'))
        self.assertEqual(rows['R06']['status'],'matched')
        self.assertEqual(rows['R05']['status'],'defeated')
        self.assertEqual(rows['R05']['defeated_by'],['R06'])

    def test_unknown_exception_is_not_absent(self):
        rows = self.rows(self.case('C22'))
        self.assertEqual(rows['R05']['status'],'provisional')
        self.assertEqual(rows['R05']['pending_defeaters'],['R06'])

    def test_known_false_exception_does_not_suspend_default(self):
        self.assertEqual(self.rows(self.case('C05'))['R05']['status'],'matched')

    def test_switching_route_does_not_prove_food_control(self):
        result = self.engine.evaluate(self.case('C07'))
        self.assertIn('R07',[r['rule_id'] for r in result['matched_outputs']])
        self.assertFalse(any(r['route']=='food_control' and r['kind']=='text_support'
                             for r in result['matched_outputs']))
        self.assertEqual(result['overall_geju'],'not_established')

    def test_root_absent_does_not_mean_root_light(self):
        case=self.case('C03')
        case['facts'][-1]['predicate']='root_absent'
        self.assertEqual(self.rows(case)['R03']['status'],'blocked')

    def test_reverse_position_changes_the_matched_source_branch(self):
        first=self.rows(self.case('C11')); second=self.rows(self.case('C12'))
        self.assertEqual(first['R11']['status'],'matched')
        self.assertEqual(first['R12']['status'],'blocked')
        self.assertEqual(second['R11']['status'],'blocked')
        self.assertEqual(second['R12']['status'],'matched')

    def test_no_order_is_inferred_from_position_labels(self):
        case=self.case('C11')
        case['facts']=[f for f in case['facts'] if f['predicate']!='before']
        for node in case['occurrences']:
            node['location']='年干' if node['role']=='c' else '时干'
        self.assertEqual(self.rows(case)['R11']['status'],'undetermined')

    def test_opposite_orders_are_conflicting(self):
        case=self.case('C11')
        self.add(case,'before',['S1','C1'])
        self.assertEqual(self.rows(case)['R11']['status'],'conflict')
        self.assertEqual(self.rows(case)['R12']['status'],'conflict')

    def test_position_example_does_not_generalize_without_context(self):
        case=self.case('C11')
        case['facts']=[f for f in case['facts'] if f['predicate']!='ji_mao_example_context']
        self.assertEqual(self.rows(case)['R11']['status'],'undetermined')

    def test_same_role_occurrences_are_not_merged(self):
        case=self.case('C06')
        case['occurrences'].append(dict(id='S2',role='s',location='另一柱食神'))
        case['bindings']['s']='S2'
        self.add(case,'uses_food_control',['K1','S2'])
        self.assertEqual(self.rows(case)['R06']['status'],'undetermined')

    def test_competing_route_claims_are_both_visible(self):
        case=self.case('C06')
        self.add(case,'sha_strong_shi_xie',['K1','S1'],fid='xie')
        self.add(case,'seal_visible',['I1'],fid='visible')
        result=self.engine.evaluate(case)
        self.assertTrue(any(x['route']=='food_control' and x['support']==['R06'] and x['impediment']==['R15']
                            for x in result['route_tensions']))
        self.assertEqual(result['overall_geju'],'not_established')

    def test_cai_rescue_is_a_proposal_not_an_automatic_fact_edit(self):
        case=self.case('C08'); original=deepcopy(case)
        result=self.engine.evaluate(case)
        self.assertEqual(case,original)
        self.assertIn('R08',[x['rule_id'] for x in result['matched_outputs']])
        self.assertEqual(self.rows(case)['R05']['status'],'provisional')
        # After a separately justified removal, the old impediment stops firing.
        seal_fact=next(f['id'] for f in case['facts'] if f['predicate']=='seal_restrains_food')
        negative=dict(id='after-rescue',predicate='seal_restrains_food',args=['I1','S1'],value=False,
                      basis='hypothetically adjudicated after rescue',evidence_kind='hypothetical')
        new,_=self.engine.transition(case,dict(basis='external re-adjudication',remove_fact_ids=[seal_fact],add_facts=[negative]))
        self.assertEqual(self.rows(new)['R05']['status'],'blocked')

    def test_yun_update_retracts_stale_evidence_and_recomputes(self):
        case=self.case('C23'); original=deepcopy(case)
        current,result=self.engine.transition(case,case['updates'][0])
        matched={r['rule_id'] for r in result['matched_outputs']}
        self.assertIn('R02',matched); self.assertNotIn('R01',matched)
        self.assertEqual(case,original)
        self.assertEqual(len(current['history']),1)

    def test_update_without_retraction_exposes_conflict(self):
        case=self.case('C23'); update=deepcopy(case['updates'][0]);update['remove_fact_ids']=[]
        current,_=self.engine.transition(case,update)
        self.assertEqual(self.rows(current)['R01']['status'],'conflict')

    def test_cannot_retract_nonexistent_evidence(self):
        with self.assertRaises(InputError):
            self.engine.transition(self.case('C01'),dict(basis='test',remove_fact_ids=['missing']))

    def test_absence_needs_explicit_evidence(self):
        case=self.case('C19');case['facts']=case['facts'][:1]
        self.assertEqual(self.rows(case)['R19']['status'],'undetermined')

    def test_not_all_seal_effects_are_bad(self):
        outputs=self.engine.evaluate(self.case('C19'))['matched_outputs']
        self.assertIn('R19',[x['rule_id'] for x in outputs])
        self.assertNotIn('R05',[x['rule_id'] for x in outputs])

    def test_unordered_input_does_not_change_decisions(self):
        case=self.case('C06'); original=self.rows(case)
        case['facts'].reverse();case['occurrences'].reverse();case['id']='renamed'
        self.assertEqual(original,self.rows(case))

    def test_invalid_or_numeric_states_fail_loudly(self):
        changes=[lambda c:c.update(version='other'),lambda c:c.update(mode='raw_bazi'),
                 lambda c:c.update(strength_percentage=73),
                 lambda c:c['facts'][0].update(value=0.73),
                 lambda c:c['facts'][0].update(predicate='invented_strength'),
                 lambda c:c['facts'][0].update(basis=''),
                 lambda c:c['facts'][0].update(args=['missing','S1'])]
        for change in changes:
            with self.subTest(change=change):
                case=self.case('C01');change(case)
                with self.assertRaises(InputError):self.engine.evaluate(case)

    def test_schema_detects_role_mismatch(self):
        case=self.case('C01');case['bindings']['k']='S1'
        with self.assertRaises(InputError):self.engine.evaluate(case)

    def test_misspelled_update_cannot_be_silently_ignored(self):
        with self.assertRaises(InputError):
            self.engine.transition(self.case('C01'),dict(basis='test',remove_facts=['f2']))
        with self.assertRaises(InputError):self.engine.evaluate([])

    def test_rule_priority_cannot_be_cyclic(self):
        book=deepcopy(self.engine.book)
        next(r for r in book['rules'] if r['id']=='R05')['defeats']=['R06']
        with self.assertRaises(InputError):QualitativeStateEngine(book)


if __name__=='__main__':
    unittest.main(verbosity=2)
