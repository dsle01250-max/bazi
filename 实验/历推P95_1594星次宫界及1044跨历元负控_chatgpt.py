# -*- coding: utf-8 -*-
import importlib.util
import json
import math
import sys
import unittest
from pathlib import Path
P48_FILE = '历推P48_万历甲午十二次黄道区间复原.py'
P93_FILE = '历推P93_安命宫度证据守门接口_chatgpt.py'
FRAME_ID = 'WANLI_JIAWU_1594_HUANGDAO_OLD_DU_LODGE'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
NAME_BRANCH = (('星纪', '丑'), ('玄枵', '子'), ('娵訾', '亥'), ('降娄', '戌'), ('大梁', '酉'), ('实沈', '申'), ('鹑首', '未'), ('鹑火', '午'), ('鹑尾', '巳'), ('寿星', '辰'), ('大火', '卯'), ('析木', '寅'))

def _module(filename, label):
    p = Path(__file__).with_name(filename)
    if not p.is_file():
        raise FileNotFoundError('requires adjacent frozen file: ' + filename)
    spec = importlib.util.spec_from_file_location(label, p)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

def historical_boundaries():
    p48 = _module(P48_FILE, 'p48_frozen_source')
    rows, stats = p48.reconstruct()
    if [r['次'] for r in rows] != [name for name, _ in NAME_BRANCH]:
        raise AssertionError('frozen P48 order changed')
    if not math.isclose(stats['周天古度'], 365.25, abs_tol=1e-08):
        raise AssertionError('unexpected old-du circumference')
    cumulative, acc = ({}, 0.0)
    for lodge in p48.LODGE_ORDER:
        cumulative[lodge] = acc
        acc += p48.LODGE_LENGTHS[lodge]
    starts = [((cumulative[lodge] + offset) % acc, name, branch) for (name, lodge, offset), (_, branch) in zip(p48.BOUNDARIES, NAME_BRANCH)]
    arc = []
    for i, (x, name, branch) in enumerate(starts):
        width = (starts[(i + 1) % 12][0] - x) % acc
        if not 0 < width < 40:
            raise AssertionError('unexpected boundary width')
        arc.append((x, width, name, branch))
    return (p48, cumulative, acc, arc)

def _locate(position, length, arc):
    choices = [(name, branch, (position - start) % length, width) for start, width, name, branch in arc if (position - start) % length < width]
    if len(choices) != 1:
        raise AssertionError(f'expected unique half-open zodiac region, got {choices}')
    return choices[0]

def encode_lodge(record):
    keys = ('lodge', 'degree', 'epoch_id', 'frame_id', 'witness')
    if not isinstance(record, dict) or any((record.get(k) is None or record.get(k) == '' for k in keys)):
        return {'status': 'MISSING_LODGE_PROVENANCE', 'branch': None}
    if record['epoch_id'] != '1594' or record['frame_id'] != FRAME_ID:
        return {'status': 'FRAME_EPOCH_MISMATCH', 'branch': None, 'received_epoch': record['epoch_id'], 'required_epoch': '1594', 'reason': 'cross-year lodge degree must first be recomputed in one attested historical frame'}
    p48, cumulative, length, arc = historical_boundaries()
    lodge, degree = (record['lodge'], record['degree'])
    if lodge not in p48.LODGE_LENGTHS or isinstance(degree, bool) or (not isinstance(degree, (int, float))) or (not math.isfinite(degree)):
        return {'status': 'INVALID_LODGE_INPUT', 'branch': None}
    if not 0 <= degree < p48.LODGE_LENGTHS[lodge]:
        return {'status': 'OUT_OF_LODGE_RANGE', 'branch': None}
    position = (cumulative[lodge] + degree) % length
    name, branch, elapsed, width = _locate(position, length, arc)
    return {'status': 'CONDITIONAL_1594_HUANGDAO', 'branch': branch, 'star_degree': record, 'astral_section': name, 'position_old_du_from_jiao_zero': position, 'elapsed_old_du_in_section': elapsed, 'remaining_old_du': width - elapsed, 'frame_id': FRAME_ID, 'mapping_witness': '钦定协纪辨方书卷一 于辰十二次（后传见证）', 'boundary_witness': '朱载堉万历甲午1594黄道十二次宿度，P48已冻结转录', 'historical_birth_chart_verified': False}

