#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
核袁树珊自陈的「选是书最精湛者,**一十九篇**以应之」——探原到底选了约言几篇?
================================================================================
起因(2026-08-28 蒸馏批次15):读《精选命理约言》**袁序**(ch003)发现一条直接自陈:
  「岁丙寅(1926),海上文化书局索珊《命理探原》增订稿,**遂选是书最精湛者,一十九篇以应之**。」
而批次10 的 `tanyuan_citation_census.py` 机械数得「陈素庵见于**19 章**」。
★两个 19 看着一样,但**口径不同**(**篇** vs **章**),**不得直接等同** —— 故本工件去核。

与批次12 `tanyuan_suan_quote_match.py` 的差别(那件已知的两条限,这件都补上):
  ① 那件**只抓「素庵+曰/云」**;本件**同时抓书名引导**(《命理约言》云 / 约言云)
     —— 因为 ch061 正是用书名引导而被漏掉(批次14 坐实);
  ② 那件只报**卷**;本件把匹配位置**映射到约言的篇题**,才能数"几篇"。

做什么:
  ① 在探原全书找出所有由「素庵」或「命理约言/约言」引导的段;
  ② 每段与约言四卷求最长公共子串,记下**匹配在约言中的位置**;
  ③ 位置 → **最近前置篇题**(约言篇题为独立短行);
  ④ 报**去重后的篇数**,与自陈的 19 比;分类计数闭合;
  ⑤ canary:正/负/翻面/篇题定位/书名引导各一。

不做:
  · **不判"19 篇"是否就是这一批**——袁序说的是 1926 年增订稿,
    仓库本探原是**后出的本子**,篇数可能已变;
  · 不判抄袭方向;不做全文对校。

用法: python 工具/七政四余复原引擎/tanyuan_yueyan_19pian_check.py
"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')
TANYUAN = os.path.join(BOOKS, '命理探原')
YUEYAN = os.path.join(BOOKS, '命理约言')
VOLS = {'ch004': '卷一', 'ch005': '卷二', 'ch006': '卷三', 'ch007': '卷四'}

LEAD = re.compile('(素庵老人|素庵先生|陈素庵|素庵)\\s*[曰云]|《命理约言》\\s*[云曰]|《约言》\\s*[云曰]')
QLEN = 420
MINLCS = 10
PUNCT = set('，。；：、？！「」『』（）()《》〈〉“”‘’ ') | {chr(10), chr(13), chr(9)}
TITLE_RE = re.compile('(?m)^[ \t]*([^\\s，。？！；：、,.?;:]{2,12})[ \t]*\n')


def strip_keep(s):
    """去标点,同时返回 去标点后下标 -> 原文下标 的映射(定位篇题要用原文下标)。"""
    out, mp = [], []
    for i, c in enumerate(s):
        if c not in PUNCT:
            out.append(c)
            mp.append(i)
    return ''.join(out), mp


def lcs_with_pos(a, b):
    """最长公共子串,并返回它在 b 中的结束下标。"""
    if not a or not b:
        return '', -1
    prev = [0] * (len(b) + 1)
    best, bend_b = 0, 0
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            if ai == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best, bend_b = cur[j], j
        prev = cur
    return b[bend_b - best:bend_b], bend_b


def title_before(raw, pos):
    best = '(无篇题)'
    for m in TITLE_RE.finditer(raw[:pos]):
        s = m.group(1)
        if s.startswith('#'):
            continue
        best = s
    return best


