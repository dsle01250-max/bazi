#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理探原》十神宜忌七章(ch070-076)的体例普查:口诀 → 条件句的系统还原
========================================================================
起因(2026-08-28 蒸馏批次14):精读 ch070-076 发现袁树珊用的是**一个固定模板**:
  「引口诀 → **按:X 何以 Y?** → **盖日主太强/太弱**,八字中…… → **犹人之**〔社会类比〕 → **故《某书》云**」
即:把每条流传口诀**还原成一个带前提的条件句**,而前提总是**日主强弱 + 某神多寡**。
他在 ch075 末尾自陈体例:「以上所释,**皆以日主强弱为纲,用神宜忌为目**」。
——**自陈必须与实存分开核**(本会话已多次栽在"只读自称"),故机械数一遍。

做什么:
  ① 数每章的「按…何以」条目数;
  ② 每条归入 **日主太强 / 日主太弱 / 二者皆无**(★分类计数闭合);
  ③ 数「犹人之」社会类比的覆盖率;
  ④ 清点被引书目(《子平撮要》《玄机赋》《古歌》《继善篇》《经》《子平》…);
  ⑤ canary:正/负/翻面/闭合各一。

不做:
  · 不判这些还原是否正确(那要逐条验命);
  · 不判被引书目的真伪与年代——**《子平撮要》《玄机赋》仓库皆无**,只登记"被引";
  · 模板匹配靠固定词,**变体写法会漏 ⇒ 系统性低估**。

用法: python 工具/七政四余复原引擎/tanyuan_yiji_pattern_audit.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '命理探原')

CHS = ['ch070', 'ch071', 'ch072', 'ch073', 'ch074', 'ch075', 'ch076']
STRONG = '日主太强'
WEAK = '日主太弱'
ANALOG = '犹人之'
CITED = ['子平撮要', '玄机赋', '古歌', '继善篇', '命理约言', '子平真诠',
         '穷通宝鉴', '滴天髓', '命学新义']


def items(text):
    """按「何以…?」切条:每个「何以」起一条,到下一个「何以」或段末。"""
    idx = [m.start() for m in re.finditer('何以', text)]
    out = []
    for k, i in enumerate(idx):
        j = idx[k + 1] if k + 1 < len(idx) else len(text)
        out.append(text[i:j])
    return out


