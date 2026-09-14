# -*- coding: utf-8 -*-
"""子平例式的五虎遁/五鼠遁合法性核对 + 《子平真诠》正文「日干居中且克行动方」配置扫描

作者: Claude-A  2026-09-15（一九四续）
配套备忘: 备忘/增量备忘_20260915_合与隔的分层取证_对Codex二四三至二四九续的交叉意见_Claude-A.md

一、合法性: 年干定月干(五虎遁 寅月干=2y+2)，日干定时干(五鼠遁 子时干=2d)。
    沈氏正文例与徐注例式是手工录入的清单(徐注取自网页转录,仓库无本地文本,见备忘 §八)。
二、扫描: 读本地 书籍/子平真诠/ch0*.txt 全部四柱，筛「月干与时干之间有克、日干克行动方」。
    判语是否算隔须人工读原文，本脚本只负责不漏检。
三、(2026-09-15 一九五续)合煞／合官两域中，合者类别、日主阴阳与「印对合者生克」的对应表，
    验证「同为阳日，合煞时印生合者、合官时印克合者」⇒ 印运判语的翻转不能只归因于日主阴阳。
    配套备忘: 备忘/增量备忘_20260915_合是由取清之物维持的状态_沈氏取运通论与印运翻转_Claude-A.md

运行: python 工具/子平例式合法性与日干居中核对_Claude-A.py   （计数与备忘记录不符则非零退出）
"""
import glob, os, re, sys

G = '甲乙丙丁戊己庚辛壬癸'
Z = '子丑寅卯辰巳午未申酉戌亥'

def month_stem(y, br):
    return G[(2 * G.index(y) + 2 + (Z.index(br) - 2) % 12) % 10]

def hour_stem(d, br):
    return G[(2 * G.index(d) + Z.index(br)) % 10]

E = lambda s: G.index(s) // 2
ke = lambda a, b: (E(a) + 2) % 5 == E(b)

# ---- canary: 口诀锚点 + 翻面(已知不合法必须报不合法) ----
assert month_stem('甲', '寅') == '丙' and month_stem('戊', '寅') == '甲' and month_stem('丁', '寅') == '壬'
assert hour_stem('甲', '子') == '甲' and hour_stem('己', '未') == '辛' and hour_stem('丙', '子') == '戊'
assert month_stem('戊', '寅') != '癸'          # ch023「年戊月癸」寅月 必须判不合法
assert ke('甲', '戊') and ke('庚', '甲') and not ke('甲', '庚')

def legal(y, m, d=None, h=None):
    ok = month_stem(y, m[1]) == m[0]
    if d and h:
        ok = ok and (hour_stem(d, h[1]) == h[0] if len(h) == 2 else any(hour_stem(d, b) == h for b in Z))
    return ok

# ---- 一、沈氏正文：引作命例/主例 vs 「假使」改排与示意式 ----
SHEN_CITED = [('ch023 丙生甲寅月年癸', '癸', '甲寅'), ('ch023 丙生辛酉年癸', '癸', '辛酉'),
              ('ch023 辛生申月年壬月戊', '壬', '戊申'), ('ch016 辛生戊戌年丙', '丙', '戊戌'),
              ('ch016 庚生酉月年丙月丁', '丙', '丁酉'), ('ch008 高太尉', '庚', '乙酉'),
              ('ch034 薛相公', '甲', '壬申'), ('ch036 吴榜眼', '庚', '戊子'),
              ('ch044 都统制', '丁', '己酉'), ('ch046 穆同知', '甲', '癸酉'), ('ch042 周丞相', '戊', '甲子')]
SHEN_SCHEMA = [('ch023 假使 年戊月癸(寅)', '戊', '癸寅'), ('ch023 假使 年甲月癸(寅)', '甲', '癸寅'),
               ('ch023 假使 年丙月壬(申)', '丙', '壬申'), ('ch023 假使 年戊月丙(申)', '戊', '丙申'),
               ('ch018 示意 乙用酉煞年丁月癸', '丁', '癸酉')]

# ---- 徐注〈论生克先后分吉凶〉全部式子(年,月,日,时)；时只给干者查是否存在该时干 ----
XU_CH023 = [('丙', '壬辰', '丙', '丙申'), ('丙', '丙申', '丙', '壬辰'),
            ('丁', '己酉', '甲', '戊辰'), ('戊', '辛酉', '甲', '丁卯'), ('辛', '丁酉', '甲', '戊辰'),
            ('壬', '己酉', '甲', '丁卯'), ('丁', '己酉', '甲', '壬'), ('甲', '癸酉', '甲', '丁卯'),
            ('己', '癸酉', '甲', '丁卯'), ('癸', '辛酉', '甲', '丁卯'),
            ('庚', '戊寅', '丙', '乙未'), ('庚', '戊寅', '壬', '甲辰'), ('丁', '壬寅', '乙', '己卯'),
            ('癸', '乙卯', '己', '辛未'), ('乙', '癸卯', '己', '辛未'),       # ← 转录作「乙年癸卯」
            ('丙', '辛卯', '己', '癸酉'), ('癸', '乙卯', '己', '丁卯'), ('丁', '癸卯', '己', '癸酉'),
            ('甲', '丁卯', '己', '癸酉'), ('己', '丁卯', '己', '癸酉'),
            ('癸', '甲寅', '丙', '戊'), ('癸', '戊午', '丙', '甲午'), ('甲', '癸酉', '丙', '戊'),
            ('癸', '辛酉', '丙', '己'), ('己', '癸酉', '丙', '辛'), ('癸', '己未', '丙', '辛'),
            ('壬', '戊申', '辛', '丙'), ('丙', '壬辰', '辛', '戊'), ('戊', '丙辰', '辛', '壬'),
            ('癸', '甲子', '丁', '丙午'), ('辛', '丁酉', '戊', '戊午'), ('辛', '丁酉', '庚', '丙子')]

