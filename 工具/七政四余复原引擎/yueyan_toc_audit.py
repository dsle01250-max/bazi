#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理约言》篇目清单核对:抽到的篇数 vs 书自称的篇数
====================================================
起因(一四六续自查):我用正则 `^...论$` 抽卷三篇题,只得 41 篇,而书自称「论四十八篇」。
**清单本身不完整**,而我已经在其上下过结论 ⇒ 先修清单,再谈内容。

本件做什么:
  四卷各自抽篇题,与**书自称的篇数**对账。差值必须为 0,否则报红并列出。
  自称篇数从卷首标题里**解析**出来(不写死),避免我把期望值抄错。

抽法:约言四卷的篇题都是**独立短行**(≤12 字),正文段落远长于此。
  故:短行 − 卷标题行(及其重复行)= 篇题。

不做:不判断篇的内容;不合并同类篇。

用法:
  python 工具/七政四余复原引擎/yueyan_toc_audit.py
  python 工具/七政四余复原引擎/yueyan_toc_audit.py --list 卷三
"""
import argparse
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
YY = os.path.join(REPO, '书籍', '命理约言')

VOLS = [('ch004', '卷一'), ('ch005', '卷二'), ('ch006', '卷三')]
# 卷四(ch007)体例不同:正文内含「杂论二十四则」与「附张神峰辟五行诸谬」两个内标题,
# 各则不另起短行,不适用本件的短行抽法,故单独报告(见 main 末)。
MAXLEN = 12

# ★卷一必须另加判据:纯短行会把正文里的从格枚举行(「日主无根满局皆煞曰从煞格」
#   正好 12 字)与「嘉兴韦千里选辑」「旧例」等一并收进来 ⇒ 抽到 58,虚高 10。
#   独立判据(**不是拿 48 反推的**):卷一篇题一律作「看…法」(可带序号)。
KAN_RE = re.compile(r'^看.*法[一二三四五六七八九十]*$')

CN_NUM = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7,
          '八': 8, '九': 9, '十': 10}


def cn2int(s):
    """解析『四十八』『二十』『二十四』这类中文数字。"""
    if not s:
        return None
    if s == '十':
        return 10
    if '十' in s:
        a, _, b = s.partition('十')
        return (CN_NUM.get(a, 1) if a else 1) * 10 + (CN_NUM.get(b, 0) if b else 0)
    return CN_NUM.get(s)


def claimed(title):
    """从卷标题解析自称篇数,如「第三卷 论四十八篇」→ 48;「杂论二十四则」→ 24。"""
    m = re.search(r'([一二三四五六七八九十]+)\s*(?:篇|则)', title)
    return cn2int(m.group(1)) if m else None


def parse(ch):
    path = os.path.join(YY, ch + '.txt')
    lines = open(path, encoding='utf-8').read().splitlines()
    voltitle = lines[0].lstrip('# ').strip()
    # 卷标题本身与其重复行要剔除
    drop = {voltitle, voltitle.replace(' ', '')}
    heads = []
    for ln in lines[1:]:
        s = ln.strip()
        if not s or len(s) > MAXLEN:
            continue
        if s in drop or s.replace(' ', '') in drop:
            continue
        if ch == 'ch004' and not KAN_RE.match(s):
            continue                       # 卷一:非「看…法」不计
        heads.append(s)
    return voltitle, heads


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', help='打印某卷的完整篇目,如 卷三')
    a = ap.parse_args()

    print('=' * 72)
    print('《命理约言》篇目清单核对(抽到 vs 书自称)')
    print('=' * 72)

    rows, bad = [], []
    for ch, label in VOLS:
        voltitle, heads = parse(ch)
        want = claimed(voltitle)
        got = len(heads)
        ok = (want is None) or (want == got)
        rows.append((label, voltitle, want, got, ok, heads))
        if not ok:
            bad.append((label, want, got))
        if a.list and a.list == label:
            print('\n〖%s〗%s —— 抽到 %d 篇' % (label, voltitle, got))
            for i, h in enumerate(heads, 1):
                print('   %2d %s' % (i, h))
            return 0

    print()
    for label, voltitle, want, got, ok, _ in rows:
        w = '(标题未写篇数)' if want is None else str(want)
        print('  %-4s %-20s 自称 %-14s 抽到 %2d   %s'
              % (label, voltitle, w, got, '✓' if ok else '✗ 不符'))

    print('\n  ⇒ 前三卷合计抽到 %d 篇(卷四体例不同,单列);**与自称不符的卷 = %d**'
          % (sum(r[3] for r in rows), len(bad)))
    for label, want, got in bad:
        print('   ✗ %s:自称 %d,抽到 %d,差 %+d' % (label, want, got, got - want))

    # ── canary ──
    print('\n  ── canary ──')
    print('   ★数字解析canary:四十八→%s(应48) 二十→%s(应20) 二十四→%s(应24) 十→%s(应10)'
          % (cn2int('四十八'), cn2int('二十'), cn2int('二十四'), cn2int('十')))
    c_ok = (cn2int('四十八') == 48 and cn2int('二十') == 20
            and cn2int('二十四') == 24 and cn2int('十') == 10)
    # 抽取器 canary:卷三必须含这几条我上轮**漏掉**的篇题
    _, h3 = parse('ch006')
    must = ['诸神煞二', '十恶大败', '六阴朝阳格', '遥合格', '魁罡论（日德格）', '胞胎论（胎元附）']
    miss = [m for m in must if m not in h3]
    print('   ★漏项canary:上轮正则漏掉的 6 条篇题,现在都抽到了吗 ⇒ 缺 %d 条(应=0)%s'
          % (len(miss), ('  缺:' + ' '.join(miss)) if miss else ''))
    # 负 canary:卷一那些**正文枚举行**必须被排除掉
    _, h1 = parse('ch004')
    leak = [h for h in h1 if h in ('日主无根满局皆煞曰从煞格', '嘉兴韦千里选辑',
                                   '旧例', '富贵吉寿诸局', '贫贱凶夭诸局',
                                   '土日全辰戌丑未局曰稼穑格')]
    print('   ★负canary:卷一正文枚举行泄漏进篇题的 ⇒ %d 条(应=0)' % len(leak))

    # 卷四体例不同,单列
    y4 = open(os.path.join(YY, 'ch007.txt'), encoding='utf-8').read()
    has_24 = '二十四则' in y4
    has_app = '附张神峰辟五行诸谬' in y4
    print('\n  ── 卷四(体例不同,单列)──')
    print('   含内标题「杂论二十四则」:%s' % has_24)
    print('   含内标题「附张神峰辟五行诸谬」:%s' % has_app)
    if has_app:
        i = y4.index('附张神峰辟五行诸谬')
        print('   ★该附录**明标出处为张神峰**,长 %d 字;' % (len(y4) - i))
        print('     「六甲趋乾」段落位于附录**之内**:%s'
              % ('六甲趋乾' in y4 and y4.index('六甲趋乾') > i))

    ok = c_ok and not miss and not leak and not bad

    print('\n' + '=' * 72)
    print('  限:①靠"短行=篇题"的版式启发,若某本排版不同即失效;'
          '②「诸神煞论一/诸神煞二」这类拆篇按**书的排法**计,不合并;'
          '③只核数目,不核内容。')
    print('=' * 72)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
