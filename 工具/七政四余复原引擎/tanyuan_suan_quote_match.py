#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理探原》引「陈素庵曰」的**正文比对**:那些话到底出自约言哪一卷?
====================================================================
起因(2026-08-28 蒸馏批次12):批次10 的 `tanyuan_citation_census.py` 发现
**篇题图 ≠ 引文图**(篇题层真诠 16 > 约言 7;引文层约言 19 章 > 真诠 12 章),
当时明写「**定谳须逐章正文比对,本工件不做**」。本工件就做这一步。

线索:探原引素庵的章名——论大运吉凶 / 论流年吉凶 / 论从局 / 论化局 / 论一行得气 /
论两神成象 / 论暗冲暗合 / 六神篇——与**约言卷二「赋二十篇」**的篇名
(行运赋 / 流年赋 / 从局赋 / 化局赋 / 一行得气赋 / 两神成象赋 / 暗冲暗合赋)**逐一对上**。
若成立,则"探原取真诠的篇目框架、取约言的议论"这一读法可由**正文**坐实,
且**约言卷二(此前全未读的一卷)才是探原引素庵的主要来源**。

做什么:
  ① 在探原每一章里,截出「陈素庵曰/云 …」之后的一段(截到下一个明显换人标记或定长);
  ② 与约言 ch004(卷一)/ch005(卷二)/ch006(卷三)/ch007(卷四)分别求**最长公共子串(LCS-substring)**;
  ③ 报每章的**最佳匹配卷**、匹配长度、匹配串;并按卷汇总**分类计数闭合**;
  ④ canary:正/负/翻面/自比/阈值各一。

不做:
  · **不判抄袭方向**(探原晚出是书志年代,不等于逐句皆抄;亦可能同承更前之书);
  · **不做全文对校**——只对「陈素庵曰」引导的引文段;
  · 匹配长度**不是相似度**,长引文天然占优,故**只用来定"出自哪一卷",不用来排名重要性**。

用法: python 工具/七政四余复原引擎/tanyuan_suan_quote_match.py
      python 工具/七政四余复原引擎/tanyuan_suan_quote_match.py --min 8
