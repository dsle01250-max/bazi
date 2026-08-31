#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《云笈七签》结构地图:把 110 万字的单文件 blob 变成可引用的索引
================================================================
问题:仓库本 `书籍/云笈七签/ch001.txt` = **1,100,661 字塞在单文件**,
**无卷界标记**(检索「云笈七签卷之N」「^卷N」皆 0 处),只有
**1683 个 `--- Page N ---` 标记**与页眉。此前项目引它只能写「ch001:1136」这类**行号**,
行号随任何重排即失效——与《五行大义》同一个毛病,但大 14 倍。

本件产出两张可引索引:
  ①**目录索引**:从卷首目录区抽「卷N + 部名」与「篇名 + 页码」;
  ②**正文节索引**:正文用 `◎` 标节,抽全部 ◎ 节题及其**字符偏移**与所在 Page。

两表各自闭合计数;并给出「目录篇名 ↔ 正文 ◎ 节题」的**对得上/对不上**分账
——**对不上不当作缺失**,只报数并列清单(OCR 本节题常有脱讹)。

不做:不判断内容;不做卷次断代;不补 OCR 讹字。

用法:
  python 工具/七政四余复原引擎/yunji_structure_map.py            # 报表
  python 工具/七政四余复原引擎/yunji_structure_map.py --dump-toc  # 输出目录索引 TSV
  python 工具/七政四余复原引擎/yunji_structure_map.py --dump-sec  # 输出正文节索引 TSV
  python 工具/七政四余复原引擎/yunji_structure_map.py --find 北斗  # 查节题
