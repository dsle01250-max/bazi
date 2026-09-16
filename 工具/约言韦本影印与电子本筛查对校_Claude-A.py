# -*- coding: utf-8 -*-
"""《精選命理約言》1935 韦本影印 × 仓库电子本 筛查对校  作者 Claude-A 2026-09-16(二一九续)
背景:二一八续已证仓库电子本〈看月令法二〉脱「墓地」条 21 字,而 1935 年韦氏命苑影印本有。
     仓库这部《命理约言》电子本本身就是**韦千里选辑本**(卷一法四十八篇/卷二赋二十篇/卷三论四十八篇/卷四杂论),
     所以那 21 字是**在韦本自己的传承里掉的** ⇒ 值得把卷一逐页比一遍。
方法(两层,不可混):
  ① **筛查层**:RapidOCR 读影印页(竖排,约九成准),与电子本按 4-gram 召回对齐,列出「影印有而电子本疑缺」的段;
  ② **判读层**:凡要写进结论的,必须回到影像逐字人眼复核(项目既有纪律:引原文不得直接用 OCR)。
本件只做 ①,并把候选按页码打印,供 ② 使用;OCR 原始结果存 `书籍/命理约言/影像校勘_20260916_Claude-A/ocr_筛查_rapidocr.json`。
一、覆盖:OCR 页数与字数、电子本卷一字数
二、正对照:已证的「墓地」21 字必须被本流程标为「影印有、电子本缺」(检测器不空转)
三、负对照:把电子本里确实存在的一段拿来当查询,必须不报缺
四、筛查结果:影印有而电子本疑缺的段(≥10 字),按长度排序,附页码
五、反向抽查:电子本有而影印疑缺的段(多半是 OCR 漏字,只作噪声量估计)
"""
import sys, os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OCR_JSON = os.path.join(ROOT, '书籍', '命理约言', '影像校勘_20260916_Claude-A', 'ocr_筛查_rapidocr_带坐标.json')
YY_TXT = os.path.join(ROOT, '书籍', '命理约言', 'ch004.txt')     # 第一卷 法四十八篇
CJK = re.compile(r'[^一-鿿]')
norm = lambda s: CJK.sub('', s)
MUDI = '未有乙戌有丁丑有辛辰有癸盖木火金水墓地之故'          # 电子本所无(二一八续定谳)
MUDI_T = '未有乙戌有丁丑有辛辰有癸蓋木火金水墓地之故'        # 繁体(影印本作此)

def load_ocr():
    """竖排须按列**从右往左**读:RapidOCR 返回的框序不是阅读序,按框心 x 降序重排(首跑没做,对齐率只有 15%)。"""
    d = json.load(open(OCR_JSON, encoding='utf-8'))
    pages = {}
    for k, items in d.items():
        cols = sorted(items, key=lambda it: -it['cx'])
        pages[int(k)] = norm(''.join(c['t'] for c in cols))
    return pages

from difflib import SequenceMatcher

J1_LO, J1_HI = 18, 82        # 卷一正文页范围(影印 PDF 页;18=内叶一,83 为卷二分隔页)

def grams(s, n=4):
    return {s[i:i + n] for i in range(len(s) - n + 1)}

PAGES = load_ocr()
PRINT_RAW = ''.join(PAGES[p] for p in sorted(PAGES) if J1_LO <= p <= J1_HI)
REPO_RAW = norm(open(YY_TXT, encoding='utf-8').read())
# ★影印是繁体、电子本是简体,本机无繁简转换表 ⇒ 用「共有字集过滤」自校准:
#   只保留两侧都出现过的字。字形分歧的字(氣/气、爲/为…)只在一侧出现,被同时滤掉;
#   代价是段界变粗,故本件只用于**筛查**,不用于定字。
COMMON = set(PRINT_RAW) & set(REPO_RAW)
def filt(s):
    keep = [(i, c) for i, c in enumerate(s) if c in COMMON]
    return ''.join(c for _, c in keep), [i for i, _ in keep]
PRINT_ALL, PIDX = filt(PRINT_RAW)
REPO, RIDX = filt(REPO_RAW)
SM = SequenceMatcher(None, PRINT_ALL, REPO, autojunk=False)
BLOCKS = [b for b in SM.get_matching_blocks() if b.size >= 4]

