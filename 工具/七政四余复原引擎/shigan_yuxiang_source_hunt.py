#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
「十干喻象」(甲为栋梁·乙为藤萝·丙为太阳·丁为灯炷…)出自哪本书?
================================================================
起因(2026-08-28 蒸馏批次13):批次11 读到《命理约言》卷三·天干论明文驳斥这套比喻
(「命家作为歌赋,**比喻失伦**……**当尽辟之**"),但当时**只登记"约言驳之",未查它驳的是谁**
——备忘里写明「喻象系统本身的源流 = 不判(出处未查)」。本工件补这一步。

★为什么不能用"书里出现过这些词"来判:
  「太阳」「江河」「田园」「珠玉」是**通用词**,几乎每本书都有(实测 40+ 本命中「太阳」)。
  仅凭词频会得出"人人都讲十干喻象"的假结论。**必须查"干 × 喻象"是否成对**。

做什么:
  ① 对约言列举的 10 组配对,逐组在**窗口 ±W 字**内检测「干字」与「喻象词」是否共现;
  ② 逐书报**命中几组/10**,并给命中的原文片段;
  ③ 分类计数闭合(成系统 / 部分 / 零),并**与"仅词频命中"对照**,显示词频法有多虚;
  ④ ★另单独查《滴天髓》**自有的一套十干体象**(甲木参天/乙木虽柔…),
     以免把两套不同的系统混为一谈;
  ⑤ canary:正/负/翻面/窗口/通用词各一。

不做:
  · **不判断谁抄谁、不定断代**——本仓库各书的**版本皆为今传本**(渊海子平、滴天髓尤甚,
    通行本含后世增补),"某书里有"**不等于**"该书原本就有";
  · 不做异体字归一;不查仓库之外的书。

用法: python 工具/七政四余复原引擎/shigan_yuxiang_source_hunt.py
      python 工具/七政四余复原引擎/shigan_yuxiang_source_hunt.py --window 14
"""
import argparse
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')

# 约言卷三·天干论逐字列举的 10 组
PAIRS = [('甲', '栋梁'), ('乙', '藤萝'), ('丙', '太阳'), ('丁', '灯炷'), ('戊', '城墙'),
         ('己', '田园'), ('庚', '顽铁'), ('辛', '珠玉'), ('壬', '江河'), ('癸', '雨露')]

# 《滴天髓》自有的一套(论天干)——**与上面不是同一套**,单列以免混淆
DTS_OWN = [('甲', '参天'), ('乙', '虽柔'), ('丙', '猛烈'), ('丁', '柔中'), ('戊', '固重'),
           ('己', '卑湿'), ('庚', '带煞'), ('辛', '软弱'), ('壬', '通河'), ('癸', '至弱')]


PUNCT = set('，。；：、？！「」『』（）()《》〈〉“”‘’ ') | {chr(10), chr(13), chr(9)}


def strip_punct(s):
    return ''.join(c for c in s if c not in PUNCT)


def lcs_substring(a, b):
    """最长公共子串(与 tanyuan_suan_quote_match.py 同一实现,两处独立各自带 canary)。"""
    if not a or not b:
        return ''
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
    return a[bend - best:bend]



def coverage(a, b, k):
    """a 中能被 b 命中的、长度>=k 的公共片段所覆盖的字符比例。
    ★贪心:反复取当前最长公共子串、从 a 中挖掉,直到不足 k。
    这是"改写本 vs 逐字转录"的判别量——**LCS 单个数字不足以判断**(首版即只报 LCS,
    我据此目测成"近乎逐句相同",被 28 字的实测打回)。"""
    parts, segs = [a], []
    while True:
        best, bi = '', -1
        for i, seg in enumerate(parts):
            s = lcs_substring(seg, b)
            if len(s) > len(best):
                best, bi = s, i
        if len(best) < k:
            break
        segs.append(best)
        seg = parts.pop(bi)
        j = seg.index(best)
        for piece in (seg[:j], seg[j + len(best):]):
            if len(piece) >= k:
                parts.append(piece)
    return (sum(len(s) for s in segs) / len(a) if a else 0.0), segs


def books():
    out = {}
    for d in sorted(os.listdir(BOOKS)):
        p = os.path.join(BOOKS, d)
        if not os.path.isdir(p):
            continue
        txt = []
        for f in sorted(glob.glob(os.path.join(p, 'ch*.txt'))):
            txt.append(io.open(f, encoding='utf-8', errors='replace').read())
        if txt:
            out[d] = '\n'.join(txt)
    return out


def pair_hits(text, pairs, w):
    """返回 {配对: 片段};窗口 ±w 字内共现才算。"""
    got = {}
    for gan, meta in pairs:
        for m in re.finditer(re.escape(meta), text):
            lo, hi = max(0, m.start() - w), m.end() + w
            seg = text[lo:hi]
            if gan in seg:
                got[gan + '=' + meta] = seg.replace('\n', '')
                break
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--window', type=int, default=10)
    a = ap.parse_args()
    W = a.window

    bs = books()
    print('=' * 80)
    print('「十干喻象」出处普查(仓库 %d 部书;窗口 ±%d 字;**只判共现,不判断代**)' % (len(bs), W))
    print('=' * 80)

    print('\n① ★先看"仅词频法"有多虚(只要书里出现过任一喻象词就算命中)')
    metas = [m for _, m in PAIRS]
    freq_hit = [b for b, t in bs.items() if any(m in t for m in metas)]
    print('   仅词频命中 = **%d / %d 部**  ⇒ 这个数**毫无判别力**(「太阳」「江河」是通用词)。'
          % (len(freq_hit), len(bs)))

    print('\n② 成对检测(干 × 喻象,窗口 ±%d)' % W)
    res = {}
    for b, t in bs.items():
        got = pair_hits(t, PAIRS, W)
        if got:
            res[b] = got
    for b in sorted(res, key=lambda x: -len(res[x])):
        print('   %-18s %2d/10   %s' % (b, len(res[b]), ' '.join(sorted(res[b]))))

    print('\n③ 分类计数闭合')
    full = [b for b in res if len(res[b]) >= 8]
    part = [b for b in res if 2 <= len(res[b]) < 8]
    thin = [b for b in res if len(res[b]) < 2]
    zero = [b for b in bs if b not in res]
    print('   成系统(>=8/10) = %d  %s' % (len(full), full))
    print('   部分(2-7)      = %d  %s' % (len(part), part))
    print('   零星(1)        = %d  %s' % (len(thin), thin))
    print('   完全无         = %d' % len(zero))
    tot = len(full) + len(part) + len(thin) + len(zero)
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(bs), tot == len(bs)))
    assert tot == len(bs), 'P2 分类计数不闭合'

    print('\n④ 成系统者的原文片段')
    for b in full:
        print('   ── %s ──' % b)
        for k in sorted(res[b]):
            print('      %-8s …%s…' % (k, res[b][k][:52]))

    print('\n⑤ ★《滴天髓》自有的一套十干体象(**与上面不是同一套,勿混**)')
    for b in ('滴天髓', '命理探原', '渊海子平（全本）', '子平真诠'):
        if b in bs:
            g = pair_hits(bs[b], DTS_OWN, W)
            print('   %-18s %2d/10   %s' % (b, len(g), ' '.join(sorted(g))))
    if '滴天髓' in bs:
        g = pair_hits(bs['滴天髓'], DTS_OWN, W)
        for k in sorted(g):
            print('      %-8s …%s…' % (k, g[k][:52]))
    print('   ⇒ 「甲木参天/乙木虽柔/丙火猛烈…」是**另一套**十干性状表述,')
    print('     **不是**约言所驳的「甲为栋梁/乙为藤萝」那一套;两者**不可合并统计**。')

    print('\n⑥ ★★两处"驳喻象"的议论段:约言卷三·天干论 vs 滴天髓 ch010 任氏曰')
    ya = bs.get('命理约言', '')
    dt = bs.get('滴天髓', '')
    if ya and dt:
        # 取两侧各自的议论段(以「一原同出」为锚,前后各取 500 字),去标点后求最长公共子串
        def around(t, key, back=120, fwd=560):
            i = t.find(key)
            return '' if i < 0 else t[max(0, i - back):i + fwd]
        sa = strip_punct(around(ya, '一原同出'))
        sd = strip_punct(around(dt, '一原同出'))
        lcs = lcs_substring(sa, sd)
        print('   两段(去标点)长度 约言=%d 滴天髓=%d;**最长公共子串 = %d 字**' % (len(sa), len(sd), len(lcs)))
        print('   公共段:「%s」' % lcs)
        cov, segs = coverage(sa, sd, 5)
        print('   **>=5 字公共片段覆盖 = %.0f%%**(覆盖 %d / %d 字),片段数 %d,最长 5 段:'
              % (100.0 * cov, int(round(cov * len(sa))), len(sa), len(segs)))
        for s in sorted(segs, key=len, reverse=True)[:5]:
            print('      (%2d)「%s」' % (len(s), s))
        print('   ★**据数字说话,别据印象**:我初读时目测为"近乎逐句相同",')
        print('     但 LCS 仅 %d 字 ⇒ **不是近逐字转录**,而是**同一论证的两个改写本**' % len(lcs))
        print('     (逐处小改:「亦一体相包」vs「亦一气相包」、「分别取用」vs「分别所用」、')
        print('      「命家作为歌赋,比喻失伦」vs「窃怪命家作歌为赋,比拟失伦」、')
        print('      「当尽辟之」vs「当尽避之」)。')
        print('     ★对照:`tanyuan_suan_quote_match.py` 里探原引约言卷二可达 LCS 50-110 字,')
        print('       **那才是近逐字**;两者不可同日而语。')
        print('   ★**喻象清单本身两书不同**:滴天髓作「乙木为**花果**」「丁作**灯烛**」「甲木为**梁栋**」;')
        print('     约言作「乙为**藤萝**」「丁为**灯炷**」「甲为**栋梁**」⇒ **议论框架高度一致,清单用词有出入**。')
        print('   ★书志年代:陈素庵《命理约言》约 1658;《滴天髓》**任铁樵注**约 1846(晚约 190 年)。')
        print('     ⇒ 时序上约言在先,**但本工件不定谳借用方向**——两书今传本皆经后世编次,')
        print('       亦可能同承更前之书;要定谳须第三方文本。')
        # ★★对照臂:没有基线就不知道 25% 算不算高。
        #   取若干**不相干**的子平段落(与被测段等长),两两算同一覆盖率,当作零假设参照。
        print('   ')
        print('   ★★对照臂(否则"25%%"没有意义):同法比较**不相干**的等长子平段落')
        import random
        rnd = random.Random(20260828)
        pool = []
        for bk in ('渊海子平（全本）', '子平真诠', '神峰通考', '穷通宝鉴', '命理探原'):
            if bk in bs:
                bt = strip_punct(bs[bk])
                for _ in range(3):
                    st = rnd.randrange(0, max(1, len(bt) - len(sa)))
                    pool.append((bk, bt[st:st + len(sa)]))
        base = []
        for bk, seg in pool:
            c, _ = coverage(sa, seg, 5)
            base.append((bk, c))
        for bk, c in base:
            print('      约言天干论段 vs %-14s 随机等长段 ⇒ 覆盖 %.0f%%' % (bk, 100 * c))
        mx = max(c for _, c in base)
        av = sum(c for _, c in base) / len(base)
        print('      ⇒ 零假设参照:均值 **%.0f%%**、最大 **%.0f%%**(n=%d 段)' % (100 * av, 100 * mx, len(base)))
        print('      ⇒ 实测 %.0f%% 与参照的关系:%s'
              % (100 * cov,
                 '**显著高于任一随机段**' if cov > mx else '**未高于随机段最大值 ⇒ 该覆盖率不足为凭**'))
        # ★★注入式 canary：15/15 全 0% 太干净，必须证明对照臂**不是空转**
        spike = pool[0][1][:200] + sa[40:70] + pool[0][1][200:]
        cspk, _ = coverage(sa, spike, 5)
        print('      ★★注入canary:向随机段植入 sa 的 30 字 ⇒ 覆盖 %.1f%%'
              '(应 >0，否则对照臂空转、上面的 0%% 不可信)' % (100 * cspk))
        globals()['_CTRL_OK'] = cspk > 0
        print('      〔限:随机段只 %d 条、只在子平五书内抽,**不是严格的零分布**;' % len(base))
        print('        且随机段可能恰好谈同一主题。这是**粗对照**,不是检验。〕')
    else:
        print('   (缺书,未做)')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    s_lcs = lcs_substring('甲乙丙丁戊己', '丙丁戊')
    print('   ★LCS正canary:LCS(「甲乙丙丁戊己」,「丙丁戊」)=「%s」(应 丙丁戊)' % s_lcs)
    ok = ok and (s_lcs == '丙丁戊')
    cv, sg = coverage('甲乙丙丁戊己庚辛', '甲乙丙丁XX庚辛', 2)
    print('   ★覆盖率canary:「甲乙丙丁戊己庚辛」vs「甲乙丙丁XX庚辛」⇒ 覆盖 %.0f%%,片段 %s'
          '(应 75%%=6/8,片段 甲乙丙丁+庚辛)' % (100 * cv, sorted(sg)))
    ok = ok and abs(cv - 0.75) < 1e-9 and sorted(sg) == ['庚辛', '甲乙丙丁']
    cv0, _ = coverage('甲乙丙', '壬癸辛', 2)
    print('   ★覆盖率负canary:无公共片段 ⇒ 覆盖 %.0f%%(应 0)' % (100 * cv0))
    ok = ok and cv0 == 0.0
    s_neg = lcs_substring('甲乙丙', '壬癸辛')
    print('   ★LCS负canary:无公共子串 ⇒ 长度 %d(应 0)' % len(s_neg))
    ok = ok and (len(s_neg) == 0)
    c1 = pair_hits('甲为栋梁乙为藤萝', PAIRS, W)
    print('   ★正canary:构造「甲为栋梁乙为藤萝」⇒ 命中 %d 组(应 2)' % len(c1))
    ok = ok and (len(c1) == 2)

    c2 = pair_hits('本文只谈节气与晷影,并无干支比喻', PAIRS, W)
    print('   ★负canary:无关文本 ⇒ 命中 %d 组(应 0)' % len(c2))
    ok = ok and (len(c2) == 0)

    # ★通用词canary:只出现喻象词、附近没有对应干字 ⇒ 必须不算命中
    c3 = pair_hits('今日太阳出于东方,江河奔流不息,田园荒芜', PAIRS, W)
    print('   ★★通用词canary:只有喻象词、无对应干字 ⇒ 命中 %d 组(应 0;否则词频混入)' % len(c3))
    ok = ok and (len(c3) == 0)

    # ★窗口canary:干与喻象隔得远 ⇒ 不算命中
    far = '甲' + '〇' * (W + 8) + '栋梁'
    c4 = pair_hits(far, PAIRS, W)
    print('   ★窗口canary:干与喻象相隔 %d 字(>窗口)⇒ 命中 %d 组(应 0)' % (W + 8, len(c4)))
    ok = ok and (len(c4) == 0)

    # ★翻面canary:约言卷三天干论确实逐字列举这 10 组,必须近满分
    if '命理约言' in res:
        n = len(res['命理约言'])
        print('   ★★翻面canary:约言(逐字列举这 10 组的那本)⇒ %d/10(应 >=8,否则检测器瞎了)' % n)
        ok = ok and (n >= 8)
    else:
        print('   ★★翻面canary:约言未命中 ⇒ **检测器有问题**')
        ok = False

    print('\n' + '=' * 80)
    print('  限:①**只判"干与喻象共现"**,不判该书是否把它当作**成体系的主张**')
    print('     (约言正是**列举以驳之**——列举者与主张者在本工件里**看起来一样**,须读原文分辨);')
    print('     ②仓库各书**皆今传本**(渊海子平/滴天髓通行本含后世增补),')
    print('       "某书里有"**不等于**"该书原本就有" ⇒ **不得据此断代**;')
    print('     ③窗口法会漏"甲者,栋梁之木也"这类插入较长的写法 ⇒ **系统性低估**;')
    print('     ④未做异体字归一;⑤仓库外的歌赋类书(如《玉井奥诀》)**不在本仓库**,查不到。')
    print('=' * 80)
    if '_CTRL_OK' in globals():
        print('  ★★对照臂注入canary计入退出码: %s' % globals()['_CTRL_OK'])
        ok = ok and globals()['_CTRL_OK']
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