def encode_and_count(record, birth_hour, degree_model=None):
    enc = encode_lodge(record)
    result = {'solar_section': enc, 'birth_palace': {'status': 'UNRESOLVED'}, 'birth_degree': {'status': 'NO_MATCHED_EPOCH_LODGE_TABLE', 'degree': None}}
    if enc['status'] != 'CONDITIONAL_1594_HUANGDAO':
        return result
    p93 = _module(P93_FILE, 'p93_textual_palace')
    m = p93.palace_count(enc['branch'], birth_hour)
    result['birth_palace'] = m
    if degree_model is not None:
        result['birth_degree'] = {'status': 'CROSS_EPOCH_DEGREE_MODEL_REFUSED', 'requested_mode': degree_model, 'degree': None, 'reason': 'P93 four-row chart is a secondary later atlas; 1106 red lodge model is a different coordinate epoch'}
    return result

def equal_arc_counterfactual(n=36000):
    if not isinstance(n, int) or n <= 0:
        raise ValueError('positive grid size')
    _, _, length, arc = historical_boundaries()
    start = arc[0][0]
    equal = [((start + i * length / 12) % length, length / 12, name, branch) for i, (_, _, name, branch) in enumerate(arc)]
    count = 0
    for i in range(n):
        pos = (start + (i + 0.5) * length / n) % length
        a = _locate(pos, length, arc)[1]
        b = _locate(pos, length, equal)[1]
        count += a != b
    residual = [(arc[i][0] - equal[i][0] + length / 2) % length - length / 2 for i in range(12)]
    return {'grid_size': n, 'different': count, 'fraction': count / n, 'maximum_abs_boundary_shift_old_du': max(map(abs, residual)), 'origin': 'same 1594 星纪 start, equal old-du arcs only', 'historical_observed_error_rate': False}

def unsafe_cross_epoch_diagnostic_1044():
    test = {'lodge': '奎', 'degree': 2.04, 'epoch_id': '1044', 'frame_id': 'SONG_1044_CONDITIONAL', 'witness': '武经总要后集卷20'}
    proper = encode_lodge(test)
    forced = dict(test, epoch_id='1594', frame_id=FRAME_ID, witness='COUNTERFACTUAL 1044 number forced through 1594 boundary')
    wrong = encode_lodge(forced)
    return {'proper_status': proper['status'], 'improper_1594_branch': wrong['branch'], 'improper_1594_section': wrong['astral_section'], '1594_奎_降娄_start_old_degree': 1.7367, '1044_source_says': '春分二月中日在奎二度四分，后三日入白羊宫', 'verdict': 'UNLICENSED_CROSS_EPOCH_PROJECTION_NOT_ANCIENT_1044_RESULT'}

