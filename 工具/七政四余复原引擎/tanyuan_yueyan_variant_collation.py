#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
探原 ch079–087 × 约言卷一「看X法」**逐篇对校** —— 「墓地」是孤例还是系统现象?
==============================================================================
起因(2026-08-31):批次18 发现探原 ch084 比约言多一条「**墓地**」规则,
当时**两读并列**:(a) 探原增补 /(b) 约言现存本脱文。上一轮我曾用"ch084 特别逐字"
去偏向 (b),**已撤回**(那是键设窄造成的假象)。

本轮换一条**可判别**的路:链式解析已证 **ch079–087 是一条以「《命理约言》云」为链首的转录链**,
且人工核实 ch086/087 与约言「看生时法一/二」**逐字对应(只改首字「看」→「论」)**。
⇒ **九篇一一对应既已确证,探原可作约言现存四卷本的后出转录见证与校勘线索**。

那么可判别的问题是:
  **探原"多出的文字"是只在 ch084 出现一次(孤例),还是九篇里普遍出现(系统现象)?**
  · 若**普遍**,则倾向 (a):探原有增补习惯;
  · 若**只有墓地这一处成规模**,则该处更可能是 (b) 约言脱文 —— 但仍非定谳。

做法:
  ① 取探原 ch079–087 的引文段 与 约言卷一对应九篇;
  ② 去标点归一,做**逐篇 diff**(difflib.SequenceMatcher);
  ③ 分三类计数并闭合:**相同 / 探原独有(insert) / 约言独有(delete) / 双方异文(replace)**;
  ④ 逐篇报「探原独有的最长连续块」,并打印其原文;
  ⑤ ★把「墓地」那一块放回全局分布里看它排第几。

canary:①同文 canary(自己对自己 ⇒ 100% 相同、0 独有)
       ②注入 canary(人为在探原侧插一段 ⇒ 应被报为探原独有且长度正确)
       ③配对 canary(把 ch084 错配到「看生时法一」⇒ 相同率应大跌)
       ④篇题配对表逐条打印(**配错了整个结果就错**,所以必须可见)
