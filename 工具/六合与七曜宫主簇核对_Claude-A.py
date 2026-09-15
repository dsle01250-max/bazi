# -*- coding: utf-8 -*-
"""六合×七曜宫主簇(源对话 R43)机械核对  作者 Claude-A 2026-09-15(二〇一续)
一、《宿曜经》(新版 p002)十二宫宫主,经十二次地支标签落到十二支后,同主两宫是否恰为 b 与 1−b(六合),午未是否为日月
二、十二次边界两种约定下,节气月内「月建 + 太阳所在次」成六合的半月段占比:
    (甲)《汉书·律历志》三统历:次「初」为节、「中」为中气、「于夏为某月」⇒ 次与节气月同界;
    (乙)《六壬大全》ch016「太阳于每月中气过宫，故月将亦逢中气而换」⇒ 次以中气为界
三、《张果星宗》ch012 星盘问答「亥与寅合属春……卯与戌合属夏……辰与酉合属秋……巳与申合属冬」:所配季节与两支月令季节是否相符
"""
import sys
Z = '子丑寅卯辰巳午未申酉戌亥'
L = lambda b: Z[(1 - Z.index(b)) % 12]
assert L('寅') == '亥' and L('午') == '未'

# 十二次地支标签(《五行大义》ch003:1181–1205「诹訾，亥也……星纪，丑也……玄枵，子也」)
CI = {'星纪': '丑', '玄枵': '子', '诹訾': '亥', '降娄': '戌', '大梁': '酉', '实沈': '申',
      '鹑首': '未', '鹑火': '午', '鹑尾': '巳', '寿星': '辰', '大火': '卯', '析木': '寅'}

# ── 一 ──  《宿曜经》p002「大阳位焉……故名师子宫」等,宫名→次(按宫所含宿对十二次宿度)
GONG = [('师子', '鹑火', '日'), ('女', '鹑尾', '水'), ('秤', '寿星', '金'), ('蝎', '大火', '火'),
        ('弓', '析木', '木'), ('磨竭', '星纪', '土'), ('瓶', '玄枵', '土'), ('鱼', '诹訾', '木'),
        ('羊', '降娄', '火'), ('牛', '大梁', '金'), ('夫妻', '实沈', '水'), ('蟹', '鹑首', '月')]

def section1():
    lord = {CI[ci]: p for _, ci, p in GONG}
    pairs = {}
    for b, p in lord.items():
        pairs.setdefault(p, set()).add(b)
    five = {p: s for p, s in pairs.items() if len(s) == 2}
    is_liuhe = all(L(min(s, key=Z.index)) == max(s, key=Z.index) for s in five.values())
    lum = (lord['午'], lord['未'])
    print('一、宫主落支:', {p: ''.join(sorted(s, key=Z.index)) for p, s in pairs.items()}, '| 双宫皆六合:', is_liuhe, '| 午未=', lum)
    return len(five) == 5 and is_liuhe and lum == ('日', '月')

# ── 二 ──  二十四气(今序),偶数位为节,奇数位为中气;节气月以节起
QI = ['立春', '雨水', '惊蛰', '春分', '清明', '谷雨', '立夏', '小满', '芒种', '夏至', '小暑', '大暑',
      '立秋', '处暑', '白露', '秋分', '寒露', '霜降', '立冬', '小雪', '大雪', '冬至', '小寒', '大寒']
# 《汉书》ch028:265–277 各次「初」气(诹訾、降娄、大梁三处取原文「今日」注之今序)与「于夏为某月」
HAN = {'星纪': ('大雪', 11), '玄枵': ('小寒', 12), '诹訾': ('立春', 1), '降娄': ('惊蛰', 2), '大梁': ('清明', 3),
       '实沈': ('立夏', 4), '鹑首': ('芒种', 5), '鹑火': ('小暑', 6), '鹑尾': ('立秋', 7), '寿星': ('白露', 8),
       '大火': ('寒露', 9), '析木': ('立冬', 10)}
YUE_JIAN = lambda seg: Z[(2 + seg // 2) % 12]            # seg=0 为立春起半月段

def ci_at(seg, rule):
    if rule == '甲':
        starts = {QI.index(q): c for c, (q, _) in HAN.items()}
    else:                                                  # 乙:次起于其「初」节之后的中气
        starts = {(QI.index(q) + 1) % 24: c for c, (q, _) in HAN.items()}
    k = max((s for s in starts if s <= seg), default=max(starts))
    return CI[starts[k]]

def section2():
    xia_ok = all(L(Z[(m + 1) % 12]) == CI[c] for c, (_, m) in HAN.items())   # 夏正 m 月之月建与该次成六合
    all_jie = all(QI.index(q) % 2 == 0 for q, _ in HAN.values())
    res = {}
    for rule in ('甲', '乙'):
        res[rule] = sum(L(YUE_JIAN(s)) == ci_at(s, rule) for s in range(24))
    print('二、汉书次「初」皆为节:', all_jie, '| 于夏为某月=六合月建:', xia_ok, '| 半月段六合数 甲(三统历):%d/24 乙(中气过宫):%d/24' % (res['甲'], res['乙']))
    return all_jie and xia_ok and res['甲'] == 24 and res['乙'] == 12

# ── 三 ──
SEASON = {b: s for s, bs in (('春', '寅卯辰'), ('夏', '巳午未'), ('秋', '申酉戌'), ('冬', '亥子丑')) for b in bs}
PANWEN = {('亥', '寅'): '春', ('卯', '戌'): '夏', ('辰', '酉'): '秋', ('巳', '申'): '冬'}

def section3():
    rows = {a + b: (s, SEASON[a], SEASON[b]) for (a, b), s in PANWEN.items()}
    both = [k for k, (s, x, y) in rows.items() if s == x == y]
    one = [k for k, (s, x, y) in rows.items() if (s == x) != (s == y)]
    none = [k for k, (s, x, y) in rows.items() if s != x and s != y]
    print('三、星盘问答所配季 vs 两支月令季:', rows, '| 两支皆合:', both, '| 仅一支合:', one, '| 皆不合:', none)
    return both == [] and one == ['亥寅', '辰酉'] and none == ['卯戌', '巳申']

if __name__ == '__main__':
    ok = [section1(), section2(), section3()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
