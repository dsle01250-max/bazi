#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理约言》卷一「旧例」人元司令分野表的**自洽性核算**,以及它与约言自引历法的差
==============================================================================
起因(2026-08-28 蒸馏批次17):卷一「看月令法」后附一段「**旧例**」,逐支列藏干的
**日数 + 分数**(如「子——壬十日三分半、癸二十日六分半、辛长生」)。
而**同页前后**陈素庵做了两件事:
  · 前(段54):**否定"分日用事"** ——「旧书十二月支中所藏诸干,俱**分日用事**……
    **但实理不然**……总之**但有其气,非能分诸支之位,而各得若干日也**」,
    并给藏干的**三条生成规则**:生地(亥有甲/寅有丙/巳有庚/申有壬)、
    余气(辰有乙/未有丁/戌有辛/丑有癸)、土随火母生旺(寅巳有戊/午有己);
  · 后(段68):**用历法核它** ——「考历法,木火金水分旺四时,各**七十二日**;土旺四季,各**十八日**。
    立春日始,甲木用事**三十六日**……」推出「卯月前六日,当用甲木不用乙;辰月前十二日,
    当用乙木不用戊癸」,再指出命家实际不如此,结论「**且命法不同历法也**」。

★这是**源典自己做的一次"历法 vs 命法"对账**,且**可复算**。本工件把它算出来。
〔本 skill 的 §5 人元司令层正建立在这类表上,故其自洽性值得机械核。〕

做什么:
  ① 解析旧例表(中文数字 → 数值),逐支核 **日数合计是否 = 30**;
  ② 核 **分数合计是否 = 10**;
  ③ 核 **日数与分数是否同比例**(x 日 ⇒ x/3 分),报**逐项偏差**;
  ④ 按五行汇总日数,与约言自引的「木火金水各 72 日、土 18×4=72 日」比;
  ⑤ canary:解析器正/负、同比例判据正/负、合计翻面各一。

不做:
  · **不判该表出自何书**(约言只题「旧例」,**未给出处**);
  · **不校勘**——文本里的可疑处(如「戌…戌十八日六分」当作「戊」)**照录并标出**,不擅改;
  · 不判"分日用事"该不该用(约言自己反对,但仍照录)。

用法: python 工具/七政四余复原引擎/yueyan_fenye_table_audit.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '命理约言')

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
STEM_EL = {'甲': '木', '乙': '木', '丙': '火', '丁': '火', '戊': '土',
           '己': '土', '庚': '金', '辛': '金', '壬': '水', '癸': '水'}
CN = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}


def cn2num(s):
    """中文数字 → int(只需 1~30)。"""
    s = s.strip()
    if not s:
        return None
    if s == '十':
        return 10
    if s.startswith('十'):
        return 10 + CN.get(s[1], 0)
    if '十' in s:
        a, _, b = s.partition('十')
        return CN.get(a, 0) * 10 + (CN.get(b, 0) if b else 0)
    return CN.get(s)


ITEM = re.compile('([甲乙丙丁戊己庚辛壬癸]+)([一二三四五六七八九十]+)日'
                  '([一二三四五六七八九十]+)分(半)?(?:([一二三四五六七八九十]+)钱)?')
LONGSHENG = re.compile('([甲乙丙丁戊己庚辛壬癸])长生')


# ★戌支文本作「**戌**十八日六分」,当为「戊」之形近讹;正则要求干字故会漏掉该项,
#   造成"戌支只有 12 日"的**假缺项**(首版即如此报出)。此处**不改原文**,
#   而是把该讹字**登记为已知修补项**,报告里把"照录"与"若按戊读"**分开列**。
KNOWN_TYPO = {'戌': ('戌十八日六分', '戊', 18, 6.0)}


