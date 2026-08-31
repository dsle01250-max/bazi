#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理探原》「又云/又曰」的**链式归属解析** —— "又"是谁的又?
================================================================
起因(2026-08-31):上一轮全查只认 `陈素庵曰` 一个键(源文 9 处),
**抓不到 ch084 自己** —— 它用的是「**又云**」。而 `又云/又曰` 在探原里共 **40/40 处**,
是**回指标记**:它本身不带说话人,说话人在**前文**,且**可能跨章**
(ch082/083/084 三章各自只有一个「又云」、章内再无任何具名标记)。

⇒ 本工件做的正是批次22 第③条「**命中词的作用域**」+ 第④条「**同形异义**」:
   `又云` 不是一个"素庵标记",它是一个**需要解先行词**的代词式标记。

算法(逐章顺序扫,链式继承):
  ① 每章按位置列出全部引语标记 `X曰：/X云：`;
  ② **具名标记**(带书名/人名)= 重置当前说话人;
  ③ **`又曰/又云`** = 继承当前说话人(**可跨章**,因探原章即节,顺序连贯);
  ④ ★**`或曰/或云` 不重置** —— 它是**句中修辞**("有人说"),不是出处署名;
  ⑤ 输出:每处 `又云/又曰` 的**解得先行词**、链长、以及**链首在哪一章**;
  ⑥ 对解得先行词为**约言/素庵**者,再与现存约言四卷比 LCS。

canary:①链首具名 canary ②跨章继承 canary(ch084 应解到 ch079)
       ③或曰不重置 canary ④注入式:插一个伪具名标记应截断链 ⑤计数闭合

★**限**(写在前面):链式继承是**一个假设** —— 若原书中间有未被本工件识别的出处标记
(如夹注、双行小字、被 OCR 吞掉的书名号),链就会**串味**。故本工件**同时打印链长**:
**链越长,归属越弱**;并对链长 > 6 的段落**单独标注待人工核**。
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TANYUAN = os.path.join(REPO, '书籍', '命理探原')
YUEYAN = os.path.join(REPO, '书籍', '命理约言')

MARK = re.compile(r'(.{0,10}?)([曰云])：')
ANAPHORA = re.compile(r'^又$')
# ★**回指**(继承说话人,计入归属):只有「又曰/又云」
ANA_INHERIT = re.compile(r'又$')
# ★★**修辞**(既不重置、也**不计入归属**):首版把它们当回指继承,造成两类假象 ——
#   ①「故曰」引的是**格言/原文**(ch153 引的是《滴天髓》「坤元合德机缄通」,不是素庵语);
#   ②「或曰」是"有人说",是行文修辞。
#   ⇒ 它们**不带出处**,把它们算成"某人又说"会让链串味。**留痕不删**。
RHETORIC = re.compile(r'(或|故|盖|然则|夫)$')
PUNCT = re.compile(r'[^一-鿿]')
YUEYAN_SPEAKER = re.compile(r'(命理约言|约言|陈素庵|素庵)')


def norm(s):
    return PUNCT.sub('', s)


def lcs_len(a, b):
    if not a or not b:
        return 0, ''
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
    return best, a[bend - best:bend]


def chapters(d):
    return [(f, io.open(os.path.join(d, f), encoding='utf-8', errors='replace').read())
            for f in sorted(os.listdir(d)) if f.startswith('ch') and f.endswith('.txt')]


def speaker_of(pre):
    """从标记前缀判断说话人;返回 (说话人, 是否重置)"""
    s = pre.strip().strip('。，；、）)』」')
    if RHETORIC.search(s):
        return None, 'rhetoric'                 # 或/故/盖 —— 不重置**且不计入归属**
    if ANA_INHERIT.search(s):
        return None, False                      # 又 —— 不重置,但继承(计入归属)
    # ★**单字书名**:首版写 {2,12},《书》《易》《诗》**匹配不上** ⇒ ch163「《书》云」被当回指,
    #   链从 ch151 一路串到 ch163。**这是本工件第 2 处键形错**(红线 §7.2)。留痕不删。
    m = re.search(r'《([^》]{1,12})》$', s)
    if m:
        return '《%s》' % m.group(1), True
    m = re.search(r'([一-鿿]{2,5})$', s)
    if m:
        return m.group(1), True
    return None, False


def resolve(chs):
    """逐章链式解析;返回 rows=[(章, 位置, 原标记, 解得说话人, 链长, 链首章)]"""
    rows = []
    cur, cur_head, chain = None, None, 0
    for ch, t in chs:
        for m in MARK.finditer(t):
            pre, verb = m.group(1), m.group(2)
            sp, reset = speaker_of(pre)
            raw = (pre + verb + '：').strip()
            if reset is True:
                cur, cur_head, chain = sp, ch, 0
                rows.append((ch, m.start(), raw, sp, 0, ch))
            elif reset == 'rhetoric':
                rows.append((ch, m.start(), raw, None, -1, None))   # ★不计入归属
            else:
                chain += 1
                rows.append((ch, m.start(), raw, cur, chain, cur_head))
    return rows


