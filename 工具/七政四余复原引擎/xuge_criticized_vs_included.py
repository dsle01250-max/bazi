#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批虚格的书,自己收不收那些格?——渊海 / 神峰 / 真诠 三书对照
============================================================
起因(2026-08-27 蒸馏三书):神峰通考 ch006「总论子平谬说类」逐格批了日贵/日德/魁罡/
六壬趋艮/六甲趋乾/勾陈得位/从革,**而 ch049-ch055 又逐格给了它们专章**。
渊海 ch066 批「飞天禄马、倒冲、井栏叉」,ch105/ch107/ch114 也各有专章。
⇒ 「批」与「收」并存。这是编纂层的事实,肉眼数不可靠,故建机械件。

本件回答一个问题:
  每本书**自己批过的格**,在**它自己的目录里**有没有专章?
  三分类:目录标题**精确含**该名 / 经**别名表**匹配 / **未收**。三类计数必须闭合。

★别名表是判断,不是事实 —— 每条都写明理由,且与"精确含"分开计数,
  以便读者自行决定接不接受(如「五行具足」vs 渊海「五行俱足格」= 具/俱 异体)。

不做:不判断"批而收录"是好是坏,不推断编纂动机。

用法:
  python 工具/七政四余复原引擎/xuge_criticized_vs_included.py
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')

# ── 三书各自批过的格(逐条给出处) ────────────────────────────────
CRITICIZED = {
    '渊海子平（全本）': {
        'src': 'ch066 论日为主:「倘有妄立格局,从列其名而无实用,其飞天禄马、倒冲、井栏叉即伤官」',
        'names': ['飞天禄马', '倒冲', '井栏叉'],
    },
    '神峰通考': {
        'src': 'ch006 总论子平谬说类(以●逐格标出)',
        'names': ['日贵格', '日德格', '魁罡格', '六壬趋艮', '六甲趋乾', '勾陈得位', '从革格'],
    },
    '子平真诠': {
        'src': 'ch050 论杂格:「拱禄、拱贵、趋乾、归禄、夹戌、鼠贵、骑龙、日贵、日德、富禄、'
               '魁罡、食神时墓、两干不杂、干支一气、五行具足之类,一切无理之格,既置勿取」',
        'names': ['拱禄', '拱贵', '趋乾', '归禄', '夹戌', '鼠贵', '骑龙', '日贵', '日德',
                  '富禄', '魁罡', '食神时墓', '两干不杂', '干支一气', '五行具足'],
    },
}

# ── 别名表:被批名 → 该书目录中的等价篇名。**每条都是判断,附理由** ──
ALIAS = {
    ('渊海子平（全本）', '飞天禄马'): ('飞天禄马格', '同名加“格”字'),
    ('子平真诠', '趋乾'): (None, '真诠无此专章'),
    ('子平真诠', '干支一气'): (None, '真诠无此专章'),
    ('子平真诠', '五行具足'): (None, '真诠无此专章'),
    ('神峰通考', '六壬趋艮'): ('六壬趋艮格', '同名加“格”字'),
    ('神峰通考', '六甲趋乾'): ('六甲趋乾格', '同名加“格”字'),
    ('神峰通考', '勾陈得位'): ('勾陈得位格', '同名加“格”字'),
}
# 跨书查"若这些格出现在渊海目录里叫什么"用的通用别名(仅用于 §二 附表)
GENERIC_ALIAS = {
    '趋乾': ('六甲趋乾格', '渊海/神峰均作“六甲趋乾格”'),
    '鼠贵': ('鼠贵格', '渊海分“乙巳鼠贵格”“六乙鼠贵格”两章'),
    '骑龙': ('壬骑龙背格', '渊海作“壬骑龙背格”'),
    '干支一气': ('天元一气', '渊海作“天元一气”(另有“支辰一字”)'),
    '五行具足': ('五行俱足格', '具/俱 异体字'),
    '食神时墓': ('论时墓', '渊海作“论时墓”'),
    # ★2026-08-27 已由文本证据坐实(原标“存疑不判”):命理约言看拱夹法明言
    #   「旧书有**夹邱拱财格**,取**癸酉日癸亥时,拱夹戌中丁火为财**」,
    #   而渊海 ch139「夹丘格」自注「**亦名拱财**」且举例正含「癸酉日、癸亥时」
    #   ⇒ 夹戌(真诠)=夹丘(渊海)=夹丘拱财(神峰 ch045)=夹邱拱财(约言),同一格。
    '夹戌': ('夹丘', '约言「夹邱拱财格·癸酉日癸亥时拱戌中丁火为财」≡渊海 ch139「夹丘格·亦名拱财」同例'),
    # 「富禄」全仓检索 0 处(含“富禄格”)。神峰 ch048 有“专禄格”,但**无证据**
    #   支持 富禄=专禄,故仍判未对上,不猜。
    '富禄': (None, '★未对上:全仓无“富禄格”;“专禄格”仅为**未证假说**,不采'),
}


def titles_of(book):
    out = {}
    d = os.path.join(BOOKS, book)
    for name in sorted(os.listdir(d)):
        if not re.match(r'^ch\d+\.txt$', name):
            continue
        with open(os.path.join(d, name), encoding='utf-8') as f:
            first = f.readline().strip()
        m = re.match(r'^#\s*(.+)$', first)
        out[name.replace('.txt', '')] = m.group(1).strip() if m else ''
    return out


