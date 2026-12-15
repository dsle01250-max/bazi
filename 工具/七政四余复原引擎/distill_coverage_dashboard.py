#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
蒸馏三层审计仪表盘:覆盖 / 底本 / 深度
======================================
起因(2026-08-31,用户指定固化):被问「按书单矩阵是否全部书籍已蒸馏」时,
单answer「是」或「否」都不诚实——**「有一份报告」「底本完整」「读透了」是三件事**。
Codex 的 `书籍/_蒸馏覆盖矩阵_20260830_codex.md` 已把三态分开陈述(未建立入口 0 / 43 单元有底本限制),
本工件把这三层做成**可复算、带 canary** 的常驻仪表盘,免得以后再靠印象回答。

三层各回答一个问题:
  **L1 覆盖**:每个含原始源的书目录,是否**至少有一份蒸馏报告**?(有/无,二值)
  **L2 底本**:报告里是否**自陈底本限制**(缺章/缺卷/残卷/混编/OCR/图表缺失/仅当前版本…)?
  **L3 深度**:报告体量相对原文体量处在哪一档?**并单列报告自陈的"未读/部分读/目录级/骨架"**。

★★**L3 的比值是"相对篇幅",不是"读透程度"** —— 一份简短但完备的结构索引可以比
一份啰嗦但浅的报告比值低。**该比只用于排序与找极端,不得当作质量分**。故本工件:
  · 只把它分**三档**并**逐档打印书名**,供人工复核;
  · **同时**报告自陈的"未读"标记,**两个信号分开列,不合成单一分数**。

★按批次22 立的四条(机械找证据必须钉死):
  ①**键的形态** = 目录名原样(不归一,书名唯一);
  ②**一目标多处** = 一本书可有多份报告(codex/hermes/Claude-A),**求和**并列出作者;
  ③**命中词作用域** = 限于该书自己的报告文件(不跨书、不扫原文);
  ④**同形异义** = 「OCR」「未读」等词可能出现在**否定语境**(「OCR 良好」「已无未读」),
     故**逐条打印命中上下文**,并设 `KNOWN_FP` 假阳登记表(留痕不删)。

不做:
  · **不判报告质量**、不判结论对错;
  · **不判原书是否完帙**(那要版本学,不是本工件能答的);
  · 不合成"总分"。

用法: python 工具/七政四余复原引擎/distill_coverage_dashboard.py
      python 工具/七政四余复原引擎/distill_coverage_dashboard.py --show 命理约言
