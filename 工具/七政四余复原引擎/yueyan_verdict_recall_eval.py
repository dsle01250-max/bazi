#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
`yueyan_verdict_census.py` 的**召回率评估**:那份封闭动词表到底漏了多少?
==========================================================================
起因(2026-08-28 蒸馏批次16):批次11 的裁决普查报「全书 33 处」,并**自陈**
「动词表是封闭清单 ⇒ **系统性低估**」。此后**两次被实例坐实**:
  · 批次12:卷二禄刃赋有三条裁决(「谬妄之谈」「拘牵之议」「殊不足言」)不在表内;
  · 批次16:卷三中段又见「皆妄造也」「亦不足凭」「其理不确」「可为深恶」「概置为快」「岂不可笑」等。
**"自陈低估"讲了三次却一直没给数**。本工件给数。

★方法(必须先说清它测的是什么,不然又是一个没有构念效度的数):
  本件**不是**估计"真值",而是给一个**可复算的下界修正**:
  ① 老表(批次11 的 20 个式) vs ② 老表 + 本会话**实际读到**的裁决措辞(新增式);
  报 老/新 两个计数与 **召回率下界 = 老 / 新**。
  ★**这仍是低估**:新表也只覆盖"我读到过的写法";**没读到的写法仍在表外**。
  ★**不是**随机抽样人工标注的召回率——那需要一份独立标注集,**本项目没有**。

做什么:
  ① 用老表、新表分别跑全书,报逐卷计数与总数;
  ② 报**新增命中的逐处**(看清多出来的是什么);
  ③ 报**召回率下界**;④ 分类计数闭合;⑤ canary:老表必须仍能命中老结果;
     新表在无裁决文本上必须为 0;注入式 canary 证明新增式确实在起作用。

不做:不改批次11 的数字(那是老表的**可复现**结果);不判每处裁决是否成立。

用法: python 工具/七政四余复原引擎/yueyan_verdict_recall_eval.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '命理约言')
FILES = ['ch003', 'ch004', 'ch005', 'ch006', 'ch007', 'ch008']

# ── 老表:批次11 `yueyan_verdict_census.py` 原样照抄(不得改动,否则失去可比性)──
OLD = [r'削之', r'而削之', r'悉举而削之', r'故削之', r'并削之', r'宜削之',
       r'当尽辟之', r'宜亟辟之', r'辞而辟之', r'当辟者', r'之当辟',
       r'不可从', r'皆妄', r'谬说也', r'其谬甚矣', r'无据决矣',
       r'不足深信', r'皆偏见也', r'甚误', r'殊误', r'尤为谬妄']

# ── 新增式:全部来自**本会话实际读到的原文**,逐条注明出处,不得凭空添 ──
NEW = [
    (r'谬妄之谈', '卷二禄刃赋:日禄归时憎官爱伤「固谬妄之谈」'),
    (r'拘牵之议', '卷二禄刃赋:建禄专禄离祖刑妻「亦拘牵之议」'),
    (r'殊不足言', '卷二禄刃赋:刃忌岁合「毫无义理,殊不足言」'),
    (r'亦不足凭', '卷三诸神煞二:华盖「亦不足凭也」'),
    (r'其理不确', '卷三小运论:小运「其理不确」'),
    (r'可为深恶', '卷三纳音论:三十名色「种种不经,可为深恶」'),
    (r'概置为快', '卷三八法论:「愈繁愈支,不若概置为快耳」'),
    (r'岂不可笑', '卷三月日时禄论:「是则…岂不可笑」'),
    (r'可发一笑', '卷三劫煞论:亡劫十六种「可发一笑」'),
    (r'故亟辟之', '卷三字形论:「戊皆正写,何倒之有?故亟辟之」'),
    (r'不待辩而知其妄', '卷三劫煞论:「不待辩而知其妄也」'),
    (r'皆生造之说', '卷三小运论:从生时起小运「皆生造之说」'),
    (r'此不可从', '卷三干合论:露干合支中暗干「此不可从」'),
    (r'不经', '卷三纳音论/太岁论:「种种不经」「尤为不经」'),
    (r'妄立诸名', '卷三纳音论:「牵地支所属龙虎之类,妄立诸名」'),
    (r'穿凿', '卷三支害论/学堂学馆论:「尤为穿凿」「若由此而穿凿之」'),
    (r'陋妄', '卷三支属论:「此等陋妄之说」'),
    (r'习而不察', '卷三双飞两干三朋论:「要皆书相传,习而不察」'),
    (r'何足为象', '卷三八法论:返象「此乃破格,何足为象也」'),
    (r'其理安在', '卷三月日时禄论:建禄喜官归禄忌官「其理安在」'),
]


def load():
    out = {}
    for f in FILES:
        p = os.path.join(BOOK, f + '.txt')
        if os.path.exists(p):
            out[f] = io.open(p, encoding='utf-8', errors='replace').read()
    return out