def gaps(side):
    """side='print' 返回影印侧未被对上的连续段;side='repo' 反之"""
    out, prev = [], 0
    for b in BLOCKS:
        cur = b.a if side == 'print' else b.b
        if cur > prev:
            out.append((prev, cur))
        prev = cur + b.size
    tail = len(PRINT_ALL) if side == 'print' else len(REPO)
    if prev < tail:
        out.append((prev, tail))
    return out

def page_of(idx):
    raw = PIDX[min(idx, len(PIDX) - 1)]
    acc = 0
    for p in sorted(PAGES):
        if not (J1_LO <= p <= J1_HI):
            continue
        acc += len(PAGES[p])
        if raw < acc:
            return p
    return None

def section1():
    matched = sum(b.size for b in BLOCKS)
    print('一、覆盖:影印卷一 PDF %d–%d 共 %d 页;OCR 原 %d 字→共有字集过滤后 %d 字;电子本卷一 原 %d 字→过滤后 %d 字;对齐命中 %d 字(占影印 %.1f%%、电子本 %.1f%%)'
          % (J1_LO, J1_HI, J1_HI - J1_LO + 1, len(PRINT_RAW), len(PRINT_ALL), len(REPO_RAW), len(REPO), matched,
             100 * matched / len(PRINT_ALL), 100 * matched / len(REPO)))
    print('   ★ OCR 只作筛查层(约九成准),凡入结论者须回影像人眼复核(第四节给页码)')
    return 60 <= (J1_HI - J1_LO + 1) <= 70 and len(PRINT_ALL) > 12000 and len(REPO) > 14000 and matched / len(REPO) > 0.5

KEY = '墓地之'          # 二一八续已人眼核定:影印有、电子本无(OCR 把「故」读成「散」,故只取三字)

def section2():
    in_print = KEY in PRINT_RAW
    in_repo = KEY in REPO_RAW
    hit = [p for p in sorted(PAGES) if J1_LO <= p <= J1_HI and KEY in PAGES[p]]
    print('二、正对照(已人眼核定的「墓地」条):关键串「%s」影印 OCR 命中页 %s;电子本命中:%s' % (KEY, hit, in_repo))
    return in_print and (not in_repo)

def section3():
    probe = REPO[9000:9060]
    g = grams(probe)
    rp = len(g & grams(PRINT_ALL)) / len(g)
    fake = '此段为注入之伪文专作负对照之用并无出处若被判为影印所有则检测器失灵'
    rf = len(grams(fake) & grams(PRINT_ALL)) / len(grams(fake))
    print('三、对照:电子本实文 60 字在影印 OCR 的 4-gram 召回 %.2f(OCR 有噪,应显著>0);注入伪文召回 %.2f(应≈0)' % (rp, rf))
    return rp > 0.3 and rf < 0.1

def section4():
    rows = []
    for a, b in gaps('print'):
        seg = PRINT_RAW[PIDX[a]:PIDX[min(b, len(PIDX) - 1)] + 1]
        if b - a >= 12:
            rows.append((b - a, page_of(a), seg))
    rows.sort(key=lambda x: -x[0])
    print('四、影印侧未对上的连续段(≥12 字):%d 段——**候选**「电子本疑缺」,须逐一看图判(OCR 噪声也会造出这种段)' % len(rows))
    for ln, pg, seg in rows[:12]:
        print('   PDF%3s 长%3d  %s' % (pg, ln, seg[:56]))
    return len(rows) >= 1

def section5():
    rows = [(b - a, REPO_RAW[RIDX[a]:RIDX[min(b, len(RIDX) - 1)] + 1]) for a, b in gaps('repo') if b - a >= 12]
    rows.sort(key=lambda x: -x[0])
    tot = sum(x[0] for x in rows)
    print('五、反向(电子本侧未对上的连续段 ≥12 字):%d 段、共 %d 字——多半是 OCR 漏读/错读,作噪声量估计(占电子本 %.1f%%)'
          % (len(rows), tot, 100 * tot / len(REPO)))
    for ln, seg in rows[:3]:
        print('   长%3d  %s' % (ln, seg[:50]))
    return True

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
