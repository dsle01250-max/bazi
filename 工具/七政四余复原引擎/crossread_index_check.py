#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
对读索引完整性核:`书籍/_两侧蒸馏对读索引_*.md` 有没有漏书
==========================================================
起因(2026-08-31,用户定「保留两份 + 建一张对读索引」):
索引是**人写的判断记录**,最容易出的错不是判断错,而是**漏书**——
某部书两侧都有产物,却没进索引,于是"两边都做了"被默认成"互证"。
本工件只做一件事:**机械列出所有"≥2 个不同作者有产物"的书,核它们是否都在索引里**。

★**作者识别的坑(本轮现场踩到)**:首版用 `_(codex|hermes|Claude-A)\\.md$`(要求在**结尾**),
  结果**漏掉《神峰通考》《穷通宝鉴》**——我方文件名作 `蒸馏_..._Claude-A_部分.md`,
  作者标记后面还有 `_部分`。⇒ 现改为**作者标记只要出现在文件名任意位置**,
  两侧都有产物的书由 **9 → 11**。这正是批次22 那条「**键的形态**」。

做什么:
  ① 扫 `书籍/*/` 下所有 `.md` 产物,按文件名里的作者标记分组;
  ② 取"≥2 个不同作者"的书作为**应入索引集**;
  ③ 核索引文件里是否逐书出现;报**漏 / 多**;分类计数闭合;
  ④ 另报索引里各书标的**对读状态**(已对读 / 未对读),便于看进度;
  ⑤ canary:作者识别正/负/★后缀式(_部分)、漏书注入、索引缺失。

不做:**不判对读结论是否正确**(那要读原文);不判产物质量。

用法: python 工具/七政四余复原引擎/crossread_index_check.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')
INDEX_GLOB = '_两侧蒸馏对读索引_'

# ★作者标记出现在文件名**任意位置**即可(见头注:首版要求在结尾,漏了 2 部)
AUTHOR = re.compile(r'(codex|hermes|Claude-A|Claude-B)', re.I)


def multi_agent_books():
    out = {}
    for d in sorted(os.listdir(BOOKS)):
        p = os.path.join(BOOKS, d)
        if not os.path.isdir(p):
            continue
        au = {}
        for f in os.listdir(p):
            if not f.endswith('.md'):
                continue
            m = AUTHOR.search(f)
            if m:
                au.setdefault(m.group(1).lower(), []).append(f)
        if len(au) >= 2:
            out[d] = au
    return out


def find_index():
    for f in sorted(os.listdir(BOOKS)):
        if f.startswith(INDEX_GLOB) and f.endswith('.md'):
            return os.path.join(BOOKS, f)
    return None


def main():
    books = multi_agent_books()
    idxp = find_index()
    print('=' * 82)
    print('对读索引完整性核')
    print('=' * 82)
    print('  ★机械判定「两侧都有产物」的书 = **%d** 部' % len(books))
    for d, au in books.items():
        print('     %-22s %s' % (d, {k: len(v) for k, v in au.items()}))

    if not idxp:
        print('\n  ✗ **未找到对读索引文件**(`书籍/%s*.md`)' % INDEX_GLOB)
        return 1
    idx = io.open(idxp, encoding='utf-8', errors='replace').read()
    print('\n  索引文件:%s(%d 字)' % (os.path.basename(idxp), len(idx)))

    print('\n① 逐书核是否入索引')
    inn, miss = [], []
    for d in books:
        (inn if d in idx else miss).append(d)
    for d in inn:
        st = '未对读' if re.search(re.escape(d) + r'[^\n]*未对读', idx) else '已对读/其它'
        print('   ✓ %-22s 索引中标:%s' % (d, st))
    for d in miss:
        print('   ✗ %-22s **不在索引里**' % d)
    print('   ⇒ 在索引 %d + 漏 %d = %d,应为 %d,闭合 %s'
          % (len(inn), len(miss), len(inn) + len(miss), len(books),
             len(inn) + len(miss) == len(books)))
    assert len(inn) + len(miss) == len(books), 'P2 分类计数不闭合'

    print('\n② 进度')
    done = [d for d in inn if not re.search(re.escape(d) + r'[^\n]*未对读', idx)]
    todo = [d for d in inn if re.search(re.escape(d) + r'[^\n]*未对读', idx)]
    print('   **已对读 %d / 未对读 %d**(合计 %d)' % (len(done), len(todo), len(inn)))
    print('   未对读:', ' '.join(todo) or '(无)')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    print('   ★作者识别正canary:「蒸馏_20260828_命理探原_codex.md」⇒ %s(应 codex)'
          % (AUTHOR.search('蒸馏_20260828_命理探原_codex.md').group(1)))
    ok &= AUTHOR.search('蒸馏_20260828_命理探原_codex.md').group(1).lower() == 'codex'
    print('   ★作者识别负canary:「_目录.md」⇒ %s(应 None)' % AUTHOR.search('_目录.md'))
    ok &= AUTHOR.search('_目录.md') is None
    suf = AUTHOR.search('蒸馏_20260827_神峰通考_Claude-A_部分.md')
    print('   ★★后缀式canary:「…_Claude-A_部分.md」⇒ %s(应 Claude-A;首版因要求在结尾而漏此式)'
          % (suf.group(1) if suf else None))
    ok &= bool(suf)
    print('   ★★漏书注入canary:把一部虚构书当"两侧都有"⇒ 索引中是否命中 = %s(应 False,即会被报漏)'
          % ('_虚构书_两侧' in idx))
    ok &= ('_虚构书_两侧' not in idx)
    print('   ★索引存在canary:索引文件已找到 = %s(应 True)' % bool(idxp))
    ok &= bool(idxp)
    print('   ★★翻面canary:已知两侧都有的《命理约言》是否在索引 = %s(应 True,证明匹配没瞎)'
          % ('命理约言' in idx))
    ok &= ('命理约言' in idx)

    print('\n' + '=' * 82)
    print('  限:①只核**漏没漏书**,**不判对读结论是否正确**;')
    print('     ②作者靠**文件名标记**识别 —— 未署名的产物抓不到 ⇒ 系统性低估;')
    print('     ③「已对读/未对读」按索引里该书行是否含「未对读」判,**索引写错则本工件跟着错**;')
    print('     ④单侧产物的书不入表,**不代表它们没问题**。')
    print('=' * 82)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