def scan(texts, pats):
    """与老工件同法:收全部命中后按区间贪心去重(相交只留最长)。"""
    rows = []
    for f, t in texts.items():
        raw = []
        for pat in pats:
            for m in re.finditer(pat, t):
                raw.append((m.start(), m.end(), pat))
        raw.sort(key=lambda r: (-(r[1] - r[0]), r[0]))
        kept = []
        for s, e, pat in raw:
            if any(not (e <= ks or s >= ke) for ks, ke, _ in kept):
                continue
            kept.append((s, e, pat))
        for s, e, pat in sorted(kept):
            rows.append((f, s, pat, t[max(0, s - 24):e].replace('\n', '')))
    return rows


def main():
    texts = load()
    newpats = OLD + [p for p, _ in NEW]
    old_rows = scan(texts, OLD)
    new_rows = scan(texts, newpats)

    print('=' * 80)
    print('《命理约言》裁决动词表 —— 召回率评估(老表 vs 老表+本会话实读新增式)')
    print('=' * 80)
    print('  老表式数 = %d;新增式数 = %d(**全部来自本会话实际读到的原文,逐条注出处**)'
          % (len(OLD), len(NEW)))

    print('\n① 逐卷计数')
    print('   %-8s %-18s %8s %8s %8s' % ('文件', '卷名', '老表', '新表', '增量'))
    to, tn = 0, 0
    for f in FILES:
        if f not in texts:
            continue
        vol = texts[f].splitlines()[0].lstrip('# ').strip()
        o = sum(1 for r in old_rows if r[0] == f)
        n = sum(1 for r in new_rows if r[0] == f)
        to += o; tn += n
        print('   %-8s %-18s %8d %8d %8d' % (f, vol[:16], o, n, n - o))
    print('   %-8s %-18s %8d %8d %8d' % ('合计', '', to, tn, tn - to))
    assert to == len(old_rows) and tn == len(new_rows), 'P2 分类计数不闭合'
    print('   ⇒ 闭合:逐卷之和 老 %d = 总 %d ✓;新 %d = 总 %d ✓' % (to, len(old_rows), tn, len(new_rows)))

    print('\n② ★召回率下界')
    print('   老表 %d / 新表 %d = **%.0f%%**' % (to, tn, 100.0 * to / tn))
    print('   ⇒ 批次11 报的「全书裁决 33 处」**至少漏了 %d 处**,其召回率**不高于 %.0f%%**。'
          % (tn - to, 100.0 * to / tn))
    print('   ★**这仍是下界**:新表只覆盖"我读到过的写法";**没读到的写法仍在表外**。')
    print('   ★**这不是随机抽样人工标注的召回率**——那需要独立标注集,**本项目没有**。')

    print('\n③ 新增命中的逐处(看清多出来的是什么)')
    oldset = {(r[0], r[1]) for r in old_rows}
    src = dict(NEW)
    delta = [r for r in new_rows if (r[0], r[1]) not in oldset]
    for r in delta:
        why = src.get(r[2], '(与老式重叠后位移)')
        print('   %s [%-8s] …%s' % (r[0], r[2][:8], r[3]))
    print('   共 %d 处' % len(delta))

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    print('   ★向后兼容canary:新表命中数 %d >= 老表 %d(应 True;新表是老表的超集)' % (tn, to))
    ok = ok and tn >= to

    t_neg = {'x': '本篇平铺直叙,既无裁断,亦无评骘。'}
    n_neg = len(scan(t_neg, newpats))
    print('   ★负canary:无裁决文本 ⇒ 新表命中 %d(应 0)' % n_neg)
    ok = ok and n_neg == 0

    t_inj = {'x': '旧说如此,固谬妄之谈也。'}
    n_inj = len(scan(t_inj, newpats))
    o_inj = len(scan(t_inj, OLD))
    print('   ★★注入canary:构造「固谬妄之谈也」⇒ 老表 %d 处 / 新表 %d 处'
          '(应 0 / 1;证明新增式确在起作用,不是空转)' % (o_inj, n_inj))
    ok = ok and o_inj == 0 and n_inj == 1

    # 翻面:批次12 坐实的三条禄刃赋裁决,新表必须都抓到,且都在 ch005
    lu = [r for r in new_rows if r[0] == 'ch005']
    got = {p for _, _, p, _ in lu}
    need = {'谬妄之谈', '拘牵之议', '殊不足言'}
    print('   ★★翻面canary:批次12 坐实的卷二禄刃赋三条 ⇒ 新表抓到 %s(应含全部三条)'
          % sorted(need & got))
    ok = ok and need <= got

    print('   ★老表复现canary:老表总数 = %d(批次11 报的是 33;若不等,说明老表被动过)' % to)
    ok = ok and to == 33

    print('\n' + '=' * 80)
    print('  限:①**测的是"老表相对新表的召回下界"**,不是相对真值的召回;')
    print('     ②新增式来自**我读过的部分**(卷二全 / 卷三全 / 卷四全 / 卷一部分)⇒ **卷一仍可能漏更多**;')
    print('     ③宽式(如「不经」「穿凿」)会带来**假阳**——本件**未做精确率评估**,')
    print('       故新表数字**只用于估计漏了多少,不得当作"裁决处数"的新定值**;')
    print('     ④不判每处裁决是否成立。')
    print('=' * 80)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