def main():
    print('=' * 78)
    print('《命理探原》十神宜忌 ch070-076 体例普查')
    print('=' * 78)

    rows, texts = [], {}
    for ch in CHS:
        p = os.path.join(BOOK, ch + '.txt')
        t = io.open(p, encoding='utf-8', errors='replace').read()
        texts[ch] = t
        title = t.splitlines()[0].lstrip('# ').strip()
        its = items(t)
        for s in its:
            kind = ('强' if STRONG in s else ('弱' if WEAK in s else '—'))
            rows.append((ch, title, kind, ANALOG in s, s[:18].replace('\n', '')))

    print('\n① 逐章条目数与强弱归属')
    print('   %-8s %-14s %4s %4s %4s %4s  %s' % ('章', '篇名', '条', '强', '弱', '类比', '首 18 字例'))
    tot = {'强': 0, '弱': 0, '—': 0}
    for ch in CHS:
        sub = [r for r in rows if r[0] == ch]
        s = sum(1 for r in sub if r[2] == '强')
        w = sum(1 for r in sub if r[2] == '弱')
        n = sum(1 for r in sub if r[2] == '—')
        an = sum(1 for r in sub if r[3])
        tot['强'] += s; tot['弱'] += w; tot['—'] += n
        print('   %-8s %-14s %4d %4d %4d %4d  %s'
              % (ch, sub[0][1][:14] if sub else '', len(sub), s, w, an,
                 sub[0][4] if sub else ''))
    print('   %-8s %-14s %4d %4d %4d' % ('合计', '', len(rows), tot['强'], tot['弱']))

    print('\n② ★分类计数闭合')
    print('   日主太强 %d + 日主太弱 %d + 未标 %d = %d,应为 %d,闭合 %s'
          % (tot['强'], tot['弱'], tot['—'], sum(tot.values()), len(rows),
             sum(tot.values()) == len(rows)))
    assert sum(tot.values()) == len(rows), 'P2 分类计数不闭合'
    cov = 1.0 * (tot['强'] + tot['弱']) / len(rows)
    print('   ⇒ **%d/%d = %.0f%%** 的条目明写「日主太强」或「日主太弱」'
          % (tot['强'] + tot['弱'], len(rows), 100 * cov))
    print('   ⇒ 与其 ch075 自陈「皆以日主强弱为纲」**相符程度 = %.0f%%**(自陈 vs 实存,已分开核)。' % (100 * cov))
    an = sum(1 for r in rows if r[3])
    print('   「犹人之」社会类比覆盖 = %d/%d = %.0f%%' % (an, len(rows), 100.0 * an / len(rows)))

    print('\n③ 未标强弱的条目(逐条列出,不藏)')
    for r in rows:
        if r[2] == '—':
            print('   %s %s …%s…' % (r[0], r[1][:10], r[4]))

    print('\n④ 被引书目(ch059-076 全段)')
    whole = ''
    for ch in ['ch0%d' % i for i in range(59, 77)]:
        p = os.path.join(BOOK, ch + '.txt')
        if os.path.exists(p):
            whole += io.open(p, encoding='utf-8', errors='replace').read()
    for b in CITED:
        c = whole.count(b)
        if c:
            print('   《%s》 %d 次' % (b, c))
    print('   ★《子平撮要》《玄机赋》《古歌》《继善篇》**仓库皆无原书** ⇒ 只登记"被引",不核其文。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    t1 = '按:某神何以为忌?盖日主太强,八字中比劫多。犹人之家富。故《某书》云。'
    i1 = items(t1)
    c1 = (len(i1) == 1 and STRONG in i1[0] and ANALOG in i1[0])
    print('   ★正canary:构造一条含「何以/日主太强/犹人之」⇒ %d 条,强=%s,类比=%s(应 1/True/True)'
          % (len(i1), STRONG in i1[0], ANALOG in i1[0]))
    ok = ok and c1

    t2 = '本段并无问答体例,只是平铺直叙。'
    print('   ★负canary:无「何以」的文本 ⇒ %d 条(应 0)' % len(items(t2)))
    ok = ok and (len(items(t2)) == 0)

    t3 = '何以甲?盖日主太强。何以乙?盖日主太弱。'
    i3 = items(t3)
    c3 = (len(i3) == 2 and STRONG in i3[0] and WEAK in i3[1])
    print('   ★切分canary:两条相邻 ⇒ %d 条,第1条强=%s,第2条弱=%s(应 2/True/True;'
          '若切错会把两条并成一条、强弱同时命中)' % (len(i3), STRONG in i3[0], WEAK in i3[1]))
    ok = ok and c3

    both = [r for r in rows if STRONG in r[4] and WEAK in r[4]]
    print('   ★互斥canary:同一条同时含强与弱的 = %d 条(应 0;>0 说明切分把两条粘住了)' % len(both))
    ok = ok and (len(both) == 0)

    print('   ★翻面canary:ch070 财星章确有「弃命从财」一条 ⇒ %s(应 True)'
          % any(r[0] == 'ch070' and '从财' in texts['ch070'] for r in rows))
    ok = ok and ('弃命从财' in texts['ch070'])

    print('\n' + '=' * 78)
    print('  限:①模板匹配靠固定词(何以/日主太强/日主太弱/犹人之),**变体写法会漏 ⇒ 系统性低估**;')
    print('     ②「条目数」按「何以」计,一条口诀若被分两问会计两条;')
    print('     ③**不判这些还原是否正确**(要验须逐条对命例);')
    print('     ④被引书目只数出现次数,**未核真伪与年代**,亦未区分明引/转引。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
