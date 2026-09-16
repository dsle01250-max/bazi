# -*- coding: utf-8 -*-
"""《命理探原》引《命理约言》／陈素庵 逐处四分类核对  作者 Claude-A 2026-09-16(二一七续)
对应 `凭证/00_项目总览_主线证据与缺口.md` §六 P0「《命理探原》余 44 处约言/素庵引文：逐篇对校并分转录、节引、改写、无着落」。
口径(与该行的「44」不同,差异照实报,见第一节):
  · 只数**源文 .txt**,排除派生 .md/.tsv(此坑二〇二六-〇八-三一已踩过一次);
  · 只收**引语式**引用(其后带 曰/云/谓/：),不收人名并列(如「育吾、陈素庵、沈孝瞻」);
  · 九篇链(ch079–087)已由 `tanyuan_yueyan_variant_collation.py` 逐篇对校,本件一并纳入总数但单列。
四分类判据(先钉后跑):对每处引文段,取其在约言八卷中最佳匹配章,用 difflib 对齐:
  matched = 匹配字数 / 引文长度;  skipped = (约言侧首末块之间被跳过的字数) / 约言侧跨度
  转录 = matched ≥ 0.95 且 skipped ≤ 0.05
  节引 = matched ≥ 0.80 且 skipped > 0.05        (探原照抄但跳过约言中间段)
  改写 = 0.30 ≤ matched < 0.80
  无着落 = matched < 0.30                        (候选:约言今本无此文)
canary:①正对照(取自约言实文)②负对照(注入伪引文)③翻面(已知佚文 ch151 须判无着落)④阈值敏感性(±0.05 两档同报)
"""
import sys, os, re
from difflib import SequenceMatcher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TANYUAN = os.path.join(ROOT, '书籍', '命理探原')
YUEYAN = os.path.join(ROOT, '书籍', '命理约言')
CJK = re.compile(r'[^一-鿿]')
norm = lambda s: CJK.sub('', s)

CITE = re.compile(r'(陈素庵(?:曰|云|则谓)|素庵老人曰|素庵曰|《命理约言》(?:云|谓|曰)?|《子平约言》云|约言云)')
STOP_WIDE = re.compile(r'(陈素庵(?:曰|云|则谓)|素庵老人曰|素庵曰|《命理约言》|沈孝瞻曰|徐乐吾曰|任铁樵曰|万育吾曰|余按|树珊按|按[：:])')
# ★严界:再加「他书引文」与「探原自述」两类断点——首跑发现宽界会跑过头,把《协纪辨方》云、
#   《三才分类粹言》则谓、以及袁树珊自己的「然余历观…」都算进引文段(见备忘二一七续 §三)
STOP_TIGHT = re.compile(r'(陈素庵(?:曰|云|则谓)|素庵老人曰|素庵曰|《[^》]{1,10}》(?:云|曰|谓|则谓)?|沈孝瞻曰|徐乐吾曰|任铁樵曰|万育吾曰|余按|树珊按|按[：:]|然余|余历观|愚按|树珊)')
STOP = STOP_TIGHT
CHAIN = {'ch%03d' % i for i in range(79, 88)}      # 九篇链,已另件逐篇对校

def load(d):
    out = {}
    for f in sorted(os.listdir(d)):
        if f.endswith('.txt'):
            with open(os.path.join(d, f), encoding='utf-8', errors='replace') as fh:
                out[f[:-4]] = fh.read()
    return out

def sites(tan, stop_re=None):
    stop_re = stop_re or STOP
    found = []
    for ch, text in tan.items():
        for m in CITE.finditer(text):
            tail = text[m.end():m.end() + 400]
            stop = stop_re.search(tail)
            seg = tail[:stop.start()] if stop else tail
            seg = norm(seg)
            if len(seg) >= 20:
                found.append((ch, m.group(0), seg))
    return sorted(found, key=lambda x: (x[0], x[1]))

def best_match(seg, yy):
    best = (0.0, 0.0, None, 0)
    for ch, text in yy.items():
        sm = SequenceMatcher(None, seg, text, autojunk=False)
        blocks = [x for x in sm.get_matching_blocks() if x.size >= 4]   # 只算实块,一两字重合是汉字常态
        if not blocks:
            continue
        matched = sum(x.size for x in blocks)
        span = (blocks[-1].b + blocks[-1].size) - blocks[0].b
        skipped = (span - matched) / span if span > 0 else 0.0
        r = matched / len(seg)
        if r > best[0]:
            best = (r, skipped, ch, max(b.size for b in blocks))
    return best

def classify(r, skipped, lo=0.30, mid=0.80, hi=0.95, gap=0.05):
    if r >= hi and skipped <= gap:
        return '转录'
    if r >= mid:
        return '节引'
    if r >= lo:
        return '改写'
    return '无着落'

def run(tan, yy, stop_re=None, **kw):
    rows = []
    for ch, cue, seg in sites(tan, stop_re):
        r, sk, ych, lcs = best_match(seg, yy)
        rows.append((ch, cue, len(seg), r, sk, ych, lcs, classify(r, sk, **kw)))
    return rows

TAN = load(TANYUAN)
YY = {k: norm(v) for k, v in load(YUEYAN).items()}   # ★两侧同归一:此前约言侧未去标点,正对照只能到 0.94(canary 抓出)
ROWS = run(TAN, YY)