class Regression(unittest.TestCase):

    def rec(self, lod, degree, year='1594', frame=FRAME_ID):
        return {'lodge': lod, 'degree': degree, 'epoch_id': year, 'frame_id': frame, 'witness': 'P48 textual boundary regression'}

    def test_12_branches(self):
        p48, cumulative, length, arc = historical_boundaries()
        self.assertEqual(len(arc), 12)
        self.assertAlmostEqual(sum((w for _, w, _, _ in arc)), length)
        for idx, (_, _, name, branch) in enumerate(arc):
            input_lodge = p48.BOUNDARIES[idx][1]
            value = p48.BOUNDARIES[idx][2]
            x = encode_lodge(self.rec(input_lodge, value))
            self.assertEqual((x['astral_section'], x['branch']), (name, branch))

    def test_all_boundary_halfopen(self):
        p48, cumulative, length, arc = historical_boundaries()
        for idx, (_, _, name, branch) in enumerate(arc):
            lod = p48.BOUNDARIES[idx][1]
            x = p48.BOUNDARIES[idx][2]
            at = encode_lodge(self.rec(lod, x))
            left = encode_lodge(self.rec(lod, x - 0.0001))
            self.assertEqual(at['branch'], branch)
            self.assertEqual(left['branch'], arc[(idx - 1) % 12][3])

    def test_three_p52_inputs_from_real_section_encoder(self):
        for lod, n in [('女', 3), ('虚', 6), ('危', 10)]:
            result = encode_and_count(self.rec(lod, n), '酉')
            self.assertEqual(result['solar_section']['branch'], '子')
            self.assertEqual(result['birth_palace']['palace'], '午')
            self.assertEqual(result['birth_degree']['degree'], None)

    def test_no_historical_degree_by_default_or_mode(self):
        d = encode_and_count(self.rec('虚', 6), '酉', 'next_column')
        self.assertEqual(d['birth_degree']['status'], 'CROSS_EPOCH_DEGREE_MODEL_REFUSED')
        self.assertIsNone(d['birth_degree']['degree'])

    def test_wrong_epoch_fails(self):
        x = self.rec('奎', 2.04, year='1044', frame='SONG_1044')
        self.assertEqual(encode_lodge(x)['status'], 'FRAME_EPOCH_MISMATCH')
        self.assertIsNone(encode_and_count(x, '酉')['birth_palace'].get('palace'))

    def test_1044_diagnostic_only(self):
        d = unsafe_cross_epoch_diagnostic_1044()
        self.assertEqual(d['proper_status'], 'FRAME_EPOCH_MISMATCH')
        self.assertEqual(d['improper_1594_branch'], '戌')

    def test_equal_arcs_differ(self):
        r = equal_arc_counterfactual()
        self.assertEqual(r['grid_size'], 36000)
        self.assertTrue(0.049 < r['fraction'] < 0.052)
        self.assertTrue(3.0 < r['maximum_abs_boundary_shift_old_du'] < 3.02)

    def test_missing_and_invalid(self):
        self.assertEqual(encode_lodge({})['status'], 'MISSING_LODGE_PROVENANCE')
        self.assertEqual(encode_lodge(self.rec('虚', 100))['status'], 'OUT_OF_LODGE_RANGE')
        self.assertEqual(encode_lodge(self.rec('虚', True))['status'], 'INVALID_LODGE_INPUT')
        self.assertEqual(encode_lodge(self.rec('虚', float('nan')))['status'], 'INVALID_LODGE_INPUT')

    def test_missing_hour_keeps_degree_unresolved(self):
        d = encode_and_count(self.rec('虚', 6), None)
        self.assertEqual(d['birth_palace']['status'], 'UNKNOWN_INPUT')
        self.assertIsNone(d['birth_degree']['degree'])

    def test_no_modern_tropical_solar_zero(self):
        d = {'longitude_deg': 301.309, 'epoch_id': '1594', 'frame_id': FRAME_ID, 'witness': 'unlicensed'}
        self.assertEqual(encode_lodge(d)['status'], 'MISSING_LODGE_PROVENANCE')

def main():
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
        return
    for lod, n in [('女', 3), ('虚', 6), ('危', 10)]:
        r = {'lodge': lod, 'degree': n, 'epoch_id': '1594', 'frame_id': FRAME_ID, 'witness': 'P48 historic source transcription as CONDITION'}
        print(json.dumps(encode_and_count(r, '酉'), ensure_ascii=False))
    print(json.dumps(equal_arc_counterfactual(), ensure_ascii=False))
    print(json.dumps(unsafe_cross_epoch_diagnostic_1044(), ensure_ascii=False))
if __name__ == '__main__':
    main()