def classify(book, names, titles):
    exact, aliased, absent = [], [], []
    for n in names:
        hit = [ch for ch, t in titles.items() if n in t]
        if hit:
            exact.append((n, hit))
            continue
        al = ALIAS.get((book, n))
        if al and al[0]:
            hit2 = [ch for ch, t in titles.items() if al[0] in t]
            if hit2:
                aliased.append((n, al[0], al[1], hit2))
                continue
        absent.append((n, (al[1] if al else '目录无匹配')))
    return exact, aliased, absent


def main():
    print('=' * 76)
    print('批过虚格的书,自己收不收那些格?  渊海 / 神峰 / 真诠')
    print('=' * 76)

    summary = []
    for book, info in CRITICIZED.items():
        titles = titles_of(book)
        exact, aliased, absent = classify(book, info['names'], titles)
        tot = len(exact) + len(aliased) + len(absent)
        print('\n〖%s〗共 %d 章' % (book, len(titles)))
        print('  批的出处:%s' % info['src'][:70] + ('…' if len(info['src']) > 70 else ''))
        print('  批过的格 %d 个 ⇒ 精确收录 %d / 别名收录 %d / 未收 %d  ⇒ 闭合 %s'
              % (len(info['names']), len(exact), len(aliased), len(absent),
                 tot == len(info['names'])))
        assert tot == len(info['names']), 'P2 分类计数不闭合:%s' % book
        for n, chs in exact:
            print('   ✓收 %-10s → %s' % (n, ' '.join('%s「%s」' % (c, titles[c]) for c in chs)))
        for n, alname, why, chs in aliased:
            print('   ✓收(别名) %-8s → %s  〔%s〕'
                  % (n, ' '.join('%s「%s」' % (c, titles[c]) for c in chs), why))
        for n, why in absent:
            print('   ✗未收 %-10s 〔%s〕' % (n, why))
        summary.append((book, len(info['names']), len(exact) + len(aliased), len(absent)))

    print('\n' + '=' * 76)
    print('  ── 小结:批 vs 收 ──')
    for book, n, inc, ab in summary:
        print('   %-14s 批 %2d 个,自己收了 %2d 个,未收 %2d 个' % (book, n, inc, ab))
    print('   ⇒ 「批而收录」与「批而不收」是两种编纂处置,**数上可区分**。')

    # ── 附:真诠所废之格,在渊海目录里各叫什么 ──
    print('\n  ── 附:真诠 ch050 所废 15 类,在渊海目录中的对应 ──')
    ytitles = titles_of('渊海子平（全本）')
    hit, miss = [], []
    for n in CRITICIZED['子平真诠']['names']:
        chs = [ch for ch, t in ytitles.items() if n in t]
        if chs:
            hit.append((n, chs, '精确'))
            continue
        ga = GENERIC_ALIAS.get(n)
        if ga and ga[0]:
            chs2 = [ch for ch, t in ytitles.items() if ga[0] in t]
            if chs2:
                hit.append((n, chs2, ga[1]))
                continue
        miss.append((n, ga[1] if ga else '渊海目录无匹配'))
    print('   对上 %d / 未对上 %d ⇒ 合计 %d,应为 15,闭合 %s'
          % (len(hit), len(miss), len(hit) + len(miss), len(hit) + len(miss) == 15))
    assert len(hit) + len(miss) == 15, 'P2 附表计数不闭合'
    for n, chs, why in hit:
        print('   ✓ %-10s → %s  〔%s〕'
              % (n, ' '.join('%s「%s」' % (c, ytitles[c]) for c in chs), why))
    for n, why in miss:
        print('   ? %-10s 〔%s〕' % (n, why))

    # ── canary ──
    print('\n  ── canary ──')
    fake = {'X': 'ch999「虚构格」'}
    c1 = classify('神峰通考', ['虚构不存在格'], titles_of('神峰通考'))
    print('   ★负canary:查一个书中没有的格 ⇒ 未收 %d(应=1)' % len(c1[2]))
    c2 = classify('神峰通考', ['日贵格'], titles_of('神峰通考'))
    print('   ★正canary:查已知有专章的「日贵格」⇒ 精确收录 %d(应=1)' % len(c2[0]))
    c3 = classify('子平真诠', ['日贵'], titles_of('子平真诠'))
    print('   ★对照canary:真诠查「日贵」⇒ 精确收录 %d(应=0,真诠无该专章)' % len(c3[0]))
    ok = len(c1[2]) == 1 and len(c2[0]) == 1 and len(c3[0]) == 0
    print('\n' + '=' * 76)
    print('  限:①只看**目录标题**,正文内嵌讨论不算"收录";②别名表是判断非事实,已分开计数;'
          '③「夹戌」已由约言+渊海同例坐实(见 GENERIC_ALIAS 注),「富禄」全仓无对应**仍不判**;'
          '④不判断编纂动机;⑤命理约言体例是「看X法」非逐格设章,不入本表,其处置见备忘。')
    print('=' * 76)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