def main():
    chs = chapters(TANYUAN)
    yy = ''.join(norm(io.open(os.path.join(YUEYAN, f), encoding='utf-8', errors='replace').read())
                 for f in sorted(os.listdir(YUEYAN)) if f.endswith('.txt'))
    rows = resolve(chs)
    print('=' * 86)
    print('探原「又云/又曰」链式归属解析')
    print('=' * 86)
    print('  探原 %d 章;引语标记合计 **%d**' % (len(chs), len(rows)))

    named = [r for r in rows if r[4] == 0]
    anap = [r for r in rows if r[4] > 0]
    rhet = [r for r in rows if r[4] == -1]
    unresolved = [r for r in anap if r[3] is None]
    print('  ① 具名(重置) **%d** + 回指(继承) **%d** + ★修辞(不计归属) **%d** = %d,闭合 %s'
          % (len(named), len(anap), len(rhet), len(named) + len(anap) + len(rhet),
             len(named) + len(anap) + len(rhet) == len(rows)))
    assert len(named) + len(anap) + len(rhet) == len(rows), 'P2 计数不闭合'
    print('     其中**解不出先行词**(全书首个标记之前) = %d' % len(unresolved))

    print('\n② 解得先行词为**约言/素庵**的段落')
    yr = [r for r in rows if r[3] and YUEYAN_SPEAKER.search(r[3])]
    for ch, pos, raw, sp, ln, head in yr:
        print('   %-11s %-14s ← %-12s 链长 %d  链首 %s%s'
              % (ch, raw[:14], sp, ln, head, '  ★链长>6,待人工核' if ln > 6 else ''))
    print('   ⇒ **%d 处**(上一轮只认 `陈素庵曰` 时是 9 处)' % len(yr))

    print('\n③ 这些段落与现存约言四卷的 LCS')
    for ch, pos, raw, sp, ln, head in yr:
        t = dict(chs)[ch]
        nxt = MARK.search(t, pos + len(raw) + 1)
        seg = t[pos + len(raw):(nxt.start() if nxt else min(len(t), pos + 900))]
        n = norm(seg)
        if not n:
            continue
        L, sub = lcs_len(n[:700], yy)
        flag = '★**零级(候选佚文)**' if L < 12 else ''
        print('   %-11s 段 %4d 字  **LCS %3d**  「%s」%s' % (ch, len(n), L, sub[:22], flag))

    print('\n④ 链长分布(★链越长归属越弱)')
    from collections import Counter
    c = Counter(r[4] for r in anap)
    for k in sorted(c):
        print('   链长 %-3d %3d 处%s' % (k, c[k], '  ★' if k > 6 else ''))

    print('\n  ── canary ──')
    ok = True
    d = dict(chs)
    # ①链首具名
    h = [r for r in rows if r[0] == 'ch079.txt' and r[4] == 0]
    print('   ★链首canary:ch079 应有具名标记 ⇒ %s' % ([x[3] for x in h] or '无'))
    ok &= any(x[3] and '约言' in x[3] for x in h)
    # ②跨章继承:ch084 应解到 ch079
    c84 = [r for r in rows if r[0] == 'ch084.txt']
    print('   ★★跨章canary:ch084 解得先行词 = %s,链首 = %s(应为约言/ch079)'
          % ([x[3] for x in c84], [x[5] for x in c84]))
    ok &= bool(c84) and c84[0][3] is not None and '约言' in str(c84[0][3]) and c84[0][5] == 'ch079.txt'
    # ③或曰不重置
    sp3, rs3 = speaker_of('绝终非所宜耳。或')
    print('   ★或曰canary:「…或」⇒ %s(应 rhetoric:不重置**且不计归属**)' % rs3)
    ok &= (rs3 == 'rhetoric')
    sp6, rs6 = speaker_of('，四柱即人之代表。故')
    print('   ★★故曰canary:「…故」⇒ %s(应 rhetoric —— ch153 的「故曰」引的是《滴天髓》原文)' % rs6)
    ok &= (rs6 == 'rhetoric')
    sp7, rs7 = speaker_of('《书》')
    print('   ★★单字书名canary:「《书》」⇒ 说话人=%s 重置=%s(应 《书》/True;首版 {2,12} 漏此式)'
          % (sp7, rs7))
    ok &= (sp7 == '《书》' and rs7 is True)
    # ④注入式:伪具名应截断
    sp4, rs4 = speaker_of('《伪造书名》')
    print('   ★注入canary:「《伪造书名》」⇒ 说话人=%s 重置=%s(应 True,证明具名识别没瞎)' % (sp4, rs4))
    ok &= (rs4 is True)
    # ⑤负canary:纯标点前缀不应造出说话人
    sp5, rs5 = speaker_of('。')
    print('   ★负canary:前缀只有「。」⇒ 说话人=%s 重置=%s(应 None/False)' % (sp5, rs5))
    ok &= (sp5 is None and rs5 is False)

    print('\n' + '=' * 86)
    print('  限:①**链式继承是假设** —— 若原书中间有本工件未识别的出处标记(夹注/双行小字/')
    print('       书名号被 OCR 吞掉),链会**串味**;故同时打印**链长**,★**链越长归属越弱**;')
    print('     ②说话人靠标记**前 10 字**判,长书名或倒装会判错;')
    print('     ③本工件**只解归属,不判引文忠实度**(那是 LCS 那一栏的事);')
    print('     ④「解得为约言」**不等于**该段真出自约言 —— 仍须逐段与约言原文对照。')
    print('=' * 86)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