"""
import argparse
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
VOLS = {'ch004': '卷一 法四十八篇', 'ch005': '卷二 赋二十篇',
        'ch006': '卷三 论四十八篇', 'ch007': '卷四 杂论'}

LEAD = re.compile(r'(陈素庵|素庵老人|素庵先生|素庵)\s*[曰云]\s*[:：]?')
QUOTE_LEN = 400          # 截取引文段的上限字数
PUNCT = '，。；：、？！「」『』（）()《》〈〉“”‘’ \n\r\t'


def strip_punct(s):
    return ''.join(c for c in s if c not in PUNCT)


def lcs_substring(a, b):
    """最长公共子串。★两串均已去标点(不同刻本标点不同,带标点会系统性压低匹配)。"""
    if not a or not b:
        return ''
    prev = [0] * (len(b) + 1)
    best, bend = 0, 0
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            if ai == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best, bend = cur[j], i
        prev = cur
    return a[bend - best:bend]


def load_yueyan():
    out = {}
    for ch in VOLS:
        p = os.path.join(YUEYAN, ch + '.txt')
        if os.path.exists(p):
            out[ch] = strip_punct(io.open(p, encoding='utf-8', errors='replace').read())
    return out


def quotes_in_tanyuan():
    rows = []
    for f in sorted(glob.glob(os.path.join(TANYUAN, 'ch*.txt'))):
        t = io.open(f, encoding='utf-8', errors='replace').read()
        ch = os.path.basename(f)[:-4]
        title = t.splitlines()[0].lstrip('# ').strip() if t.splitlines() else ''
        for m in LEAD.finditer(t):
            seg = t[m.end():m.end() + QUOTE_LEN]
            rows.append((ch, title, m.group(0), seg))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--min', type=int, default=10,
                    help='判为"有出处"的最短匹配字数(默认 10)')
    a = ap.parse_args()

    ye = load_yueyan()
    rows = quotes_in_tanyuan()

    print('=' * 78)
    print('《命理探原》引「陈素庵曰」的正文比对(**只对引文段,不做全文对校**)')
    print('=' * 78)
    print('  探原中「素庵+曰/云」引导处 = %d;约言四卷已载入(去标点后字数 %s)'
          % (len(rows), {k: len(v) for k, v in ye.items()}))
    print('  判定阈值:最长公共子串 >= **%d** 字才算"定位到出处"。' % a.min)

    print('\n① 逐处比对')
    tally = {k: 0 for k in VOLS}
    tally['(未达阈值·未定位)'] = 0
    detail = []
    for ch, title, lead, seg in rows:
        q = strip_punct(seg)
        best_ch, best_s = None, ''
        for k, txt in ye.items():
            s = lcs_substring(q, txt)
            if len(s) > len(best_s):
                best_ch, best_s = k, s
        if len(best_s) >= a.min:
            tally[best_ch] += 1
            verdict = '%s(%s)' % (best_ch, VOLS[best_ch])
        else:
            tally['(未达阈值·未定位)'] += 1
            verdict = '(未定位)'
        detail.append((ch, title, verdict, len(best_s), best_s))
        print('   %s %-14s ← %-22s LCS=%3d  「%s」'
              % (ch, title[:14], verdict, len(best_s), best_s[:34]))

    print('\n② 按卷汇总(**分类计数闭合**)')
    tot = 0
    for k, n in tally.items():
        name = VOLS.get(k, k)
        print('   %-24s %d' % (name, n))
        tot += n
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(rows), tot == len(rows)))
    assert tot == len(rows), 'P2 分类计数不闭合'

    top = max(VOLS, key=lambda k: tally[k])
    print('   ★最多者 = **%s(%s)**,%d 处。' % (top, VOLS[top], tally[top]))
    print('   〔★**不判抄袭方向**:探原(民国)晚于约言(1658)是书志年代,不等于逐句皆抄;')
    print('     亦可能同承更前之书。本工件只回答"这些话与约言哪一卷文本重合最长"。〕')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    s1 = lcs_substring('甲乙丙丁戊己', '丙丁戊')
    print('   ★正canary:LCS(「甲乙丙丁戊己」,「丙丁戊」)= 「%s」(应 丙丁戊)' % s1)
    ok = ok and (s1 == '丙丁戊')

    s2 = lcs_substring('甲乙丙', '壬癸辛')
    print('   ★负canary:两串无公共子串 ⇒ 「%s」长度 %d(应 0)' % (s2, len(s2)))
    ok = ok and (len(s2) == 0)

    s3 = strip_punct('甲，乙。丙；丁')
    print('   ★去标点canary:「甲，乙。丙；丁」⇒「%s」(应 甲乙丙丁)' % s3)
    ok = ok and (s3 == '甲乙丙丁')

    # 翻面:拿约言卷二里**确实存在**的一句当伪引文,必须定位到卷二
    probe = '大运司十载之休咎流年管一岁之穷通'
    bch, bs = None, ''
    for k, txt in ye.items():
        s = lcs_substring(probe, txt)
        if len(s) > len(bs):
            bch, bs = k, s
    print('   ★★翻面canary:已知实存句(卷二流年赋首句)⇒ 定位到 %s,LCS=%d(应 ch005 且 >=10)'
          % (bch, len(bs)))
    ok = ok and (bch == 'ch005' and len(bs) >= 10)

    # 负:构造一句四卷都没有的话,必须落到"未定位"
    fake = '本项目虚构之句绝不见于命理约言任何一卷'
    bs2 = ''
    for txt in ye.values():
        s = lcs_substring(fake, txt)
        if len(s) > len(bs2):
            bs2 = s
    print('   ★★负canary(伪引文):虚构句最长匹配 = %d 字(应 < 阈值 %d)' % (len(bs2), a.min))
    ok = ok and (len(bs2) < a.min)

    print('\n' + '=' * 78)
    print('  限:①只对「素庵+曰/云」引导的段,**未加引导词的暗袭抓不到** ⇒ 系统性低估;')
    print('     ②引文段按定长 %d 字截取,**过长的引文会被截断**,匹配长度因此偏低;' % QUOTE_LEN)
    print('     ③匹配长度**不是相似度**,只用于"出自哪一卷",不可用于排名;')
    print('     ④**不判抄袭方向**;⑤两书刻本用字/标点有差,已去标点但**异体字未归一**。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
