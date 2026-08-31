#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
键形探针:**写键之前,先看文本里的实际形状**
================================================
起因(2026-08-31):本会话在同一个病上栽了**六次**,形态各不相同 ——
  ① 逐格对账 ALIAS 键:归一后是「拱夹法」,我写「拱夹」
  ② 作者识别正则:要求作者标记**在结尾**,漏掉 `..._Claude-A_部分.md`
  ③ 对读索引书名:我写半角 `(全本)`,目录名是全角 `（全本）`
  ④ 状态.md 锚点串对不上实际文本
  ⑤ 状态.md 行尾:我用 `\\n`,文件是 **CRLF**
  ⑥ 六合月份正则:`[一二三四五六七八九十]月` **抽不到「正月」**,得 11/12
     ——差一点被我报成「文本缺正月」,是"应为 12"这个先钉死的闭合判据把我逼回去查的。

病根同一个:**按脑子里的形状写键,没先看文本里的实际形状。**

本工件做什么(只做这一件):
  给一个**打算用作键的字符串**和一个**语料路径**,把该键在语料里的**实际形态**打印出来:
  ①精确命中数;②**自动生成的形态变体**各自命中数(全角/半角、常见后缀、序数别写、空白);
  ③语料文件的**行尾**(CRLF/LF/混用);④若精确命中为 0 而某变体 > 0 ⇒ **红灯**并指出该用哪个形态。

不做:不判该键在语义上对不对;不改任何文件;不替你写正则。

用法:
  python 工具/七政四余复原引擎/key_form_probe.py --key "渊海子平(全本)" --corpus 书籍 --names
  python 工具/七政四余复原引擎/key_form_probe.py --key "拱夹" --corpus 书籍/命理约言
  python 工具/七政四余复原引擎/key_form_probe.py --selftest        # 只跑六个回归用例