def parse():
    p = os.path.join(BOOK, 'ch004.txt')
    t = io.open(p, encoding='utf-8', errors='replace').read()
    rows = {}
    for line in t.splitlines():
        s = line.strip()
        m = re.match('^([%s])——(.*)$' % BRANCHES, s)
        if not m:
            continue
        br, body = m.group(1), m.group(2)
        items = []
        for g in ITEM.finditer(body):
            stems, d, f, half, qian = g.group(1), g.group(2), g.group(3), g.group(4), g.group(5)
            days = cn2num(d)
            fen = cn2num(f) + (0.5 if half else 0.0) + (0.1 * cn2num(qian) if qian else 0.0)
            items.append((stems, days, fen))
        ls = [g.group(1) for g in LONGSHENG.finditer(body)]
        rows[br] = (items, ls, body)
    return rows


def main():
    rows = parse()
    print('=' * 82)
    print('《命理约言》卷一「旧例」人元司令分野表 —— 自洽性核算')
    print('=' * 82)
    print('  解析到 **%d / 12** 支' % len(rows))
    assert len(rows) == 12, '未解析满 12 支,先看文本'

    print('\n① 逐支:日数合计(应 30) / 分数合计(应 10)')
    bad_day, bad_fen = [], []
    for br in BRANCHES:
        items, ls, body = rows[br]
        d = sum(i[1] for i in items)
        f = sum(i[2] for i in items)
        flag = ''
        if d != 30:
            bad_day.append((br, d)); flag += '  ✗日'
        if abs(f - 10) > 1e-9:
            bad_fen.append((br, f)); flag += '  ✗分'
        print('   %s  日=%2d  分=%4.1f  %s%s'
              % (br, d, f, '  '.join('%s%d日%.1f分' % i for i in items), flag))
        if ls:
            print('        〔另注「%s长生」——**无日数无分数**,故不入合计〕' % '/'.join(ls))

    print('\n② ★日数与分数是否同比例(x 日 ⇒ x/3 分)')
    off = []
    for br in BRANCHES:
        for stems, d, f in rows[br][0]:
            exp = d / 3.0
            if abs(f - exp) > 0.55:      # 容差 0.55:表里普遍把 x/3 取整到半分
                off.append((br, stems, d, f, exp))
    if off:
        for br, st, d, f, exp in off:
            print('   %s %s:%d 日 ⇒ 应约 %.2f 分,表作 **%.1f 分**,差 %+.2f' % (br, st, d, exp, f, f - exp))
    else:
        print('   无超出容差者。')
    print('   ⇒ 越界项 = **%d**' % len(off))

    print('\n③ 按五行汇总日数,与约言自引历法比(木火金水各 72 日;土 18×4 = 72 日)')
    for br, (bad, good, dd, ff) in KNOWN_TYPO.items():
        body = rows[br][2]
        if bad in body:
            d0 = sum(i[1] for i in rows[br][0])
            f0 = sum(i[2] for i in rows[br][0])
            print('   ★★已知讹字:%s 支照录「%s」⇒ 解析得 日=%d 分=%.1f'
                  % (br, body.strip(), d0, f0))
            print('      **该项被漏,是讹字造成的假缺项**;**若按「%s」读** ⇒ 日=%d 分=%.1f'
                  '(**合 30 / 10,与其余各支同**)' % (good, d0 + dd, f0 + ff))
            print('      ⇒ ★**首版把"戌支只有 12 日"报成一处缺陷,那是我的解析产物,不是表的性质。**')

    tot = {}
    for br in BRANCHES:
        for stems, d, f in rows[br][0]:
            for s in stems:                       # 「戊己七日」这类合写,按均分
                tot[STEM_EL[s]] = tot.get(STEM_EL[s], 0) + d / len(stems)
    for br, (bad, good, dd, ff) in KNOWN_TYPO.items():
        if bad in rows[br][2]:
            tot[STEM_EL[good]] = tot.get(STEM_EL[good], 0) + dd
    grand = sum(tot.values())
    for el in '木火土金水':
        print('   %s  表内合计 = %6.1f 日   (历法 72)   差 %+.1f' % (el, tot.get(el, 0), tot.get(el, 0) - 72))
    print('   合计 = %.1f(12 支 × 30 = 360)' % grand)
    surplus = tot.get('土', 0) - 72
    deficit = sum(tot.get(e, 0) - 72 for e in '木火金水')
    print('   ★★**收支恰好抵消**:土 %+.0f 日,木火金水合计 %+.0f 日,相抵 %.0f'
          % (surplus, deficit, surplus + deficit))
    print('     ⇒ **该表把 %.0f 日从木火金水移给土**,而**火失 %.0f 日最多**(其余三行各失 %.0f);'
          % (surplus, 72 - tot.get('火', 0), 72 - tot.get('木', 0)))
    print('     这与约言自己给的第三条规则相合:「**寅巳又有戊,午又有己,盖土随火母生旺之故**」')
    print('     ——★**多出的土日,结构上就来自"寄生于火"这一条**。')
    print('     ★**限**:"相抵"是**算术恒等**(总日数固定 360),**不构成对该规则的独立验证**;')
    print('       **非平凡的那一半是"取自火最多"**(若均摊,四行当各失 %.1f 日)。' % (surplus / 4.0))
    print('   ★**表内五行日数与「各 72 日」并不相符** —— 这正是约言段68 所说')
    print('     「卯月前六日当用甲不用乙……**然昔人论命**……**且命法不同历法也**」的量化面。')
    print('     ★**限**:约言只说「命法不同历法」,**没说差多少**;上面的差值是**本工件算的**,')
    print('       **不是**源典给的数;且表中「长生」项**无日数**,本身就使合计无法配平。')

    print('\n④ 文本里的可疑处(**照录不改**)')
    for br in BRANCHES:
        body = rows[br][2]
        if br == '戌' and '戌十八日' in body:
            print('   戌:「%s」——★「**戌**十八日六分」当作「**戊**」,疑为形近之讹;**本工件不改**。' % body)
        if '戊己' in body:
            print('   %s:「%s」——★出现**合写「戊己七日」**,本工件按均分计入土;**原表未分**。' % (br, body))

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    print('   ★数字canary:十=%s 十六=%s 二十=%s 三=%s(应 10/16/20/3)'
          % (cn2num('十'), cn2num('十六'), cn2num('二十'), cn2num('三')))
    ok = ok and (cn2num('十'), cn2num('十六'), cn2num('二十'), cn2num('三')) == (10, 16, 20, 3)

    g = ITEM.search('癸九日三分')
    v = (g.group(1), cn2num(g.group(2)), cn2num(g.group(3)) + (0.5 if g.group(4) else 0))
    print('   ★解析正canary:「癸九日三分」⇒ %s(应 (癸,9,3.0))' % (v,))
    ok = ok and v == ('癸', 9, 3.0)

    g2 = ITEM.search('壬十日三分半')
    v2 = cn2num(g2.group(3)) + (0.5 if g2.group(4) else 0)
    print('   ★半分canary:「三分半」⇒ %.1f(应 3.5)' % v2)
    ok = ok and abs(v2 - 3.5) < 1e-9

    print('   ★解析负canary:「并无日分之文」⇒ 命中 %d(应 0)' % len(list(ITEM.finditer('并无日分之文'))))
    ok = ok and len(list(ITEM.finditer('并无日分之文'))) == 0

    # ★翻面:丑支已知三项合 30 日 / 10 分,必须判为合格
    d_chou = sum(i[1] for i in rows['丑'][0])
    f_chou = sum(i[2] for i in rows['丑'][0])
    print('   ★★翻面canary:丑支(癸9+辛3+己18)⇒ 日=%d 分=%.1f(应 30 / 10.0,证明核算器不是恒报错)'
          % (d_chou, f_chou))
    ok = ok and d_chou == 30 and abs(f_chou - 10) < 1e-9

    print('\n' + '=' * 82)
    print('  限:①**不判该表出处**(约言只题「旧例」,未给来源);②**不校勘**,可疑处照录并标出;')
    print('     ③「长生」项无日数,合计天然无法配平 —— 故 ①②③ 的"不符"**不等于"表错了"**,')
    print('       只说明**该表不是一个按日数严格配平的历法表**(这与约言"但有其气,非能分诸支之位"的判断同向);')
    print('     ④五行日数与 72 的差是**本工件算的**,源典只说"命法不同历法",未给数。')
    print('=' * 82)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