"""
import difflib
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TANYUAN = os.path.join(REPO, '书籍', '命理探原')
YUEYAN = os.path.join(REPO, '书籍', '命理约言')

# ★配对表:探原章 → 约言篇题。**这是人写的键,必须打印出来供核**(红线 §7.2)
PAIRS = [
    ('ch079.txt', '看命总法一'),
    ('ch080.txt', '看命总法二'),
    ('ch081.txt', '看用神法'),
    ('ch082.txt', '看生年法一'),   # ★约言作「看生年法一」,首版写「看生年法」靠前缀侥幸匹配上
    ('ch083.txt', '看月令法一'),
    ('ch084.txt', '看月令法二'),
    ('ch085.txt', '看日主法'),
    ('ch086.txt', '看生时法一'),
    ('ch087.txt', '看生时法二'),
]
PUNCT = re.compile(r'[^一-鿿]')
MARK = re.compile(r'(.{0,10}?)([曰云])：')


def norm(s):
    return PUNCT.sub('', s)


def tanyuan_seg(ch):
    t = io.open(os.path.join(TANYUAN, ch), encoding='utf-8', errors='replace').read()
    m = MARK.search(t)
    return norm(t[m.end():] if m else t)


def yueyan_all():
    return ''.join(io.open(os.path.join(YUEYAN, f), encoding='utf-8', errors='replace').read()
                   for f in sorted(os.listdir(YUEYAN)) if f.endswith('.txt'))


# ★★篇题的**实际形态**(看过原文才写的,不是猜的):篇题**独立成行**、前后各一空行。
#   本工件在这里**连栽两次**,都留痕:
#   ①首版只把配对表那 9 个当终止符 ⇒ ch087 的约言侧一路抄到书末(41822 字);
#   ②二版改成通用正则「看X法」⇒ **正文里的「看命大法」「看用神之法」也被当篇题**,ch079 段长变 0。
#   ⇒ 教训同红线 §7.2:**先看文本里篇题长什么样,再写终止符**。
YT = re.compile(r'(?<=\n)[ \t　]*(看[一-鿿]{1,6}法[一二三四]?)[ \t　]*(?=\n)')


def yueyan_seg(y, title, titles):
    """取该篇题(须独立成行)到**下一个独立成行的篇题**之间"""
    m0 = None
    for m in YT.finditer(y):
        if m.group(1) == title:
            m0 = m
            break
    if m0 is None:
        return None
    s = m0.end()
    m1 = YT.search(y, s)
    return norm(y[s:(m1.start() if m1 else len(y))])


def collate(a, b):
    """a=探原 b=约言;返回 (相同, 探原独有, 约言独有, 替换探原侧, 替换约言侧, blocks)"""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    same = ins = dele = repa = repb = 0
    blocks = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            same += i2 - i1
        elif tag == 'insert':
            dele += j2 - j1                      # 只在约言侧有
            blocks.append(('约言独有', j2 - j1, b[j1:j2]))
        elif tag == 'delete':
            ins += i2 - i1                       # 只在探原侧有
            blocks.append(('探原独有', i2 - i1, a[i1:i2]))
        else:
            repa += i2 - i1
            repb += j2 - j1
            blocks.append(('异文', max(i2 - i1, j2 - j1), '%s ⇆ %s' % (a[i1:i2], b[j1:j2])))
    return same, ins, dele, repa, repb, blocks


def main():
    y = yueyan_all()
    titles = [t for _, t in PAIRS]
    print('=' * 88)
    print('探原 ch079–087 × 约言卷一「看X法」逐篇对校')
    print('=' * 88)
    print('  ★配对表(人写的键,逐条打印供核):')
    for ch, ti in PAIRS:
        print('     %-11s ↔ 《命理约言》%s   %s' % (ch, ti, '✓约言中找到' if ti in y else '✗**约言中找不到**'))

    rows, allblocks = [], []
    print('\n① 逐篇计数(★四类闭合:相同 + 探原独有 + 约言独有 + 异文)')
    print('   %-11s %6s %6s %8s %8s %6s  %s' % ('章', '探原字', '约言字', '相同', '探原独有', '约言独有', '相同率'))
    for ch, ti in PAIRS:
        a = tanyuan_seg(ch)
        b = yueyan_seg(y, ti, titles)
        if b is None:
            print('   %-11s **约言侧取不到**' % ch)
            continue
        same, ins, dele, repa, repb, blocks = collate(a, b)
        assert same + ins + repa == len(a), 'P2 探原侧不闭合:%s' % ch
        assert same + dele + repb == len(b), 'P2 约言侧不闭合:%s' % ch
        rate = same / max(len(a), 1)
        rows.append((ch, ti, len(a), len(b), same, ins, dele, rate))
        allblocks += [(ch, t, n, s) for t, n, s in blocks]
        print('   %-11s %6d %6d %8d %8d %6d  **%.1f%%**' % (ch, len(a), len(b), same, ins, dele, 100 * rate))

    print('\n② ★探原独有的连续块(≥8 字),按长度排')
    own = sorted([x for x in allblocks if x[1] == '探原独有' and x[2] >= 8],
                 key=lambda z: -z[2])
    for ch, t, n, s in own[:12]:
        mark = '  ★★**就是「墓地」那条**' if '墓地' in s else ''
        print('   %-11s %3d 字  「%s」%s' % (ch, n, s[:52], mark))
    if not own:
        print('   (无 ≥8 字的探原独有块)')
    print('   ⇒ 探原独有块(≥8字)共 **%d** 处,分布于 %d 章'
          % (len(own), len(set(x[0] for x in own))))

    print('\n③ ★约言独有的连续块(≥8 字)')
    yown = sorted([x for x in allblocks if x[1] == '约言独有' and x[2] >= 8], key=lambda z: -z[2])
    for ch, t, n, s in yown[:8]:
        print('   %-11s %3d 字  「%s」' % (ch, n, s[:52]))
    print('   ⇒ 共 **%d** 处' % len(yown))

    print('\n  ── canary ──')
    ok = True
    a0 = tanyuan_seg('ch084.txt')
    s0, i0, d0, _, _, _ = collate(a0, a0)
    print('   ★同文canary:ch084 对自己 ⇒ 相同 %d/%d、探原独有 %d(应全同、独有 0)' % (s0, len(a0), i0))
    ok &= (s0 == len(a0) and i0 == 0)
    inj = a0[:50] + '甲乙丙丁戊己庚辛壬癸子丑寅卯' + a0[50:]
    s1, i1, d1, _, _, b1 = collate(inj, a0)
    got = max([n for t, n, s in b1 if t == '探原独有'] or [0])
    print('   ★★注入canary:插入 14 字 ⇒ 报出探原独有最长块 %d(应 =14)' % got)
    ok &= (got == 14)
    b_wrong = yueyan_seg(y, '看生时法一', titles)
    s2, _, _, _, _, _ = collate(a0, b_wrong)
    b_right = yueyan_seg(y, '看月令法二', titles)
    s3, _, _, _, _, _ = collate(a0, b_right)
    print('   ★★配对canary:ch084 vs 正确篇 相同 %d;vs 错配篇 相同 %d(错配应大跌)' % (s3, s2))
    ok &= (s3 > s2 * 2)
    print('   ★篇题canary:九篇是否都在约言中找到 = %s' % all(t in y for _, t in PAIRS))
    ok &= all(t in y for _, t in PAIRS)

    print('\n' + '=' * 88)
    print('  限:①**配对表是人写的** —— 配错则全错,故已逐条打印;')
    print('     ②归一去掉全部标点,**标点异文看不见**;')
    print('     ③difflib 的块划分**不是校勘学的异文单位**,长块可能含多处小异;')
    print('     ④「探原独有」只等于「**这个约言本子里没有**」,不等于探原增补 —— ')
    print('       约言现存本已知有删节(韦序/袁序),★**本工件不判孰增孰脱**。')
    print('=' * 88)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
