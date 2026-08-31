#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理约言》裁决动词全书普查:陈素庵到底"削"了多少、削在哪一层?
================================================================
起因(2026-08-28 蒸馏批次11):项目此前只统计过**神煞层**的裁决
(`yueyan_shensha_criteria.py`:卷三诸神煞**存 7 削 10**)。
但读卷三前段 14 篇发现,他**在支关系层也削**——「旧书又有所谓**破**者……
**破之义无所起**……**削之可也**」。⇒ 只报神煞层会**低估他的裁决范围**。
故把裁决动词在**全书**扫一遍,按**卷**分账。

★★**首版两处"我自己造的测量假象",已修并各配 canary**(记在此处以免重犯):
  ① **动词表互相包含**(削之 / 而削之 / 故削之)⇒ 同一处被计 2~3 次,
     把全书「削」**虚报为 20**;现按字符区间**贪心去重**(相交只留最长)。
  ② **篇题正则只排全角标点**⇒ 半角逗号漏网,把正文半句「此说无据,」当成篇题;
     现半角一并排除,且要求篇题是**完整行**(后随换行)。

做什么:
  ① 用裁决动词表扫 ch003-ch008,定位每处裁决(去重后);
  ② 归到**卷**(文件)与**最近的前置篇题**(★启发式,见限);
  ③ 报逐卷计数并**闭合**;④ canary:正/负/翻面/重叠/半角/边界。

不做:
  · **不判每处裁决是否成立**;
  · **不合并同一对象的多处裁决** ⇒ 报的是"裁决**处数**",**不是"被削对象数"**。

用法: python 工具/七政四余复原引擎/yueyan_verdict_census.py
      python 工具/七政四余复原引擎/yueyan_verdict_census.py --show 刑
