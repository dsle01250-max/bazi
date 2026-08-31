#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理探原》所引「陈素庵曰」逐条 → 能否在**现存《命理约言》四卷**里找到
=========================================================================
起因(2026-08-31):批次15 已坐实**一例**——探原 `ch151` 引「陈素庵曰」评《六神篇》,
该段在现存约言四卷中**一字无有**;批次18/一七八续又得**第二例**(ch084 多「墓地」一条)。
两例同型 ⇒ 「**探原保存了约言今本所无的内容**」这一推断值得**全查**,而不是靠碰上。

本工件把那个方法**从一例推广到全部 18 处**:
  ① 在探原全书定位 `陈素庵曰`(键形已用 `key_form_probe.py` 核过:精确 18,无变体);
  ② 取其后的引文段(到下一个引语标记/段末为止),**去标点归一**;
  ③ 用**滑动 n-gram**(默认 n=12)去现存约言四卷找;
  ④ 报三档:**命中(有出处)/ 部分命中 / 零命中(=候选佚文)**;分类计数闭合;
  ⑤ 零命中者打印**最长公共子串 LCS** 与原文,供人工判读。

★**为什么不能只看"零命中"就宣布佚文**(本工件的核心限):
  探原可能**改写、节引、拆并**,那样也会零命中却不是佚文。
  故本工件只产出**候选**,并**同时**给 LCS —— LCS 很短才是真候选。

canary:①正对照(已知在约言里的串)②负对照(注入伪引文)③翻面(把已知佚文段当输入应报零)
       ④n-gram 粒度敏感性(n=8/12/16 三档同报,防"粒度选出来的结论")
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

CITE = '陈素庵曰'
# 引文段的终止标记:下一个引语、下一处「按」、或段落末
STOP = re.compile(r'(陈素庵曰|沈孝瞻曰|徐乐吾曰|任铁樵曰|万育吾曰|余按|树珊按|按[：:]|[○◎])')
PUNCT = re.compile(r'[^一-鿿]')


def norm(s):
    return PUNCT.sub('', s)


def load(d):
    out = {}
    for f in sorted(os.listdir(d)):
        if f.endswith('.txt'):
            out[f] = io.open(os.path.join(d, f), encoding='utf-8', errors='replace').read()
    return out


def lcs_len(a, b):
    """最长公共子串长度(滚动数组);a 短 b 长"""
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


def extract_quotes(ty):
    """返回 [(章, 引文原文, 归一文)]"""
    rows = []
    for ch, t in ty.items():
        for m in re.finditer(CITE, t):
            s = m.end()
            nxt = STOP.search(t, s + 1)
            e = nxt.start() if nxt else min(len(t), s + 700)
            raw = t[s:e].strip()
            rows.append((ch, raw, norm(raw)))
    return rows


def match(nq, ybig, n):
    """滑动 n-gram 命中率"""
    if len(nq) < n:
        return (1.0, 1) if nq and nq in ybig else (0.0, 0)
    grams = [nq[i:i + n] for i in range(0, len(nq) - n + 1)]
    hit = sum(1 for g in grams if g in ybig)
    return hit / len(grams), len(grams)