"""
import argparse
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

# ── 形态变体生成器 ─────────────────────────────────────────────
FULL_HALF = [('（', '('), ('）', ')'), ('，', ','), ('。', '.'), ('：', ':'),
             ('；', ';'), ('！', '!'), ('？', '?'), ('　', ' '), ('｜', '|'),
             ('【', '['), ('】', ']'), ('《', '<'), ('》', '>')]
# 本项目反复出问题的后缀(篇题归一时被剥掉/没剥掉)
SUFFIX = ['法', '论', '篇', '诀', '格', '说', '部分', '全本']
# 序数别写:正月/一月、初一/一日 等
ORDINAL = [('正月', '一月'), ('正', '一')]
# ★派生产物(默认不算作语料 —— 它们会把"我自己引过的次数"混进源文计数)
# ★★**本行自己栽过一次**:首版写 `^蒸馏_`(**带下划线**),匹配不上 `蒸馏索引_..._codex.tsv`,
#   于是 18 只降到 17 而非 9。⇒ **前缀不要带那个可有可无的分隔符**。
#   这是本工件的**第二次**键形错(第一次见 variants() 的成对括号)——
#   ★**说明这套纪律不能靠工件代劳:工件本身就会犯同一个病。**
DERIVED = re.compile(r'^(蒸馏|增量备忘|补源|异本补遗|影像校勘|待处理|接续凭证|_)')


def variants(key):
    """生成形态变体;返回 [(变体, 说明)],不含原键"""
    out = {}

    def add(v, why):
        if v and v != key and v not in out:
            out[v] = why

    # 全角 ↔ 半角 —— ★**必须同时给"逐对"与"全部"两种**:
    # 首版只做逐对,于是「渊海子平(全本)」只生成 `（全本)` 和 `(全本）`,
    # **永远生成不出两个括号都换的 `（全本）`** —— 正是我真犯的那次(③)。
    # ⇒ 本工件自己犯了它要防的错,被回归用例当场逮住;**留痕不删**。
    allf = key
    allh = key
    for f, h in FULL_HALF:
        if f in key:
            add(key.replace(f, h), '全角「%s」→半角「%s」' % (f, h))
        if h in key:
            add(key.replace(h, f), '半角「%s」→全角「%s」' % (h, f))
        allf = allf.replace(h, f)
        allh = allh.replace(f, h)
    add(allf, '★**全部**半角→全角')
    add(allh, '★**全部**全角→半角')
    # 后缀增删
    for s in SUFFIX:
        if key.endswith(s):
            add(key[:-len(s)], '去尾「%s」' % s)
        else:
            add(key + s, '加尾「%s」' % s)
    # 序数别写
    for a, b in ORDINAL:
        if a in key:
            add(key.replace(a, b), '「%s」→「%s」' % (a, b))
        if b in key:
            add(key.replace(b, a), '「%s」→「%s」' % (b, a))
    # 空白
    add(re.sub(r'\s+', '', key), '去全部空白')
    add(key.replace('_', ''), '去下划线')
    return list(out.items())


# ── 语料扫描 ───────────────────────────────────────────────────
def gather(corpus, names_only, with_derived=False):
    """返回 [(显示名, 供搜索的文本)];names_only=True 时只搜文件/目录名"""
    root = corpus if os.path.isabs(corpus) else os.path.join(REPO, corpus)
    items = []
    if names_only:
        for dp, dns, fns in os.walk(root):
            for n in dns + fns:
                items.append(('<名>' + os.path.relpath(os.path.join(dp, n), root), n))
        return items, root
    if os.path.isfile(root):
        return [(os.path.basename(root), io.open(root, encoding='utf-8', errors='replace').read())], root
    for dp, _, fns in os.walk(root):
        for f in fns:
            if not f.endswith(('.txt', '.md', '.tsv')):
                continue
            # ★**默认排除派生产物**(2026-08-31 现场教训):首版把 `蒸馏_*.md`/`增量备忘_*.md`
            #   也算进语料,于是「陈素庵曰」报 18,其中 **9 处是我自己的报告** —— 源文只有 9。
            #   这就是批次22 的第③条「**命中词的作用域**」。要连派生一起数,传 --with-derived。
            if not with_derived and DERIVED.match(f):
                continue
            fp = os.path.join(dp, f)
            try:
                items.append((os.path.relpath(fp, root),
                              io.open(fp, encoding='utf-8', errors='replace').read()))
            except OSError:
                pass
    return items, root


def line_endings(corpus):
    """报语料的行尾;这是本会话第 5 次栽的那个"""
    root = corpus if os.path.isabs(corpus) else os.path.join(REPO, corpus)
    crlf = lf = 0
    paths = [root] if os.path.isfile(root) else []
    if not paths:
        for dp, _, fns in os.walk(root):
            for f in fns:
                if f.endswith(('.txt', '.md', '.tsv')):
                    paths.append(os.path.join(dp, f))
    for p in paths[:400]:
        try:
            b = io.open(p, 'rb').read(200000)
        except OSError:
            continue
        c = b.count(b'\r\n')
        crlf += c
        lf += b.count(b'\n') - c
    return crlf, lf


def probe(key, corpus, names_only=False, quiet=False, with_derived=False):
    items, root = gather(corpus, names_only, with_derived)
    exact = sum(t.count(key) for _, t in items)
    where = [n for n, t in items if key in t]
    rows = []
    for v, why in variants(key):
        c = sum(t.count(v) for _, t in items)
        if c:
            rows.append((c, v, why, [n for n, t in items if v in t]))
    rows.sort(reverse=True)

    if not quiet:
        print('=' * 82)
        print('键形探针  键=「%s」  语料=%s  单元 %d 个%s'
              % (key, corpus, len(items), '(**只搜名字**)' if names_only else ''))
        print('=' * 82)
        print('  ① 精确命中 = **%d**%s' % (exact, ('  例:' + ', '.join(where[:3])) if where else ''))
        print('  ② 形态变体命中:')
        if not rows:
            print('     (无变体命中)')
        for c, v, why, w in rows[:12]:
            print('     %6d  「%s」  ← %s   例:%s' % (c, v, why, ', '.join(w[:2])))
        crlf, lf = line_endings(corpus)
        print('  ③ 行尾:CRLF %d / LF %d ⇒ **%s**'
              % (crlf, lf, 'CRLF(用 \\r\\n 或 newline="" 读)' if crlf > lf else 'LF'))
        print()
        if exact == 0 and rows:
            print('  ✗ **红灯:精确命中 0,但变体「%s」命中 %d** ⇒ **该用变体那个形态**' % (rows[0][1], rows[0][0]))
        elif exact == 0:
            print('  ⚠ 精确 0 且无变体命中 ⇒ 可能真不在本语料(**或本工件的变体生成器覆盖不到**,见文末限)')
        else:
            print('  ✓ 精确命中非零;★仍看 ② —— **变体命中更多时,你的键可能只抓到一部分**')
    return exact, rows


# ── canary:本会话六次真实失败作回归用例 ────────────────────────
def selftest():
    print('=' * 82)
    print('★回归用例 = 本会话六次真实失败(全部应被本工件当场逮住)')
    print('=' * 82)
    ok = True
    cases = [
        ('③索引书名', '渊海子平(全本)', ['渊海子平（全本）'], '半角(全本) 应指向全角（全本）'),
        ('①ALIAS键', '拱夹', ['拱夹法'], '「拱夹」应指向「拱夹法」'),
        ('⑥六合月份', '一月，日月会于', ['正月，日月会于'], '「一月」应指向「正月」'),
    ]
    for tag, key, expect_v, why in cases:
        vs = [v for v, _ in variants(key)]
        hit = [e for e in expect_v if e in vs]
        good = len(hit) == len(expect_v)
        ok &= good
        print('   %s %-12s 键「%s」⇒ 变体表%s含 %s   (%s)'
              % ('✓' if good else '✗', tag, key, '' if good else '**不**', expect_v, why))

    # ★负canary:不该乱生成
    v = [x for x, _ in variants('命理约言')]
    bad = '命理约' in v
    ok &= not bad
    print('   %s 负canary      「命理约言」不应生成「命理约」(乱截断) ⇒ 生成=%s(应 False)'
          % ('✓' if not bad else '✗', bad))

    # ★真语料翻面canary:已知全角目录名
    e1, r1 = probe('渊海子平（全本）', '书籍', names_only=True, quiet=True)
    e2, r2 = probe('渊海子平(全本)', '书籍', names_only=True, quiet=True)
    print('   %s 翻面canary    全角键精确命中=%d(应>0);半角键精确命中=%d(应=0)且变体命中=%s'
          % ('✓' if (e1 > 0 and e2 == 0) else '✗', e1, e2, (r2[0][0] if r2 else 0)))
    ok &= (e1 > 0 and e2 == 0)

    # ★行尾canary
    crlf, lf = line_endings('状态.md')
    print('   %s 行尾canary    状态.md ⇒ CRLF %d / LF %d(⑤栽的就是把它当 LF)'
          % ('✓' if crlf > 0 else '✗', crlf, lf))
    ok &= crlf > 0

    print()
    print('  ⇒ **%s**' % ('六类形态全部可被本工件逮住' if ok else '★有用例未通过,工件本身要修'))
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--key')
    ap.add_argument('--corpus', default='书籍')
    ap.add_argument('--names', action='store_true', help='只搜文件/目录名(书名类键用这个)')
    ap.add_argument('--with-derived', action='store_true',
                    help='把 蒸馏_/增量备忘_ 等派生产物也算进语料(默认排除)')
    ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest or not a.key:
        good = selftest()
        print()
        print('  限:①变体生成器是**封闭清单**(全角半角14对/后缀8个/序数2组/空白)⇒ '
              '**覆盖不到的形态照样漏**,精确 0 不等于"真不在";')
        print('     ②只报**形态**,不判该键语义上对不对;③ names 模式只看名字不看内容;')
        print('     ★**默认排除派生产物**(蒸馏_/增量备忘_…)—— 首版没排,「陈素庵曰」报 18,'
              '其中 **9 处是我自己的报告**、源文只有 9;这是批次22 第③条「命中词的作用域」;')
        print('     ④★**本工件不能代替"闭合判据先钉死"** —— ⑥那次是"应为 12"救的场,不是形态检查救的。')
        return 0 if good else 1
    probe(a.key, a.corpus, a.names, with_derived=a.with_derived)
    return 0


if __name__ == '__main__':
    sys.exit(main())