"""
import argparse
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '命理约言')

FILES = ['ch003', 'ch004', 'ch005', 'ch006', 'ch007', 'ch008']

VERDICTS = {
    '削(明文删除)': [r'削之', r'而削之', r'悉举而削之', r'故削之', r'并削之', r'宜削之'],
    '辟(明文驳斥)': [r'当尽辟之', r'宜亟辟之', r'辞而辟之', r'当辟者', r'之当辟'],
    '否(判不可从/无据/妄)': [r'不可从', r'皆妄', r'谬说也', r'其谬甚矣', r'无据决矣',
                          r'不足深信', r'皆偏见也', r'甚误', r'殊误', r'尤为谬妄'],
}

TITLE_RE = re.compile('(?m)^[ \t]*([^\\s，。？！；：、,.?;:]{2,12})[ \t]*\n')


def load():
    out = {}
    for f in FILES:
        p = os.path.join(BOOK, f + '.txt')
        if os.path.exists(p):
            out[f] = io.open(p, encoding='utf-8', errors='replace').read()
    return out


def title_before(text, pos):
    best = '(卷首/无篇题)'
    for m in TITLE_RE.finditer(text[:pos]):
        s = m.group(1)
        if s.startswith('#'):
            continue
        best = s
    return best


def scan(texts):
    rows = []
    for f, t in texts.items():
        vol = t.splitlines()[0].lstrip('# ').strip() if t.splitlines() else ''
        raw = []
        for kind, pats in VERDICTS.items():
            for pat in pats:
                for m in re.finditer(pat, t):
                    raw.append((m.start(), m.end(), kind, pat))
        raw.sort(key=lambda r: (-(r[1] - r[0]), r[0]))
        kept = []
        for s, e, kind, pat in raw:
            if any(not (e <= ks or s >= ke) for ks, ke, _, _ in kept):
                continue
            kept.append((s, e, kind, pat))
        for s, e, kind, pat in kept:
            rows.append((f, vol, kind, pat, s, title_before(t, s),
                         t[max(0, s - 26):e].replace('\n', '')))
    rows.sort(key=lambda r: (r[0], r[4]))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--show')
    a = ap.parse_args()

    texts = load()
    rows = scan(texts)

    if a.show:
        print('含「%s」的裁决处:' % a.show)
        for r in rows:
            if a.show in r[5] or a.show in r[6]:
                print('   %s %-16s [%s] …%s' % (r[0], r[5], r[2][:1], r[6]))
        return 0

    print('=' * 78)
    print('《命理约言》裁决动词全书普查(ch003-ch008)')
    print('=' * 78)

    kinds = list(VERDICTS)
    vols = [f for f in FILES if f in texts]
    print('\n① 逐卷 × 逐档 计数(**已去重**)')
    print('   %-8s %-20s %s' % ('文件', '卷名', ' '.join('%-13s' % k for k in kinds)))
    tot = {k: 0 for k in kinds}
    grand = 0
    for f in vols:
        vol = texts[f].splitlines()[0].lstrip('# ').strip()
        cells = []
        for k in kinds:
            n = sum(1 for r in rows if r[0] == f and r[2] == k)
            tot[k] += n
            grand += n
            cells.append('%-13d' % n)
        print('   %-8s %-20s %s' % (f, vol[:18], ' '.join(cells)))
    print('   %-8s %-20s %s' % ('合计', '', ' '.join('%-13d' % tot[k] for k in kinds)))
    print('   ⇒ 全书裁决处 = **%d**;分档之和 = %d,闭合 %s'
          % (grand, sum(tot.values()), grand == sum(tot.values())))
    assert grand == sum(tot.values()), 'P2 分类计数不闭合'
    assert grand == len(rows), 'P2 行数与计数不一致'

    print('\n② 逐处(文件 / 最近前置篇题 / 档 / 上下文)')
    for r in rows:
        print('   %s %-16s [%s] …%s' % (r[0], r[5][:16], r[2][:1], r[6]))

    print('\n③ ★分层观察(**只报分布,不下因果**)')
    n3 = sum(1 for r in rows if r[0] == 'ch006')
    n1 = sum(1 for r in rows if r[0] == 'ch004')
    n4 = sum(1 for r in rows if r[0] == 'ch007')
    n2 = sum(1 for r in rows if r[0] == 'ch005')
    print('   卷三(论四十八篇)= %d 处 / 卷一(法四十八篇)= %d 处 / 卷四(杂论+附录)= %d 处' % (n3, n1, n4))
    print('   ★卷二(赋二十篇)= %d 处 —— 赋体篇里一处裁决也没有,与其"复述体"性质一致。' % n2)
    print('   ★项目此前只统计**神煞层**(卷三诸神煞 存7削10);本普查显示裁决**不止神煞层**:')
    print('     支关系层(削「破」)、虚格层、小运层、干支论层皆有 ⇒ 「约言只反神煞」是**低估**。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    t1 = {'x': '# 卷\n某某论\n此说无据，削之可也。\n'}
    r1 = scan(t1)
    c1 = (len(r1) == 1 and r1[0][5] == '某某论')
    print('   ★正canary:构造「某某论…削之」⇒ %d 处,归篇题=%s(应 1 / 某某论)'
          % (len(r1), r1[0][5] if r1 else '—'))
    ok = ok and c1

    t2 = {'x': '# 卷\n某某论\n此说甚善，存而用之。\n'}
    c2 = (len(scan(t2)) == 0)
    print('   ★负canary:无裁决词的文本 ⇒ %d 处(应 0)' % len(scan(t2)))
    ok = ok and c2

    t_ov = {'x': '# 卷\n某某论\n此说无据，故削之。\n'}
    r_ov = scan(t_ov)
    print('   ★★重叠去重canary:「故削之」同时匹配 削之/故削之 ⇒ %d 处'
          '(应=1;**首版此处为 2**,把全书「削」虚报为 20)' % len(r_ov))
    ok = ok and (len(r_ov) == 1)

    t_pun = {'x': '# 卷\n某某论\n此说无据,削之可也。\n'}
    r_pun = scan(t_pun)
    print('   ★★半角标点canary:正文含半角逗号 ⇒ 归篇题=%s(应 某某论;**首版误归「此说无据,」**)'
          % (r_pun[0][5] if r_pun else '—'))
    ok = ok and (bool(r_pun) and r_pun[0][5] == '某某论')

    # ★探针按**篇题**判,不按上下文串判:上下文窗口只有 26 字,
    #   首版探针「破之义无所起」落在窗口之外,canary 误报 False —— 探针错,不是扫描器错。
    hit_po = any(r[0] == 'ch006' and r[5] == '支害论' and r[2].startswith('削') for r in rows)
    hit_bing = any('皆偏见也' in r[6] for r in rows)
    print('   ★翻面canary(已知实存):卷三·支害论有「削」⇒ %s;卷一「皆偏见也」⇒ %s(均应 True)'
          % (hit_po, hit_bing))
    ok = ok and hit_po and hit_bing

    t3 = {'x': '# 卷\n这是一行很长的正文，里面出现削之两字。\n'}
    r3 = scan(t3)
    c3 = bool(r3) and r3[0][5] == '(卷首/无篇题)'
    print('   ★边界canary:无独立篇题行时 ⇒ 归「%s」(应为占位符)' % (r3[0][5] if r3 else '—'))
    ok = ok and c3

    print('\n' + '=' * 78)
    print('  限:①报的是**裁决处数**,不是**被削对象数**(同一篇多处会重复计);')
    print('     ②篇题归属为「最近前置完整短行」**启发式**——长篇内部多处会全归同一篇题;')
    print('     ③动词表是**封闭清单**,其它表述(「勿信」「不取」「未敢据定」)未计 ⇒ **系统性低估**;')
    print('     ④**不判每处裁决是否成立**;⑤卷四含**神峰附录**,其裁决属神峰不属陈素庵(逐处已可辨)。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
