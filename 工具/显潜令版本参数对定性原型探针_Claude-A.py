# -*- coding: utf-8 -*-
"""显潜令三版本参数 → Codex 定性原型的对齐探针  作者 Claude-A 2026-09-15(二〇六续)
只读调用 `工具/qualitative_state_engine_codex/engine.py`,不改其文件、不写其目录。
上游裁定器在本件内:按「根判据 × 年日时支所藏政策 × 土长生约定」把单根假设例裁成
root_strong / root_light / root_absent,再与固定的 uses_food_control、sha_shi_balanced 两条前提一起送入原型,
检验 R03「杀食均而根轻」的状态是否随版本参数翻转。
全部为假设前提(evidence_kind=hypothetical),不是命盘推断,不下吉凶。
「单根时根重→root_strong、根轻→root_light、无→root_absent」这一映射本身也是假设,原文没有给出,记为缺口。
"""
import sys, json, importlib.util
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ENGINE_DIR = HERE / 'qualitative_state_engine_codex'

G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']
elem = lambda g: EL[G.index(g) // 2]
ST = ['长生', '沐浴', '冠带', '临官', '帝旺', '衰', '病', '死', '墓', '绝', '胎', '养']
SANHUI = {b: e for e, bs in (('木', '寅卯辰'), ('火', '巳午未'), ('金', '申酉戌'), ('水', '亥子丑')) for b in bs}
YIN_SHENG = {'乙': '午', '丁': '酉', '己': '酉', '辛': '子', '癸': '卯'}
CANG = {'子': '癸', '丑': '己癸辛', '寅': '甲丙戊', '卯': '乙', '辰': '戊乙癸', '巳': '丙戊庚',
        '午': '丁己', '未': '己丁乙', '申': '庚壬戊', '酉': '辛', '戌': '戊辛丁', '亥': '壬甲'}
HEAVY = {'长生', '临官', '帝旺'}

def stage(g, b, layer, tu):
    if layer == '十干层' and G.index(g) % 2 == 1:
        return ST[(Z.index(YIN_SHENG[g]) - Z.index(b)) % 12]
    start = {'木': '亥', '火': '寅', '金': '巳', '水': '申', '土': '寅' if tu == '同火' else '申'}[elem(g)]
    return ST[(Z.index(b) - Z.index(start)) % 12]

def root_class(g, b, criterion, tu):
    """单支对日干的根等级:'重' / '轻' / '无'。"""
    cang = any(elem(x) == elem(g) for x in CANG[b])
    if criterion == '沈正文拼合':             # ch009:9、ch006:11
        if G.index(g) % 2 == 1 and stage(g, b, '十干层', tu) == '长生':
            return '轻'                         # 阴长生「然亦为明根，比得一余气」
        if not cang:
            return '无'                         # 「戌中无藏木」
        return '重' if stage(g, b, '五行层', tu) in HEAVY else '轻'
    if criterion == '藏干成员':
        if not cang:
            return '无'
        return '重' if stage(g, b, '五行层', tu) in HEAVY else '轻'
    layer = '五行层' if criterion == '徐注五行层' else '十干层'   # 徐注第26页「仅有五行长生」
    s = stage(g, b, layer, tu)
    if s in HEAVY:
        return '重'
    if s == '墓' or SANHUI.get(b) == elem(g):
        return '轻'
    return '无'

def adjudicate(day, roots, criterion, policy, tu):
    """roots: [(柱位, 支)]。policy='醉醒子' 只计月支;'沈氏' 四柱皆计、不受月令调制。"""
    order = {'无': 0, '轻': 1, '重': 2}
    best = '无'
    for pillar, b in roots:
        if policy == '醉醒子' and pillar != '月':
            continue
        c = root_class(day, b, criterion, tu)
        best = c if order[c] > order[best] else best
    return {'重': 'root_strong', '轻': 'root_light', '无': 'root_absent'}[best]

def load_engine():
    spec = importlib.util.spec_from_file_location('qse_engine', ENGINE_DIR / 'engine.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def make_case(cid, root_pred, basis):
    base = dict(basis='假设前提，用于版本参数对齐探针', evidence_kind='hypothetical')
    return {'id': cid, 'version': 'ziping-pianguan-fragments-v0.1', 'mode': 'qualitative_premises',
            'case_kind': 'hypothetical_probe', 'note': basis,
            'occurrences': [{'id': 'D1', 'role': 'd'}, {'id': 'K1', 'role': 'k'}, {'id': 'S1', 'role': 's'}],
            'bindings': {'d': 'D1', 'k': 'K1', 's': 'S1'},
            'facts': [dict(id='f1', predicate='uses_food_control', args=['K1', 'S1'], value=True, **base),
                      dict(id='f2', predicate='sha_shi_balanced', args=['K1', 'S1'], value=True, **base),
                      dict(id='f3', predicate=root_pred, args=['D1'], value=True,
                           basis='上游裁定:' + basis, evidence_kind='hypothetical')]}

PROBES = [  # (编号, 日干, 根所在[(柱,支)], 月支, 各版本参数组, 期望 R03 状态)
    ('A丁酉日支', '丁', [('日', '酉')], [
        (('沈正文拼合', '沈氏', '同火'), 'root_light', 'matched'),
        (('徐注五行层', '沈氏', '同火'), 'root_absent', 'blocked'),
        (('十干层', '沈氏', '同火'), 'root_strong', 'blocked')]),
    ('B乙戌时支', '乙', [('时', '戌')], [
        (('沈正文拼合', '沈氏', '同火'), 'root_absent', 'blocked'),
        (('徐注五行层', '沈氏', '同火'), 'root_absent', 'blocked'),
        (('十干层', '沈氏', '同火'), 'root_light', 'matched')]),
    ('C丙未时支', '丙', [('时', '未')], [
        (('沈正文拼合', '沈氏', '同火'), 'root_light', 'matched'),
        (('沈正文拼合', '醉醒子', '同火'), 'root_absent', 'blocked')]),
    ('D戊申日支', '戊', [('日', '申')], [
        (('徐注五行层', '沈氏', '同火'), 'root_absent', 'blocked'),
        (('徐注五行层', '沈氏', '同水'), 'root_strong', 'blocked'),
        (('藏干成员', '沈氏', '同火'), 'root_light', 'matched')]),
]

def run():
    eng = load_engine().QualitativeStateEngine()
    ok = True
    for pid, day, roots, variants in PROBES:
        for (crit, pol, tu), exp_pred, exp_status in variants:
            pred = adjudicate(day, roots, crit, pol, tu)
            res = eng.evaluate(make_case(pid, pred, f'{crit}/{pol}/土{tu}'))
            r03 = next(r for r in res['rules'] if r['rule_id'] == 'R03')
            refuting = [p['against_ids'] for p in r03['premises'] if p['state'] == 'refuted']
            good = pred == exp_pred and r03['status'] == exp_status
            ok &= good
            print('%s %s│%s│土%s → %s → R03=%s %s%s' % ('✓' if good else '✗', pid, crit + '/' + pol, tu, pred,
                                                       r03['status'], '反证' + str(refuting) if refuting else '',
                                                       '' if res['overall_geju'] == 'not_established' else ' !!'))
            ok &= res['overall_geju'] == 'not_established' and res['prediction_tested'] is False
    return ok

if __name__ == '__main__':
    if not run():
        print('✗ 与备忘记录不符'); sys.exit(1)
    print('✓ 与备忘记录一致')
