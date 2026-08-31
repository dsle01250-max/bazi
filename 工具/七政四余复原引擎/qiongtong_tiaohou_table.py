#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《穷通宝鉴》调候用神表抽取(十干 × 十二月 = 120 格)
==================================================
穷通宝鉴的取用法与《子平真诠》不同:真诠是「月令→十神→格局→顺逆用」,
穷通是「日干 × 月令 → 气候寒暖 → **直接点名天干**」(如「三月木气将竭,先取庚,次取壬」)。
卷首自陈:「本书**专论五行,不言八神**」。故其用神是**天干**,不是十神名。

本件做什么:
  把 120 格逐格定位到章、抽出该格的用神句与所点天干,**覆盖数必须闭合到 120**。

为什么要机械做:
  仓库本目录**不规整**,肉眼数必错——
   · 「卷七/卷八/卷九/卷十」四章**其实就是正月庚/辛/壬/癸**(目录标成卷名);
   · 「正二月甲木一例」「五六月甲木一例」「十一、二月戊土总论」= 一章覆盖两月;
   · 「三春/三夏/三秋/三冬X总论」= 季总论,不是某一月;
   · **九月甲木在仓库本中缺章**(已逐章确认,非检索遗漏)。

用法:
  python 工具/七政四余复原引擎/qiongtong_tiaohou_table.py           # 覆盖率报表
  python 工具/七政四余复原引擎/qiongtong_tiaohou_table.py --table    # 附 10×12 用神表
  python 工具/七政四余复原引擎/qiongtong_tiaohou_table.py --cell 甲 3 # 看某格原句
