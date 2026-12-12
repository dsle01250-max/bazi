"""Focused replay and contamination checks for TX001-003."""
import copy
import json
import unittest

import 三线交叉复核_codex as tx


class CompareTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = json.loads((tx.HERE / 'sources.json').read_bytes())
        cls.inputs, _ = tx.read_sources(tx.ROOT, cls.manifest['pins'])
        cls.cases = cls.manifest['cases']

    def test_address_not_order(self):
        s = copy.deepcopy(self.inputs)
        s['IR089']['compactRows'].reverse()
        a = tx.court(s, self.cases)
        self.assertEqual(len(a['discriminating']), 22)
        self.assertEqual(a['matches'], dict(strict=7, inclusive=1, rank=21))
        self.assertEqual([r['page'] for r in a['cases'] if not r['initial_matches']], [131])
        self.assertEqual([r['initial_matches'] for r in a['cases'][:2]],
                         [['rank'], ['strict', 'rank']])

    def test_duplicate_and_changed_endpoint_fail(self):
        s = copy.deepcopy(self.inputs)
        r = s['GZ609']['rows'][0]
        s['GZ609']['rows'].append(r)
        with self.assertRaisesRegex(ValueError, '重复输入'):
            tx.court(s, self.cases)
        s['GZ609']['rows'].pop()
        r['a']['winner'] = '错'
        with self.assertRaisesRegex(ValueError, '初传分歧'):
            tx.court(s, self.cases)

    def test_witness_required(self):
        with self.assertRaisesRegex(ValueError, '校录缺定位'):
            tx.court(dict(self.inputs, **{'v03-g': ''}), self.cases)

    def test_zero_is_not_absent(self):
        s = copy.deepcopy(self.inputs)
        a = tx.season(s)
        self.assertEqual((a['extra_soil'], a['mismatch_other']), (22, 40))
        model = next(x for x in s['GZ952']['models'] if x['name']=='三命首表')
        self.assertEqual(model['months'][0]['counts'].pop('金'), 0)
        with self.assertRaisesRegex(ValueError,'missing element'):
            tx.season(s)

    def test_printed_not_modern(self):
        s = copy.deepcopy(self.inputs)
        s['GZ762']['rows'][0]['angle'] = '1873-01-17T09:09'
        with self.assertRaisesRegex(ValueError, 'column mismatch'):
            tx.season(s)

    def test_epoch_cannot_be_rounded_into_join(self):
        s = copy.deepcopy(self.inputs)
        self.assertEqual(tx.epoch(s)['integer_rows']['nominalRain']['N'], 98845)
        row = next(x for x in s['IR104']['tests'] if x['name']=='nominalRain')
        row['epochLocalDay'] = '1962171.01'
        with self.assertRaisesRegex(ValueError, 'integer address'):
            tx.epoch(s)


if __name__ == '__main__':
    unittest.main()