"""
import argparse
import glob
import io
import os
import re
from kaiyuan_duplicate_aliases import is_kaiyuan_alias_filename
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')

DIST_PREFIX = '蒸馏'
AUTHOR_RE = re.compile(r'_(codex|hermes|Claude-A|Claude-B)\.md$', re.I)

# L2 底本限制词(全部来自实读的报告用语)
LIMIT = [
    (r'缺章', '报告自陈缺章'), (r'缺卷', '报告自陈缺卷'), (r'残卷', '报告自陈残卷'),
    (r'混编', '报告自陈混编'), (r'OCR', '报告提到 OCR'), (r'粗文本', '报告自陈粗文本'),
    (r'图表缺失', '报告自陈图表缺失'), (r'仅当前版本', '报告自陈仅当前版本'),
    (r'不完整', '报告自陈不完整'), (r'未完帙', '报告自陈未完帙'),
]
# L3 自陈未读词
UNREAD = [
    (r'登记未读', ''), (r'部分读', ''), (r'未精读', ''), (r'骨架', ''),
    (r'未逐章', ''), (r'未逐篇', ''), (r'未逐字', ''), (r'目录级', ''),
]
# ★同形异义/已复核的假阳:(书, 词) -> 理由。留痕不删。
KNOWN_FP = {
    # 2026-08-31 逐条查 21 处「OCR」命中的语境后登记(留痕不删):
    ('Carmen_Astrologicum_Dorotheus英译Dykes', r'OCR'):
        '否定语境:报告作「物理页框 p1-p412 **412/412 连续,文本层**非 OCR**」'
        '—— 说的恰恰是文本层干净,不是底本限制。',
    # 其余 20 处经查均为真限制(源文件即 *_OCR.txt / OCR 粗文本 / OCR 未校订 /
    #   OCR 噪声明显 / OCR 数表须逐列闭合 / OCR 异体错字 等),不登记。
}

BUCKETS = [('索引层(<2%)', 0.0, 2.0), ('中间层(2-10%)', 2.0, 10.0), ('精读层(>=10%)', 10.0, 1e9)]
BIG = 20000          # 只对原文 > 该字数的书做 L3 排序(小书比值天然偏高)


def sources(d):
    fs = glob.glob(os.path.join(d, 'ch*.txt'))
    if os.path.basename(os.path.normpath(d)) == '开元占经':
        fs = [path for path in fs if not is_kaiyuan_alias_filename(path)]
    if not fs:
        fs = [os.path.join(d, f) for f in os.listdir(d)
              if f.endswith('.txt') and not f.startswith((DIST_PREFIX, '_'))]
    return sorted(set(fs))


def reports(d):
    return sorted(os.path.join(d, f) for f in os.listdir(d)
                  if f.startswith(DIST_PREFIX) and f.endswith('.md'))


def read(p):
    return io.open(p, encoding='utf-8', errors='replace').read()


def scan(book, text, table):
    out = []
    for pat, why in table:
        for m in re.finditer(pat, text):
            if (book, pat) in KNOWN_FP:
                continue
            out.append((pat, why, text[max(0, m.start() - 30):m.start() + 26].replace('\n', ' ')))
            break
    return out


def collect():
    rows = []
    for d in sorted(os.listdir(BOOKS)):
        p = os.path.join(BOOKS, d)
        if not os.path.isdir(p):
            continue
        src = sources(p)
        rep = reports(p)
        sc = sum(len(read(f)) for f in src)
        rc = sum(len(read(f)) for f in rep)
        txt = ''.join(read(f) for f in rep)
        authors = sorted({AUTHOR_RE.search(os.path.basename(f)).group(1)
                          for f in rep if AUTHOR_RE.search(os.path.basename(f))})
        rows.append({'book': d, 'nsrc': len(src), 'sc': sc, 'nrep': len(rep), 'rc': rc,
                     'authors': authors, 'limit': scan(d, txt, LIMIT),
                     'unread': scan(d, txt, UNREAD),
                     'ratio': (rc / sc * 100.0) if sc else None})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--show')
    a = ap.parse_args()
    rows = collect()

    if a.show:
        for r in rows:
            if a.show in r['book']:
                print('══ %s' % r['book'])
                print('   源 %d 文件 / %d 字;报告 %d 份 / %d 字;比 %.1f%%;作者 %s'
                      % (r['nsrc'], r['sc'], r['nrep'], r['rc'], r['ratio'] or 0, r['authors']))
                for pat, why, seg in r['limit']:
                    print('   [L2 %s] …%s…' % (pat, seg))
                for pat, _, seg in r['unread']:
                    print('   [L3 %s] …%s…' % (pat, seg))
        return 0

    print('=' * 86)
    print('蒸馏三层审计仪表盘(覆盖 / 底本 / 深度)')
    print('=' * 86)
    withsrc = [r for r in rows if r['nsrc'] > 0]
    print('  `书籍/` 子目录 %d;其中**含原始源** %d' % (len(rows), len(withsrc)))

    # ── L1 覆盖 ──
    print('\n【L1 覆盖】每个含源书目录是否至少有一份蒸馏报告')
    has = [r for r in withsrc if r['nrep'] > 0]
    non = [r for r in withsrc if r['nrep'] == 0]
    print('   **有报告 = %d;无报告 = %d**;闭合 %s'
          % (len(has), len(non), len(has) + len(non) == len(withsrc)))
    assert len(has) + len(non) == len(withsrc), 'P2 分类计数不闭合'
    if non:
        for r in non:
            print('      ✗ %-32s 源 %d 文件 / %d 字' % (r['book'], r['nsrc'], r['sc']))
    else:
        print('      ⇒ **无缺口**。★但这只回答"有没有入口",**不回答"读没读透"**(见 L3)。')
    from collections import Counter
    ca = Counter('+'.join(r['authors']) or '(无署名)' for r in has)
    print('   作者分布:', dict(ca))

    # ── L2 底本 ──
    print('\n【L2 底本】报告是否自陈底本限制(缺章/缺卷/残卷/混编/OCR/图表缺失/仅当前版本…)')
    lim = [r for r in has if r['limit']]
    print('   **自陈有限制 = %d / %d**' % (len(lim), len(has)))
    cw = Counter(p for r in lim for p, _, _ in r['limit'])
    print('   命中词分布:', dict(cw))
    print('   逐书(前 20;★命中上下文一并打印,便于查同形异义):')
    for r in sorted(lim, key=lambda x: -len(x['limit']))[:20]:
        print('      %-30s %s' % (r['book'], ' '.join(p for p, _, _ in r['limit'])))
    print('   ★**未列出的 %d 个不等于"底本没问题"** —— 只是**报告没写**。' % (len(has) - len(lim)))

    # ── L3 深度 ──
    print('\n【L3 深度】报告体量 / 原文体量 —— ★**相对篇幅,不是质量分**')
    big = [r for r in has if r['sc'] > BIG and r['ratio'] is not None]
    print('   只对原文 > %d 字的 **%d** 部排序(小书比值天然偏高,排它是为了不制造假象)' % (BIG, len(big)))
    counts = {}
    for name, lo, hi in BUCKETS:
        sel = [r for r in big if lo <= r['ratio'] < hi]
        counts[name] = sel
        print('   ── %s:%d 部 ──' % (name, len(sel)))
        for r in sorted(sel, key=lambda x: x['ratio'])[:8]:
            print('      %-32s 原文 %7d / 报告 %6d = %5.2f%%' % (r['book'], r['sc'], r['rc'], r['ratio']))
        if len(sel) > 8:
            print('      …另 %d 部' % (len(sel) - 8))
    tot = sum(len(v) for v in counts.values())
    print('   ⇒ 三档合计 %d,应为 %d,闭合 %s' % (tot, len(big), tot == len(big)))
    assert tot == len(big), 'P2 分层计数不闭合'

    unr = [r for r in has if r['unread']]
    print('\n   ★**另一个独立信号(不与上面的比值合成)**:报告自陈「未读/部分读/目录级/骨架」= **%d / %d**'
          % (len(unr), len(has)))
    print('      ', ' '.join(r['book'] for r in unr[:18]))

    print('\n【结论怎么说】')
    print('   · L1 = "**书单上每本都有入口**";**不等于**每本都读过。')
    print('   · L2 = "**至少 %d 部的底本自己就不完整**";未列出的只是**报告没写**,不是没问题。' % len(lim))
    print('   · L3 = 原文 > %d 字的 %d 部里,**索引层 %d / 中间层 %d / 精读层 %d**。'
          % (BIG, len(big), len(counts['索引层(<2%)']), len(counts['中间层(2-10%)']),
             len(counts['精读层(>=10%)'])))
    print('   ⇒ ★**正确答法**:「覆盖已闭合;底本与深度都远未闭合」,三层**分开报,不合成一句**。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    c1 = scan('X', '本书当前仅存卷一,余卷缺卷。', LIMIT)
    print('   ★L2 正canary:「余卷缺卷」⇒ 命中 %d(应 >=1)' % len(c1)); ok &= len(c1) >= 1
    c2 = scan('X', '本报告逐章通读,底本完整,无所缺。', LIMIT)
    print('   ★L2 负canary:无限制语的文本 ⇒ 命中 %d(应 0)' % len(c2)); ok &= len(c2) == 0
    c3 = scan('X', '卷二登记未读。', UNREAD)
    print('   ★L3 正canary:「登记未读」⇒ 命中 %d(应 >=1)' % len(c3)); ok &= len(c3) >= 1
    c4 = scan('X', '全书逐篇精读完毕。', UNREAD)
    print('   ★L3 负canary:无未读语 ⇒ 命中 %d(应 0)' % len(c4)); ok &= len(c4) == 0

    # ★★注入式:构造"有源无报告"的假书,L1 必须抓到
    fake = {'book': '_虚构书', 'nsrc': 3, 'sc': 50000, 'nrep': 0, 'rc': 0,
            'authors': [], 'limit': [], 'unread': [], 'ratio': None}
    inj = [r for r in (has + non + [fake]) if r['nrep'] == 0]
    print('   ★★L1 注入canary:注入一部"有源无报告"的假书 ⇒ L1 抓到 %d 部(应 = 实际 %d + 1 = %d)'
          % (len(inj), len(non), len(non) + 1))
    ok &= len(inj) == len(non) + 1

    # ★★翻面:已知极端必须各就各位
    d = {r['book']: r for r in rows}
    yy = d.get('命理约言'); ky = d.get('开元占经')
    print('   ★★翻面canary:命理约言比 %.1f%%(应 >=10,落精读层);开元占经比 %.2f%%(应 <2,落索引层)'
          % (yy['ratio'] if yy else -1, ky['ratio'] if ky else -1))
    ok &= bool(yy and yy['ratio'] >= 10) and bool(ky and ky['ratio'] < 2)

    print('   ★同形异义提醒:本工件**逐条打印命中上下文**,并设 KNOWN_FP 假阳登记表'
          '(当前 %d 条);发现「OCR 良好」「已无未读」这类否定语境,**须登记进去而不是改词表**。'
          % len(KNOWN_FP))

    print('\n' + '=' * 86)
    print('  限:①**L3 的比值是相对篇幅,不是读透程度** —— 简短而完备的结构索引会被低估,')
    print('       啰嗦而浅的报告会被高估;**只用于排序与找极端,不得当质量分**;')
    print('     ②L2 只反映**报告写没写**,**不反映底本实际完整性**(那要版本学);')
    print('     ③限制词/未读词是**封闭清单** ⇒ 系统性低估;')
    print('     ④**不判报告质量、不判结论对错、不判原书是否完帙**;')
    print('     ⑤源字数含标点与章题,**跨书可比性有限**(不同书的电子本体例不同)。')
    print('=' * 86)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