"""
import argparse
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '穷通宝鉴')

GAN = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸']
GAN_WX = {'甲': '木', '乙': '木', '丙': '火', '丁': '火', '戊': '土',
          '己': '土', '庚': '金', '辛': '金', '壬': '水', '癸': '水'}
MON_CN = ['正', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二']

# ★目录标错/一章多月的显式改正表(每条都逐章读正文确认过,见 docstring)
OVERRIDE = {
    ('庚', 1): 'ch099',   # 目录作「卷七」,正文首句=「正月木气渐旺…先用丙以暖庚性」
    ('辛', 1): 'ch111',   # 目录作「卷八」,正文首句=「正月阳气舒升…」
    ('壬', 1): 'ch123',   # 目录作「卷九」,正文首句=「正月壬水,汪洋之象…」
    ('癸', 1): 'ch135',   # 目录作「卷十」,正文首句=「正月癸水,值三阳之候…」
    # ★ch012「正二月甲木一例」= 论断章(覆盖正、二月);ch013「正月」/ch014「二月」
    #   其实是**命例章**(通篇四柱+按语)。首版误指 ch013/014,该两格抽空。
    ('甲', 1): 'ch012',
    ('甲', 2): 'ch012',
    ('甲', 5): 'ch018',   # 「五六月甲木一例」一章两月
    ('甲', 6): 'ch018',
    ('戊', 11): 'ch081',
    ('戊', 12): 'ch082',
}
# 已逐章确认在仓库本中缺章的格(不是检索没找到)
KNOWN_MISSING = {('甲', 9)}

TITLE_RE = re.compile(r'^#\s*(.+)$')
# 命例行:四柱排开(「戊寅、甲寅、甲辰、乙亥。」),非论断文字
_P = '[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]'
CASE_RE = re.compile('^%s(?:[、，, ]{1,2}%s){3}[。．.]?$' % (_P, _P))
SEASON_RE = re.compile(r'^三[春夏秋冬]')


def load_titles():
    out = {}
    for name in sorted(os.listdir(BOOK)):
        if not re.match(r'^ch\d+\.txt$', name):
            continue
        path = os.path.join(BOOK, name)
        with open(path, encoding='utf-8') as f:
            first = f.readline()
        m = TITLE_RE.match(first.strip())
        out[name.replace('.txt', '')] = m.group(1).strip() if m else ''
    return out


def find_chapter(gan, mon, titles):
    """定位 (干,月) 的章。先查改正表,再按标题「<月>月<干><五行>」匹配。"""
    key = (gan, mon)
    if key in OVERRIDE:
        return OVERRIDE[key]
    want_mon = MON_CN[mon - 1]
    for ch, title in titles.items():
        if SEASON_RE.match(title):        # 季总论不算某一月
            continue
        if '一例' in title or '总论' in title:
            continue
        if title.startswith(want_mon + '月') and gan in title:
            return ch
        # 「二月庚金」式:月在前、干金在后
        if re.match('^%s月%s%s$' % (re.escape(want_mon), gan, GAN_WX[gan]), title):
            return ch
    return None


def body(ch):
    with open(os.path.join(BOOK, ch + '.txt'), encoding='utf-8') as f:
        return f.read()


def lead_sentence(ch, gan, mon, titles=None):
    """取该章正文首个非空段。

    ★仓库本每章格式 = 「# 标题」/ 空行 /「标题」(**明文重复一次**)/ 空行 / 正文。
    首版忘了跳过那行重复标题,结果 119/120 格抽不出用神 —— 真章 canary 当场报红。
    故此处显式跳:与标题同文的行、过短的行(<8 字)、注文行(【…】开头)。
    """
    title = (titles or {}).get(ch, '')
    for line in body(ch).splitlines()[1:]:
        s = line.strip()
        if not s or s.startswith('#') or s.startswith('【'):
            continue
        if title and (s == title or s.replace(' ', '') == title.replace(' ', '')):
            continue
        if len(s) < 8:                      # 「三月甲木」「卷七」这类残留短行
            continue
        if CASE_RE.match(s) or s.startswith('按'):   # 命例行/按语行,非论断
            continue
        return s
    return ''


# 用神句式:先取X/次取Y/专用X/专取X/取X/用X/宜用X/以X为
USE_RE = re.compile(r'(?:先取|次取|再取|专用|专取|独取|宜用|须用|必用|取|用)\s*([甲乙丙丁戊己庚辛壬癸])')


def extract_use(sentence):
    """从首句抽点名的天干(按出现序,去重保序)。"""
    seen, out = set(), []
    for m in USE_RE.finditer(sentence):
        g = m.group(1)
        if g not in seen:
            seen.add(g)
            out.append(g)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--table', action='store_true')
    ap.add_argument('--cell', nargs=2, metavar=('干', '月'))
    a = ap.parse_args()

    titles = load_titles()

    if a.cell:
        gan, mon = a.cell[0], int(a.cell[1])
        ch = find_chapter(gan, mon, titles)
        if not ch:
            print('未定位到 %s×%s月' % (gan, mon))
            return 1
        print('%s %s月  →  %s「%s」' % (gan, mon, ch, titles[ch]))
        print('\n' + lead_sentence(ch, gan, mon, titles))
        print('\n抽出用神:%s' % ' '.join(extract_use(lead_sentence(ch, gan, mon, titles))))
        return 0

    grid, missing, nouse = {}, [], []
    for gan in GAN:
        for mon in range(1, 13):
            ch = find_chapter(gan, mon, titles)
            if not ch:
                missing.append((gan, mon))
                continue
            use = extract_use(lead_sentence(ch, gan, mon, titles))
            grid[(gan, mon)] = (ch, use)
            if not use:
                nouse.append((gan, mon, ch))

    total = len(GAN) * 12
    print('=' * 74)
    print('《穷通宝鉴》调候用神表  十干 × 十二月')
    print('=' * 74)
    print('  定位到章 = %d / 未定位 = %d  ⇒ 合计 %d,应为 %d,闭合 %s'
          % (len(grid), len(missing), len(grid) + len(missing), total,
             len(grid) + len(missing) == total))
    assert len(grid) + len(missing) == total, 'P2 覆盖计数不闭合'
    print('  其中首句抽不出用神干 = %d(需人工读该章)' % len(nouse))

    if missing:
        print('\n  ── 未定位的格 ──')
        for gan, mon in missing:
            tag = '★仓库本缺章(已逐章确认)' if (gan, mon) in KNOWN_MISSING else '待查'
            print('   %s %s月   %s' % (gan, MON_CN[mon - 1], tag))
    unexplained = [m for m in missing if m not in KNOWN_MISSING]
    print('  ⇒ 已知缺章 %d / **未解释的缺口 %d**(未解释者不得当作"书中没有")'
          % (len(missing) - len(unexplained), len(unexplained)))

    if nouse:
        print('\n  ── 首句无用神干(抽取器够不着,非书中无) ──')
        for gan, mon, ch in nouse:
            print('   %s %s月  %s' % (gan, MON_CN[mon - 1], ch))

    if a.table:
        print('\n  ── 10 × 12 用神表(首句点名的天干,按出现序)──')
        head = '  干\\月 ' + ''.join('%-6s' % (m + '月') for m in MON_CN)
        print(head)
        for gan in GAN:
            row = '  %s(%s) ' % (gan, GAN_WX[gan])
            for mon in range(1, 13):
                cell = grid.get((gan, mon))
                row += '%-6s' % (''.join(cell[1]) if cell and cell[1] else '·')
            print(row)
        print('  (· = 该格首句抽不出或缺章;表只反映**首句**,全章可能另有次要用神)')

    # canary:注入式,证明抽取器不是空转
    print('\n  ── canary ──')
    probe = '三月木气将竭,先取庚,次取壬。'
    got = extract_use(probe)
    print('   ★抽取器canary:「%s」⇒ %s(应 [庚, 壬])' % (probe, got))
    neg = extract_use('三月木气将竭,枝叶繁茂。')
    print('   ★负canary:无取用字样的句子 ⇒ %s(应 [])' % neg)
    real = extract_use(lead_sentence(find_chapter("甲", 3, titles), "甲", 3, titles))
    print('   ★真章canary:三月甲木实读 ⇒ %s(应 [庚, 壬])' % real)
    ok = (got == ['庚', '壬']) and (neg == []) and (real == ['庚', '壬'])
    print('=' * 74)
    print('  限:①只抽**首句**点名的天干,全章次要用神与条件分支未抽;'
          '②「一例/总论」类合论章按其覆盖月分配;③不判用神对错,只登记书怎么说。')
    print('=' * 74)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
