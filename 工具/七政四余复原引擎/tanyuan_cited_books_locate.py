#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
核批次14 登记的「书目缺口」是否成立:探原所引的《玄机赋》《继善篇》等,仓库真的没有吗?
==========================================================================================
起因(2026-08-28 蒸馏批次18):批次14 我统计探原 ch059-076 的被引书目,写下
  「★**引用最多的《子平撮要》13 次、《玄机赋》13 次 —— 仓库皆无原书**
   (另《古歌》《继善篇》《命学新义》亦无)⇒ **登记为语料缺口**」
本轮读《神峰通考》目录时发现,**卷四(ch130-152)就是一批赋论汇编**,其中赫然有
  ch130 **继善篇** / ch131 **六神篇** / ch132 **气象篇** / ch140 **玄机赋**。
⇒ ★**我当时是按"书籍/ 下有没有同名目录"去找的,没有在别的书内部找。**
本工件把探原实际引用的**句子**拿去仓库全文里找,用**文本**判有无,不用目录判。

做什么:
  ① 从探原中抽出「《X》云/曰:……」的**引文句**(X 为待核书名);
  ② 每句去标点后,在**全仓库**(排除探原自身)检索最长公共子串;
  ③ 报**命中书·章·LCS 长度**;分类计数闭合(命中 / 未命中);
  ④ canary:正/负/翻面/排除自身各一。

不做:
  · **不判该章是否即该书全文**(神峰卷四是**汇编转录**,与原书关系未考);
  · 不判引用方向;不做异体字归一。

用法: python 工具/七政四余复原引擎/tanyuan_cited_books_locate.py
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
SELF = '命理探原'

TARGETS = ['玄机赋', '继善篇', '子平撮要', '古歌', '六神篇', '气象篇']
PUNCT = set('，。；：、？！「」『』（）()《》〈〉“”‘’ ') | {chr(10), chr(13), chr(9)}
MINLCS = 8


def sp(s):
    return ''.join(c for c in s if c not in PUNCT)


def lcs(a, b):
    if not a or not b:
        return ''
    prev = [0] * (len(b) + 1)
    best, be = 0, 0
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            if ai == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best, be = cur[j], i
        prev = cur
    return a[be - best:be]


def corpus(exclude):
    out = {}
    for d in sorted(os.listdir(BOOKS)):
        if d == exclude or not os.path.isdir(os.path.join(BOOKS, d)):
            continue
        for f in sorted(glob.glob(os.path.join(BOOKS, d, 'ch*.txt'))):
            out[(d, os.path.basename(f)[:-4])] = sp(io.open(f, encoding='utf-8', errors='replace').read())
    return out


def quotes():
    rows = []
    for f in sorted(glob.glob(os.path.join(BOOKS, SELF, 'ch*.txt'))):
        t = io.open(f, encoding='utf-8', errors='replace').read()
        ch = os.path.basename(f)[:-4]
        for tgt in TARGETS:
            for m in re.finditer('《%s》\\s*[云曰]\\s*[:：]?' % tgt, t):
                seg = t[m.end():m.end() + 40]
                seg = re.split('[。？!]', seg)[0]
                if len(sp(seg)) >= MINLCS:
                    rows.append((ch, tgt, seg.strip()))
    return rows