def main():
    ye_raw, ye_clean, ye_map = {}, {}, {}
    for ch in VOLS:
        p = os.path.join(YUEYAN, ch + '.txt')
        raw = io.open(p, encoding='utf-8', errors='replace').read()
        ye_raw[ch] = raw
        ye_clean[ch], ye_map[ch] = strip_keep(raw)

    segs = []
    for f in sorted(glob.glob(os.path.join(TANYUAN, 'ch*.txt'))):
        t = io.open(f, encoding='utf-8', errors='replace').read()
        ch = os.path.basename(f)[:-4]
        title = t.splitlines()[0].lstrip('# ').strip() if t.splitlines() else ''
        for m in LEAD.finditer(t):
            segs.append((ch, title, m.group(0), t[m.end():m.end() + QLEN]))

    print('=' * 80)
    print('核袁序自陈「选是书最精湛者,**一十九篇**以应之」')
    print('=' * 80)
    print('  探原中由「素庵」或「《命理约言》云」引导的段 = **%d** 处' % len(segs))
    print('  (批次12 只抓「素庵+曰/云」得 16 处;本件加书名引导,故多出若干)')

    print('\n① 逐处定位到约言的**篇**')
    rows = []
    for ch, title, lead, seg in segs:
        q, _ = strip_keep(seg)
        best = ('', -1, None)
        for k in VOLS:
            s, endb = lcs_with_pos(q, ye_clean[k])
            if len(s) > len(best[0]):
                best = (s, endb, k)
        s, endb, k = best
        if len(s) >= MINLCS and k:
            raw_pos = ye_map[k][max(0, endb - len(s))]
            pian = title_before(ye_raw[k], raw_pos)
            rows.append((ch, title, VOLS[k], pian, len(s)))
            print('   %s %-16s ← %s·%-14s LCS=%3d' % (ch, title[:16], VOLS[k], pian[:14], len(s)))
        else:
            rows.append((ch, title, '—', '(未定位)', len(s)))
            print('   %s %-16s ← %-20s LCS=%3d' % (ch, title[:16], '(未定位)', len(s)))

    print('\n② ★去重后的**篇**数')
    pians = sorted({(r[2], r[3]) for r in rows if r[3] != '(未定位)'})
    for v, p in pians:
        chs = [r[0] for r in rows if r[2] == v and r[3] == p]
        print('   %-4s %-16s ← 探原 %s' % (v, p, ' '.join(chs)))
    print('   ⇒ **去重后 %d 篇**;袁序自陈 **19 篇**;差 **%+d**'
          % (len(pians), len(pians) - 19))
    nloc = sum(1 for r in rows if r[3] == '(未定位)')
    print('   分类计数闭合:已定位 %d + 未定位 %d = %d,应为 %d,闭合 %s'
          % (len(rows) - nloc, nloc, len(rows), len(segs), len(rows) == len(segs)))
    assert len(rows) == len(segs), 'P2 分类计数不闭合'

    print('\n③ ★怎么读这个数(不许把两个 19 直接等同)')
    print('   · 袁序说的是 **1926 年增订稿**选入 19 篇;仓库本探原是**后出本**,篇数可能已变;')
    print('   · 本件只抓**带引导词**者,**未加引导的暗袭抓不到** ⇒ **系统性低估**;')
    print('   · 一篇约言可被探原**分拆到多章**(见①的多对一),故"章数"与"篇数"本就不同;')
    print('   · 「最近前置篇题」是**启发式**:约言卷二赋题为独立短行较可靠,')
    print('     卷一/卷三长篇内部多处会全归同一篇题。')
    print('   ⇒ 故本件的结论只能是:**去重后 %d 篇,与自陈 19 篇属同一量级**,' % len(pians))
    print('     **不足以坐实"就是那 19 篇"**;要坐实须拿 1926 年增订本逐篇对。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    s1, _ = lcs_with_pos('甲乙丙丁戊', '丙丁戊')
    print('   ★LCS正canary:「甲乙丙丁戊」vs「丙丁戊」⇒「%s」(应 丙丁戊)' % s1)
    ok = ok and s1 == '丙丁戊'

    s2, _ = lcs_with_pos('甲乙丙', '壬癸辛')
    print('   ★LCS负canary:无公共 ⇒ 长度 %d(应 0)' % len(s2))
    ok = ok and len(s2) == 0

    c, mp = strip_keep('甲，乙。丙')
    print('   ★映射canary:「甲，乙。丙」去标点=「%s」,「丙」原下标=%d(应 甲乙丙 / 4)' % (c, mp[2]))
    ok = ok and c == '甲乙丙' and mp[2] == 4

    probe = '大运司十载之休咎流年管一岁之穷通'
    bs, be, bk = '', -1, None
    for k in VOLS:
        s, e = lcs_with_pos(probe, ye_clean[k])
        if len(s) > len(bs):
            bs, be, bk = s, e, k
    rp = ye_map[bk][max(0, be - len(bs))]
    pn = title_before(ye_raw[bk], rp)
    print('   ★★翻面canary:已知实存句(卷二流年赋首句)⇒ %s·%s(应 ch005/流年赋)' % (bk, pn))
    ok = ok and bk == 'ch005' and pn == '流年赋'

    has61 = any(r[0] == 'ch061' for r in rows)
    print('   ★★书名引导canary:ch061(用「《命理约言》云」引导,批次12 漏掉的那章)⇒ 本件是否抓到 = %s(应 True)'
          % has61)
    ok = ok and has61

    print('\n' + '=' * 80)
    print('  限:①只抓带引导词者 ⇒ **系统性低估**;②篇题定位为启发式;')
    print('     ③**不判"19 篇"就是这一批**(版本不同);④不判抄袭方向;⑤未做异体字归一。')
    print('=' * 80)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