def main():
    ty, yy = load(TANYUAN), load(YUEYAN)
    ybig = ''.join(norm(v) for v in yy.values())
    print('=' * 84)
    print('探原引「陈素庵曰」逐条 vs 现存约言四卷')
    print('=' * 84)
    print('  语料:探原 %d 章 / 约言 %d 章(归一后 %d 字)' % (len(ty), len(yy), len(ybig)))

    rows = extract_quotes(ty)
    print('  ★定位 `%s` = **%d 处**(键形已核:**源文 9**、无变体;派生 .md/.tsv 另有 9 处已排除)' % (CITE, len(rows)))

    N = 12
    buckets = {'命中(≥50%)': [], '部分(1-50%)': [], '★零命中(候选佚文)': []}
    detail = []
    for ch, raw, nq in rows:
        r, g = match(nq, ybig, N)
        b = '命中(≥50%)' if r >= 0.5 else ('部分(1-50%)' if r > 0 else '★零命中(候选佚文)')
        buckets[b].append(ch)
        detail.append((ch, r, g, len(nq), raw, nq))

    print('\n① 三档分布(n-gram = %d)' % N)
    tot = 0
    for k in ['命中(≥50%)', '部分(1-50%)', '★零命中(候选佚文)']:
        print('   %-18s %2d  %s' % (k, len(buckets[k]), ' '.join(sorted(set(buckets[k])))))
        tot += len(buckets[k])
    print('   ⇒ 闭合 %d = %d %s' % (tot, len(rows), '✓' if tot == len(rows) else '✗'))
    assert tot == len(rows), 'P2 分类计数不闭合'

    print('\n② 零命中者逐条(★带 LCS —— LCS 短才是真候选)')
    zero = [d for d in detail if d[1] == 0.0]
    for ch, r, g, ln, raw, nq in zero:
        L, sub = lcs_len(nq[:600], ybig)
        print('   ── %s  引文 %d 字  **LCS %d**  「%s」' % (ch, ln, L, sub[:26]))
        print('      %s%s' % (raw[:150].replace('\n', ' '), '…' if len(raw) > 150 else ''))

    print('\n③ 粒度敏感性(★防"结论是粒度选出来的")')
    for n in (8, 12, 16):
        z = sum(1 for _, _, _, _, _, nq in detail if match(nq, ybig, n)[0] == 0.0)
        h = sum(1 for _, _, _, _, _, nq in detail if match(nq, ybig, n)[0] >= 0.5)
        print('   n=%-3d 零命中 %2d / 命中≥50%% %2d' % (n, z, h))

    print('\n  ── canary ──')
    ok = True
    # ★正对照必须**从约言实际文本里取**,不能凭记忆造 —— 首版我造了一句
    #   「看财法财为养命之源」,结果 0.00,差点被当成"检测器坏了"。
    probe = ybig[5000:5040]
    r1 = match(probe, ybig, 8)[0]
    print('   ★正对照(取自约言实文第5000字):「%s…」⇒ 命中率 %.2f(应 =1.00)' % (probe[:14], r1))
    ok &= r1 == 1.0
    fake = norm('此系凭空捏造之句用以检验检测器是否空转丙丁戊己庚辛')
    r2 = match(fake, ybig, 8)[0]
    print('   ★负对照:注入伪引文 ⇒ 命中率 %.2f(应 =0)' % r2)
    ok &= r2 == 0
    # 翻面:已知佚文段(ch151 六神篇评语)应落零命中
    ch151 = [d for d in detail if d[0] == 'ch151.txt']
    if ch151:
        print('   ★★翻面canary:已知佚文段 ch151 ⇒ 命中率 %.2f(应 =0,证明检测器能认出佚文)'
              % ch151[0][1])
        ok &= ch151[0][1] == 0.0
    else:
        print('   ⚠ ch151 未在本次抽取中出现 —— **该翻面 canary 未生效**(见限②)')
        ok = False
    empt = sum(1 for _, _, _, ln, _, _ in detail if ln == 0)
    print('   ★空引文canary:抽到 0 字引文 %d 条(应 =0,否则终止符切太狠)' % empt)
    ok &= empt == 0

    print('\n' + '=' * 84)
    print('  限:①**零命中 ≠ 佚文** —— 改写/节引/拆并同样零命中;故只报**候选**并附 LCS;')
    print('     ②抽取靠 `陈素庵曰` 这一个键 + 一张终止符表,**改写式引用(不带该键)全部抓不到** ⇒ 系统性低估;')
    print('     ③约言用的是**现存四卷本**(韦千里1933刊精选本),它本身已知有删节 ⇒ ')
    print('       「约言里没有」只等于「**这个本子里没有**」,不等于陈素庵没写过;')
    print('     ④本工件**不判**孰增孰脱,那要别本或影印。')
    print('=' * 84)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