def main():
    corp = corpus(SELF)
    rows = quotes()
    print('=' * 84)
    print('核「书目缺口」:探原所引《玄机赋》等,仓库内到底有没有(**按文本判,不按目录判**)')
    print('=' * 84)
    print('  语料:%d 部书的 %d 章(**已排除探原自身**)' % (
        len({k[0] for k in corp}), len(corp)))
    print('  抽到的引文句 = %d 条(阈值:去标点后 >= %d 字)' % (len(rows), MINLCS))

    print('\n① 逐句定位')
    hit, miss = 0, 0
    where = {}
    for ch, tgt, seg in rows:
        q = sp(seg)
        best = ('', None)
        for k, txt in corp.items():
            s = lcs(q, txt)
            if len(s) > len(best[0]):
                best = (s, k)
        if len(best[0]) >= MINLCS:
            hit += 1
            where.setdefault(tgt, {}).setdefault(best[1], 0)
            where[tgt][best[1]] += 1
            print('   %s 《%-5s》「%s」 → **%s %s** LCS=%d'
                  % (ch, tgt, seg[:18], best[1][0], best[1][1], len(best[0])))
        else:
            miss += 1
            print('   %s 《%-5s》「%s」 → (未在仓库其它书中找到,LCS=%d)'
                  % (ch, tgt, seg[:18], len(best[0])))

    print('\n② 分类计数闭合')
    print('   命中 %d + 未命中 %d = %d,应为 %d,闭合 %s'
          % (hit, miss, hit + miss, len(rows), hit + miss == len(rows)))
    assert hit + miss == len(rows), 'P2 分类计数不闭合'

    print('\n③ ★按被引书汇总:它们其实在哪')
    for tgt in TARGETS:
        if tgt in where:
            for k, n in sorted(where[tgt].items(), key=lambda kv: -kv[1]):
                print('   《%-5s》 %d 句 → %s %s' % (tgt, n, k[0], k[1]))
        else:
            print('   《%-5s》 —— 无引文句命中(或未抽到够长的引文)' % tgt)

    print('\n④ ★★结论与对批次14 的修正')
    print('   批次14 我写「《玄机赋》13 次、《继善篇》4 次……**仓库皆无原书** ⇒ 登记为语料缺口」。')
    print('   ★**那是按「书籍/ 下有没有同名目录」判的,没有在别的书内部找。**')
    print('   本工件按**文本**判:见 ③。★**"仓库没有"这一登记须按 ③ 逐条修正**;')
    print('   ★但**"神峰卷四某章 = 该书全文"仍未证**——神峰卷四是**汇编转录**,')
    print('     与原书的关系(全录/节录/异文)**本工件不判**。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    print('   ★LCS正canary:LCS(「甲乙丙丁戊」,「乙丙丁」)=「%s」(应 乙丙丁)' % lcs('甲乙丙丁戊', '乙丙丁'))
    ok = ok and lcs('甲乙丙丁戊', '乙丙丁') == '乙丙丁'
    print('   ★LCS负canary:无公共 ⇒ 长度 %d(应 0)' % len(lcs('甲乙丙', '壬癸辛')))
    ok = ok and len(lcs('甲乙丙', '壬癸辛')) == 0
    print('   ★排除自身canary:语料中是否含探原 ⇒ %s(应 False)'
          % any(k[0] == SELF for k in corp))
    ok = ok and not any(k[0] == SELF for k in corp)
    fake = sp('本项目虚构之句必不见于仓库任何一书之中')
    bs = ''
    for txt in corp.values():
        s = lcs(fake, txt)
        if len(s) > len(bs):
            bs = s
    print('   ★★负canary(伪引文):虚构句最长匹配 = %d 字(应 < 阈值 %d)' % (len(bs), MINLCS))
    ok = ok and len(bs) < MINLCS
    probe = sp('身强杀浅假杀为权')
    bk, bl = None, ''
    for k, txt in corp.items():
        s = lcs(probe, txt)
        if len(s) > len(bl):
            bk, bl = k, s
    print('   ★★翻面canary:已知实存句「身强杀浅,假杀为权」⇒ 定位 %s,LCS=%d(应 >=8,证明检索没瞎)'
          % (bk, len(bl)))
    ok = ok and len(bl) >= 8

    print('\n' + '=' * 84)
    print('  限:①只抽**带书名引导**的引文句,**未加引导的抓不到** ⇒ 系统性低估;')
    print('     ②引文句按首个句读截断,**长句会被截短** ⇒ LCS 偏低;')
    print('     ③**不判"该章即该书全文"**;④不判引用方向;⑤未做异体字归一。')
    print('=' * 84)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