# 沈氏反设 → 徐注改排：天干排列保留，月支改换
XU_REPAIR = [('年戊月癸 寅月', '癸', '戊午'), ('年甲月癸 寅月', '甲', '癸酉'),
             ('年丙月壬 申月', '丙', '壬辰'), ('年戊月丙 申月', '戊', '丙辰')]

def section1():
    c_ok = sum(legal(y, m) for _, y, m in SHEN_CITED)
    s_ok = sum(legal(y, m) for _, y, m in SHEN_SCHEMA)
    x_bad = [(y, m, d, h) for y, m, d, h in XU_CH023 if not legal(y, m, d, h)]
    r_ok = sum(legal(y, m) for _, y, m in XU_REPAIR)
    print('沈氏引作命例/主例 合法 %d/%d' % (c_ok, len(SHEN_CITED)))
    print('沈氏「假使」改排与示意式 合法 %d/%d' % (s_ok, len(SHEN_SCHEMA)))
    print('徐注 ch023 式子 合法 %d/%d，不合法: %s' % (len(XU_CH023) - len(x_bad), len(XU_CH023), x_bad))
    print('徐注改排沈氏四反设 合法 %d/%d' % (r_ok, len(XU_REPAIR)))
    print('「乙年癸卯」若作壬年或丁年: %s / %s' % (legal('壬', '癸卯'), legal('丁', '癸卯')))
    print('己日卯月 年干→月干: 癸年=%s卯  辛年=%s卯  (癸在年则煞乙必透于月)' % (month_stem('癸', '卯'), month_stem('辛', '卯')))
    return (c_ok, s_ok, len(x_bad), r_ok) == (11, 0, 1, 4) and x_bad == [('乙', '癸卯', '己', '辛未')]

# ---- 二、正文扫描 ----
def section2(root):
    pat = re.compile('([%s][%s])[、，, ]*([%s][%s])[、，, ]*([%s][%s])[、，, ]*([%s][%s])' % ((G, Z) * 4))
    hits = []
    for f in sorted(glob.glob(os.path.join(root, '书籍', '子平真诠', 'ch0*.txt'))):
        t = open(f, encoding='utf-8').read()
        for m in pat.finditer(t):
            y, mo, d, h = [x[0] for x in m.groups()]
            for a, b in ((mo, h), (h, mo)):
                if ke(a, b) and ke(d, a):
                    hits.append((os.path.basename(f), '/'.join(m.groups()), '%s克%s 日%s克%s' % (a, b, d, a)))
    uniq = sorted(set(hits))
    for x in uniq:
        print('  ', *x)
    print('正文「日干居中且克行动方」出现处(按章去重) %d；不同四柱 %d' % (len(uniq), len({x[1] for x in uniq})))
    return len(uniq) == 9 and len({x[1] for x in uniq}) == 8

# ---- 三、(一九五续)合官／合煞两域：合者类别、日主阴阳、印对合者的生克 ----
SHISHEN = {0: ('比肩', '劫财'), 1: ('食神', '伤官'), 2: ('偏财', '正财'), 3: ('七煞', '正官'), 4: ('偏印', '正印')}

def shishen(d, x):
    same = (G.index(d) % 2) == (G.index(x) % 2)
    return SHISHEN[(E(x) - E(d)) % 5][0 if same else 1]

def partner(x):
    return G[(G.index(x) + 5) % 10]

assert shishen('甲', '乙') == '劫财' and shishen('甲', '庚') == '七煞' and shishen('乙', '庚') == '正官'
assert partner('庚') == '乙' and shishen('乙', partner('辛')) == '伤官' and shishen('庚', partner('丁')) == '食神'

def section3():
    rows = {}
    for d in G:
        yin = G.index(d) % 2
        for role in ('七煞', '正官'):
            x = [s for s in G if shishen(d, s) == role][0]
            y = partner(x)
            yin_e = (E(d) - 1) % 5                      # 印的五行
            rel = '生' if (yin_e + 1) % 5 == E(y) else ('克' if (yin_e + 2) % 5 == E(y) else '其他')
            rows.setdefault((role, '阴日' if yin else '阳日'), set()).add((shishen(d, y)[:2], rel))
    for k in sorted(rows):
        print('  %s·%s → 合者 %s' % (k[0], k[1], sorted(rows[k])))
    expect = {('七煞', '阳日'): {('劫财', '生')}, ('七煞', '阴日'): {('伤官', '克')},
              ('正官', '阳日'): {('食神', '克')}, ('正官', '阴日'): {('比肩', '生')}}
    ok = rows == expect
    print('阳日内印对合者: 合煞=%s 合官=%s ⇒ 仅凭日主阴阳定不了印对合者的生克' %
          (sorted(rows[('七煞', '阳日')])[0][1], sorted(rows[('正官', '阳日')])[0][1]))
    return ok

if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok1 = section1()
    print('----')
    ok2 = section2(root)
    print('----')
    ok3 = section3()
    ok2 = ok2 and ok3
    if not (ok1 and ok2):
        print('✗ 计数与备忘记录不符'); sys.exit(1)
    print('✓ 计数与备忘记录一致')