def section1():
    forms = {}
    for ch, cue, _ in sites(TAN):
        forms[cue] = forms.get(cue, 0) + 1
    chain_hits = sorted({ch for ch, _, _ in sites(TAN) if ch in CHAIN})
    print('一、普查(只数源文 .txt、只收引语式):引文段 %d 处;引语形式 %s' % (len(ROWS), forms))
    print('   其中落在九篇链(ch079–087)内的 %d 处:%s;链外 %d 处' % (len(chain_hits), chain_hits, len(ROWS) - len(chain_hits)))
    print('   ★与总览 §六「余 44 处」不合:44 出自 Codex 批次86,未见其口径说明;本件口径写在文件头,差异照实报，不改总览。')
    return len(ROWS) >= 20 and '陈素庵曰' in forms

def section2():
    cnt = {}
    for row in ROWS:
        cnt[row[7]] = cnt.get(row[7], 0) + 1
    print('二、四分类(judge 见文件头):%s;闭合 %d = %d %s' % (cnt, sum(cnt.values()), len(ROWS), sum(cnt.values()) == len(ROWS)))
    for k in ('转录', '节引', '改写', '无着落'):
        chs = [f'{r[0]}({r[1]},{r[2]}字,配{r[5]},覆{r[3]:.2f})' for r in ROWS if r[7] == k]
        print('   %-4s %d  %s' % (k, cnt.get(k, 0), '; '.join(chs) if chs else '—'))
    return sum(cnt.values()) == len(ROWS) and cnt.get('无着落', 0) >= 1

def section3():
    print('三、无着落者逐条(候选:约言今本无此文;★最长匹配块短才是真候选)')
    for r in ROWS:
        if r[7] == '无着落':
            seg = [s for c, q, s in sites(TAN) if c == r[0] and q == r[1]][0]
            print('   ── %s %s %d字 覆盖%.2f 最长块%d' % (r[0], r[1], r[2], r[3], r[6]))
            print('      %s%s' % (seg[:90], '…' if len(seg) > 90 else ''))
    return True

def section4():
    pos = list(YY.values())[3][3000:3200]
    neg = '此段系注入之伪引文并无出处专为负对照而设故当报无着落此句重复以足字数此段系注入之伪引文并无出处'
    pr, pk, _, _ = best_match(pos, YY)
    nr, nk, _, _ = best_match(neg, YY)
    ch151 = [s for c, q, s in sites(TAN) if c == 'ch151']
    fr = best_match(ch151[0], YY)[0] if ch151 else None
    print('四、canary:正对照 覆盖%.2f→%s(应转录) | 负对照 覆盖%.2f→%s(应无着落) | ch151 已知佚文 覆盖%s→%s(应无着落)'
          % (pr, classify(pr, pk), nr, classify(nr, nk), ('%.2f' % fr) if fr is not None else '未取到',
             classify(fr, 0) if fr is not None else '—'))
    return classify(pr, pk) == '转录' and classify(nr, nk) == '无着落' and fr is not None and fr < 0.30

def section5():
    base = {}
    for row in ROWS:
        base[row[7]] = base.get(row[7], 0) + 1
    out = {}
    for d in (-0.05, 0.05):
        rows = run(TAN, YY, lo=0.30 + d, mid=0.80 + d, hi=min(0.99, 0.95 + d))
        c = {}
        for row in rows:
            c[row[7]] = c.get(row[7], 0) + 1
        out['阈值%+0.2f' % d] = c
    print('五、阈值敏感性:基准%s | %s' % (base, out))
    counts = {k: v.get('无着落', 0) for k, v in out.items()}
    swing = max(abs(v - base.get('无着落', 0)) for v in counts.values())
    border = [r[0] for r in ROWS if 0.25 <= r[3] <= 0.35]
    print('   ⇒ 「无着落」档:基准 %d,±0.05 阈值下 %s(摆动 %d 处);处在判据边界(覆盖 0.25–0.35)的是 %s'
          % (base.get('无着落', 0), counts, swing, border))
    print('   ★摆动的那一处不得当作定论:它只是卡在阈值上,须人工判读。')
    return swing <= 1 and border == ['ch040', 'ch058']

def section6():
    wide = run(TAN, YY, STOP_WIDE)
    cw, ct = {}, {}
    for r in wide:
        cw[r[7]] = cw.get(r[7], 0) + 1
    for r in ROWS:
        ct[r[7]] = ct.get(r[7], 0) + 1
    wl = {r[0]: r[2] for r in wide}
    tl = {r[0]: r[2] for r in ROWS}
    shrunk = sorted([c for c in tl if wl.get(c, 0) - tl[c] >= 30], key=lambda x: tl[x])
    print('六、段界敏感性(宽界＝只断在他处引语;严界＝再断在他书书名与探原自述):')
    print('   宽界 %s | 严界 %s' % (cw, ct))
    print('   严界后引文段明显变短(≥30 字)的章:%s ⇒ 这些章的宽界读数把别书引文或袁氏按语算进了引文' % shrunk)
    print('   ★分类对段界敏感,故本件以严界为准,宽界并报;单章判读仍须看原文。')
    return cw != ct and len(shrunk) >= 3

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5(), section6()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
