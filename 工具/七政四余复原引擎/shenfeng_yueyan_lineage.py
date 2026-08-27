#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
神峰通考 ch006 与 命理约言 卷四 的文本承袭度量
==============================================
起因(2026-08-27):核对约言对虚格的裁决时,发现**约言卷四杂论末段**论「六甲趋乾」
与**神峰 ch006 总论子平谬说类**几乎逐句可对,且下一条同为「勾陈得位」。
"像"不算数,故量化。

量两件事(都不解释成因,只报数):
  ① **条目次序**:约言卷四出现的格名序列,是否为神峰 ch006 序列的**保序子序列**(LCS)。
  ② **字面重合**:两书「六甲趋乾」段的字符级最长公共子序列占比。

★★2026-08-27 订正(必读):**出处本来就写在书上**——
  约言卷四该段位于内标题「**附张神峰辟五行诸谬**」之下,即**约言自己声明这是张神峰的**。
  我上一轮先量相似度、没读该段所属的小标题,把已声明的引录写成了"方向不明的雷同",
  还加了"可能同承共同底本"的谨慎语。谨慎语本身不错,但**在已有自述出处时是多余的**。
  ⇒ 本件现在既报重合度,也报**声明出处**(见 ④),两者一起看。
  仍不做:版本校勘(约言所据神峰何本、有无中间本),故不断言"逐字抄自今本神峰"。

用法:
  python 工具/七政四余复原引擎/shenfeng_yueyan_lineage.py
"""
import os
import re
import sys
from difflib import SequenceMatcher

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')

SF = os.path.join(BOOKS, '神峰通考', 'ch006.txt')
YY = os.path.join(BOOKS, '命理约言', 'ch007.txt')

NAMES = ['日贵', '日德', '魁罡', '六壬趋艮', '六甲趋乾', '勾陈得位', '从革']


def seq_in(text, names):
    """按在文中首次出现的位置排序,返回出现的格名序列。"""
    pos = [(text.index(n), n) for n in names if n in text]
    pos.sort()
    return [n for _, n in pos]


def lcs(a, b):
    """保序公共子序列(返回序列本身)。"""
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            dp[i][j] = dp[i + 1][j + 1] + 1 if a[i] == b[j] else max(dp[i + 1][j], dp[i][j + 1])
    out, i, j = [], 0, 0
    while i < m and j < n:
        if a[i] == b[j]:
            out.append(a[i]); i += 1; j += 1
        elif dp[i + 1][j] >= dp[i][j + 1]:
            i += 1
        else:
            j += 1
    return out


def para(text, key, span=200):
    i = text.index(key)
    return re.sub(r'\s+', '', text[i:i + span])


def main():
    sf = open(SF, encoding='utf-8').read()
    yy = open(YY, encoding='utf-8').read()

    print('=' * 76)
    print('神峰通考 ch006  ×  命理约言 卷四(ch007)  文本承袭度量')
    print('=' * 76)

    a = seq_in(sf, NAMES)
    b = seq_in(yy, NAMES)
    common = lcs(a, b)
    print('\n① 条目次序')
    print('   神峰 ch006 :', ' → '.join(a))
    print('   约言 卷四  :', ' → '.join(b))
    print('   保序公共子序列(LCS)= %d 项:%s' % (len(common), ' → '.join(common)))
    print('   占约言侧 %d/%d = %.0f%%' % (len(common), len(b), 100.0 * len(common) / max(1, len(b))))
    only_sf = [n for n in a if n not in b]
    only_yy = [n for n in b if n not in a]
    print('   仅神峰有:%s / 仅约言有:%s ⇒ 闭合 %s'
          % (only_sf or '—', only_yy or '—',
             len(common) + len(only_yy) == len(b)))
    assert len(common) + len(only_yy) == len(b), 'P2 次序分类不闭合'

    print('\n② 「六甲趋乾」段字面重合')
    pa, pb = para(sf, '六甲趋乾'), para(yy, '六甲趋乾')
    sm = SequenceMatcher(None, pa, pb)
    ratio = sm.ratio()
    blocks = [pa[i:i + s] for i, _, s in sm.get_matching_blocks() if s >= 4]
    print('   神峰段(%d字):%s' % (len(pa), pa[:60] + '…'))
    print('   约言段(%d字):%s' % (len(pb), pb[:60] + '…'))
    print('   相似度 = %.3f' % ratio)
    print('   ≥4 字连续公共块 %d 个:' % len(blocks))
    for blk in blocks:
        print('     「%s」' % blk)

    print('\n③ 对照基线(同书内不相关段落,看这个相似度算不算高)')
    base_a = para(sf, '日贵格')
    base_b = para(yy, '禄命之学')
    r0 = SequenceMatcher(None, base_a, base_b).ratio()
    print('   神峰「日贵格」段 vs 约言卷四开篇「禄命之学」段 相似度 = %.3f' % r0)
    print('   ⇒ 目标段 %.3f **对比基线 %.3f**' % (ratio, r0))

    # ── canary ──
    print('\n  ── canary ──')
    c_same = SequenceMatcher(None, pa, pa).ratio()
    c_diff = SequenceMatcher(None, pa, '完全无关的一段文字用来做负对照' * 6).ratio()
    print('   ★正canary:同一段自比 ⇒ %.3f(应=1.000)' % c_same)
    print('   ★负canary:与无关文本比 ⇒ %.3f(应≈0)' % c_diff)
    l1 = lcs(['a', 'b', 'c'], ['a', 'c'])
    l2 = lcs(['a', 'b', 'c'], ['c', 'a'])
    print('   ★LCS保序canary:[a,b,c]×[a,c] ⇒ %s(应 [a,c]);[a,b,c]×[c,a] ⇒ %s(应长度1)'
          % (l1, l2))
    ok = (abs(c_same - 1.0) < 1e-9) and (c_diff < 0.25) and (l1 == ['a', 'c']) and (len(l2) == 1)

    # ── ④ 声明出处(★这一条比相似度更直接) ──
    tag = '附张神峰辟五行诸谬'
    print('\n④ 约言自述出处(★比相似度更直接)')
    if tag in yy:
        i, j = yy.index(tag), yy.index('六甲趋乾')
        print('   卷四含内标题「%s」,自该处至卷末 %d 字' % (tag, len(yy) - i))
        print('   「六甲趋乾」段位于该附录**之内**:%s' % (j > i))
        print('   ⇒ **约言自己声明该段出自张神峰**,来源不必靠相似度反推。')
    else:
        print('   未见「%s」内标题(若换本须重核)' % tag)

    print('\n' + '=' * 76)
    print('  限:①相似度只是**佐证**,真正的出处依据是 ④ 的自述内标题;'
          '②未做版本校勘(约言所据神峰何本、有无中间本),故不断言「逐字抄自今本神峰」;'
          '③difflib 按字符计,**不是语义相似**;④单段样本,不足以推及全书关系。')
    print('=' * 76)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