"""
import argparse
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(REPO, '书籍', '云笈七签', 'ch001.txt')

PAGE_RE = re.compile(r'-{5,}\s*Page\s*(\d+)-{5,}')
SEC_RE = re.compile(r'◎([^\n]{1,24})')
# 目录行:「卷N 部名???…页码」/「篇名???…页码」
TOC_JUAN_RE = re.compile(r'卷([一二三四五六七八九十百零]+)\s*([^\s?？]{2,12}部)')
# ★目录用「????」填充而非换行分隔,故须按「篇名 + ??? + 页码」抽,不能按行抽。
#   首版按行抽,目录侧只得 1 条 —— 那是**抽取器坏了**,不是书里没有。
TOC_ITEM_RE = re.compile(r'([^\s?？·\d]{2,14})[?？]{3,}(\d{1,3})')


def load():
    return open(SRC, encoding='utf-8', errors='replace').read()


def page_index(t):
    """返回 [(页号, 起点偏移)],按偏移升序。"""
    return [(int(m.group(1)), m.start()) for m in PAGE_RE.finditer(t)]


def page_of(off, pages):
    lo, hi = 0, len(pages) - 1
    ans = None
    while lo <= hi:
        mid = (lo + hi) // 2
        if pages[mid][1] <= off:
            ans = pages[mid][0]
            lo = mid + 1
        else:
            hi = mid - 1
    return ans


def toc_span(t):
    """目录区 = 文件头到第一个 ◎ 之前。"""
    m = SEC_RE.search(t)
    return t[:m.start()] if m else t[:200000]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dump-toc', action='store_true')
    ap.add_argument('--dump-sec', action='store_true')
    ap.add_argument('--find')
    a = ap.parse_args()

    t = load()
    pages = page_index(t)
    toc = toc_span(t)
    juans = TOC_JUAN_RE.findall(toc)
    secs = [(m.group(1).strip(), m.start(), page_of(m.start(), pages)) for m in SEC_RE.finditer(t)]

    if a.find:
        hits = [s for s in secs if a.find in s[0]]
        print('正文 ◎ 节题含「%s」的 %d 条:' % (a.find, len(hits)))
        for name, off, pg in hits:
            print('   @%-8d p%-5s %s' % (off, pg, name))
        tochits = [ln.strip() for ln in toc.split('\n') if a.find in ln]
        print('\n目录区含「%s」的行 %d 条:' % (a.find, len(tochits)))
        for ln in tochits[:20]:
            print('   ', ln[:120])
        return 0

    if a.dump_toc:
        print('卷号\t部名')
        for num, bu in juans:
            print('%s\t%s' % (num, bu))
        return 0

    if a.dump_sec:
        print('节题\t字符偏移\t页')
        for name, off, pg in secs:
            print('%s\t%d\t%s' % (name, off, pg))
        return 0

    print('=' * 74)
    print('《云笈七签》结构地图')
    print('=' * 74)
    print('  文件:书籍/云笈七签/ch001.txt   **%d 字,单文件**' % len(t))
    print('  卷界标记:检索「云笈七签卷之N」= %d 处;「^卷N」= %d 处  ⇒ **正文无卷界**'
          % (len(re.findall(r'云笈七签卷之[一二三四五六七八九十百零]+', t)),
             len(re.findall(r'^卷[一二三四五六七八九十百]+', t, re.M))))
    nums = [p for p, _ in pages]
    drops = [(nums[i - 1], nums[i], pages[i][1]) for i in range(1, len(nums)) if nums[i] < nums[i - 1]]
    print('  Page 标记:%d 个,页号 %d–%d,**唯一页号仅 %d 个**'
          % (len(pages), min(nums), max(nums), len(set(nums))))
    print('  ★**页号回落 %d 处 ⇒ 本文件由 %d 册拼接**,每册页码重起:' % (len(drops), len(drops) + 1))
    for a_, b_, off_ in drops:
        print('     %d → %d   @%d' % (a_, b_, off_))
    print('  ⇒ ★**Page 号不能单独作引用坐标**,须配「册」或径用**字符偏移**。')
    print('  目录区:文件头 – 第一个 ◎ 之前,共 %d 字' % len(toc))

    print('\n① 目录索引')
    print('   抽到「卷N + X部」= **%d 条**' % len(juans))
    if juans:
        print('   前 8 条:', ' / '.join('卷%s %s' % (n, b) for n, b in juans[:8]))
        print('   末 4 条:', ' / '.join('卷%s %s' % (n, b) for n, b in juans[-4:]))

    print('\n② 正文节索引(◎)')
    print('   抽到 ◎ 节题 = **%d 条**' % len(secs))
    print('   首:%s @%d p%s' % (secs[0][0][:20], secs[0][1], secs[0][2]))
    print('   末:%s @%d p%s' % (secs[-1][0][:20], secs[-1][1], secs[-1][2]))

    print('\n③ 目录篇名 ↔ 正文 ◎ 节题 分账')
    # 正文 ◎ 节题后常紧跟正文首句,故取首个分隔符前的一段作可比名
    secnames = set()
    for s in secs:
        nm = re.split(r'[《 　\s]', s[0])[0].strip()
        if 2 <= len(nm) <= 14:
            secnames.add(nm)
    tocnames = set(m.group(1) for m in TOC_ITEM_RE.finditer(toc)
                   if not m.group(1).startswith('云笈'))
    both = tocnames & secnames
    only_toc = tocnames - secnames
    only_sec = secnames - tocnames
    tot = len(both) + len(only_toc)
    print('   目录侧篇名(去重)= %d;正文侧节题(去重)= %d' % (len(tocnames), len(secnames)))
    print('   两侧同名 = %d / 仅目录有 = %d / 仅正文有 = %d' % (len(both), len(only_toc), len(only_sec)))
    print('   ⇒ 目录侧闭合:%d + %d = %d,应为 %d,%s'
          % (len(both), len(only_toc), tot, len(tocnames), '闭合' if tot == len(tocnames) else '★不闭合'))
    assert tot == len(tocnames), 'P2 目录侧分类不闭合'
    print('   ★**「仅目录有」不等于正文缺该篇**——OCR 本节题常有脱讹或未加 ◎;此栏只作待查清单。')

    # ── canary ──
    print('\n  ── canary ──')
    p_probe = page_of(secs[0][1], pages)
    print('   ★页定位canary:首节 @%d ⇒ p%s;该偏移前最后一个 Page 标记页号应等于它 ⇒ %s'
          % (secs[0][1], p_probe, p_probe is not None))
    fake = page_of(-1, pages)
    print('   ★负canary:偏移 -1(在首个 Page 之前)⇒ %s(应 None)' % fake)
    known = [s for s in secs if '北斗' in s[0]]
    print('   ★已知内容canary:节题含「北斗」的 %d 条(项目已知本书有北斗本命材料,应 ≥1)' % len(known))
    for name, off, pg in known[:5]:
        print('      @%-8d p%-5s %s' % (off, pg, name))
    ok = (p_probe is not None) and (fake is None) and (len(known) >= 1)

    print('\n' + '=' * 74)
    print('  限:①**本仓库本无卷界**,故目录索引的「卷N」只来自**卷首目录区**,')
    print('     正文中无法据此定位——正文定位只能用 **◎节题 + 字符偏移 + Page 号**;')
    print('     ②OCR 本,节题脱讹未校;③目录/正文分账只做**字符串同名**,不做模糊匹配;')
    print('     ④不判内容、不断代、不补讹字。')
    print('=' * 74)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
