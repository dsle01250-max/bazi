#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理探原》篇目来源对账:它的篇题从哪几本书来?
================================================
起因(2026-08-28 蒸馏 D5):翻探原 208 章篇目,发现三段明显的"改字重出":
  · ch079-087「**论**命总法一二/**论**用神法/**论**生年法/**论**月令法一二/**论**日主法/**论**生时法一二」
    ↔ 命理约言卷一「**看**命总法一二/**看**用神法/…」——**只改首字**;
  · ch088-093、ch144-147「四吉神能破格/四凶神能成格/用神因成得败因败得成/用神配气候得失/
    用神成败救应/外格用舍/时说拘泥格局/杂格/星辰无关格局」↔ **子平真诠**篇题;
  · ch153-162「三才/体用/刚柔/顺逆/寒暖/燥湿/清浊/真假/形象/方局」↔ **滴天髓**篇题。
"像"不算数,故机械对。

做什么:
  把探原 208 章篇题**归一化**(去「论」「看」前缀、去括注、去序号),
  与四本前书(命理约言/子平真诠/滴天髓/神峰通考)的篇题集合求交,
  逐本报命中数,并给**四分类闭合**:命中约言 / 命中真诠 / 命中滴天髓 / 命中神峰 / 均未命中。
  ★一个篇题可能命中多本(前书之间本就互抄),故先报**逐本命中**,再报**归属唯一化**后的闭合。

不做:不判断谁抄谁(探原晚出是书志年代,不等于逐篇皆抄);不做正文比对(**只对篇题**)。

用法:
  python 工具/七政四余复原引擎/tanyuan_title_lineage.py
  python 工具/七政四余复原引擎/tanyuan_title_lineage.py --show 用神
"""
import argparse
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')

TARGET = '命理探原'
SOURCES = ['命理约言', '子平真诠', '滴天髓', '神峰通考']

CN_ORD = '一二三四五六七八九十'

# ★样板章须排除:每本书都有 ch001「简介」、ch002「版权信息页」,
#   不排会造成假阳(首版即把「简介」算作探原命中滴天髓/神峰各一条)。
BOILER = {'简介', '版权信息页', '版权信息', '目录', '封面'}


def norm(title):
    """归一:去序号/括注/首字动词/卷次前缀。"""
    s = title.strip()
    s = re.sub(r'^第?[一二三四五六七八九十百]+[、.．]\s*', '', s)   # 「三十七、」
    s = re.sub(r'^卷[一二三四五六七八九十百]+\s*', '', s)
    s = re.sub(r'[（(【][^）)】]*[）)】]', '', s)                    # 去括注
    s = re.sub(r'[一二三四五六七八九十]+$', '', s)                   # 去尾序号「法一」「法二」
    s = re.sub(r'^(论|看|附)\s*', '', s)                            # 去动词前缀
    return s.strip()


def titles_of(book):
    out = {}
    d = os.path.join(BOOKS, book)
    if not os.path.isdir(d):
        return out
    for f in sorted(glob.glob(os.path.join(d, 'ch*.txt'))):
        t = open(f, encoding='utf-8', errors='replace').read()
        first = t.splitlines()[0].lstrip('# ').strip() if t.splitlines() else ''
        n = norm(first)
        if 2 <= len(n) <= 16 and n not in BOILER:
            out.setdefault(n, []).append(os.path.basename(f)[:-4])
    return out


def yueyan_titles():
    """约言篇题不在 chNNN 首行,而是卷内短行,单独抽。"""
    out = {}
    for ch in ('ch004', 'ch005', 'ch006', 'ch007'):
        p = os.path.join(BOOKS, '命理约言', ch + '.txt')
        if not os.path.exists(p):
            continue
        lines = open(p, encoding='utf-8', errors='replace').read().splitlines()
        vt = lines[0].lstrip('# ').strip()
        for ln in lines[1:]:
            s = ln.strip()
            if not s or len(s) > 12 or s == vt:
                continue
            n = norm(s)
            if 2 <= len(n) <= 16 and n not in BOILER:
                out.setdefault(n, []).append(ch)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--show')
    a = ap.parse_args()

    tgt = titles_of(TARGET)
    src = {}
    for b in SOURCES:
        src[b] = yueyan_titles() if b == '命理约言' else titles_of(b)

    if a.show:
        print('探原侧含「%s」的归一篇题:' % a.show)
        for n, chs in tgt.items():
            if a.show in n:
                hit = [b for b in SOURCES if n in src[b]]
                print('   %-16s %s   ← 命中: %s' % (n, chs, hit or '—'))
        return 0

    print('=' * 76)
    print('《命理探原》篇目来源对账(**只对篇题,不对正文**)')
    print('=' * 76)
    print('  探原归一篇题 %d 条(原 208 章)' % len(tgt))
    for b in SOURCES:
        print('  %-8s 归一篇题 %d 条' % (b, len(src[b])))

    print('\n① 逐本命中(一题可命中多本)')
    per = {}
    for b in SOURCES:
        hits = [n for n in tgt if n in src[b]]
        per[b] = set(hits)
        print('   命中《%s》= **%d** 条' % (b, len(hits)))
        print('      例:', ' / '.join(sorted(hits)[:8]))

    print('\n② 归属唯一化后的四分类闭合')
    # 优先级:约言 > 真诠 > 滴天髓 > 神峰(仅为唯一化排序,不含来源判断)
    assigned = {}
    for b in SOURCES:
        for n in per[b]:
            assigned.setdefault(n, b)
    none_hit = [n for n in tgt if n not in assigned]
    cnt = {b: sum(1 for v in assigned.values() if v == b) for b in SOURCES}
    tot = sum(cnt.values()) + len(none_hit)
    for b in SOURCES:
        print('   归《%s》= %d' % (b, cnt[b]))
    print('   四本皆未命中 = %d' % len(none_hit))
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(tgt), tot == len(tgt)))
    assert tot == len(tgt), 'P2 分类计数不闭合'
    print('   ★唯一化排序仅为计数需要,**不表示来源判断**;多本共有的篇题(前书间本就互抄)见①。')

    print('\n③ 四本皆未命中的探原篇题(= 探原自有 或 出自本对账未纳入的书)')
    print('   共 %d 条,前 30:' % len(none_hit))
    for n in sorted(none_hit)[:30]:
        print('      %-18s %s' % (n, tgt[n]))

    # ── canary ──
    print('\n  ── canary ──')
    n1 = norm('三十七、论食神')
    n2 = norm('看用神法')
    n3 = norm('论用神法')
    n4 = norm('咸池（一名败神，一名桃花煞）')
    print('   ★归一canary:「三十七、论食神」⇒%s(应 食神);「看用神法」⇒%s、「论用神法」⇒%s(应同为 用神法)'
          % (n1, n2, n3))
    print('   ★括注canary:「咸池（一名败神…）」⇒%s(应 咸池)' % n4)
    ok = (n1 == '食神') and (n2 == n3 == '用神法') and (n4 == '咸池')
    probe = '用神法' in tgt and '用神法' in src['命理约言']
    print('   ★已知对应canary:「用神法」两侧皆有 ⇒ %s(应 True)' % probe)
    ok = ok and probe
    fake = '本项目虚构篇题' in tgt
    print('   ★负canary:虚构篇题是否误命中 ⇒ %s(应 False)' % fake)
    ok = ok and not fake
    boiler_leak = [b for b in BOILER if b in tgt]
    print('   ★样板章canary:样板章泄漏进探原篇题集的 ⇒ %d 条(应=0)%s'
          % (len(boiler_leak), ('  泄漏:' + ' '.join(boiler_leak)) if boiler_leak else ''))
    ok = ok and not boiler_leak

    print('\n' + '=' * 76)
    print('  限:①**只对篇题,不对正文**——同题未必同文,异题未必异文;')
    print('     ②归一化会抹掉「一/二」分篇与括注,可能把两篇并成一条;')
    print('     ③**不判谁抄谁**:探原(民国)晚于四本是书志年代,不等于逐篇皆抄,')
    print('       亦可能同承更前之书;要定谳须做正文比对。')
    print('=' * 76)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
