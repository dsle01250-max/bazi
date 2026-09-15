# -*- coding: utf-8 -*-
"""开月三遗留新见证核对  作者 Claude-A 2026-09-16(二一一续)
接二一〇续留下的三处:①暗藏总诀亥月首段「癸」、午月首段「己」;②午月两表皆 29 日;③节气歌寅月首段「戊」对丑本气「己」。
新见证:
  N  = 《神峰通考》ch120「节气歌断」(仓库文本,逐句核)
  T  = 《星平会海》卷六「支中所藏五行定局之图」:现代排印影印 `书籍/星平会海/星平会海_下_公开影印.pdf` 物理页 71(印刷页 440);
       CADAL 册五第 8 页(古籍扫描)为同图旧刻
  C' = CADAL 册五第 8–9 页《星平会海》所收暗藏总诀(第三本;渊海两版系见 Codex `影像校勘_20260830_codex/`)
  J 三本 = 渊海版系 A(NLC 薛注卷一叶 35–36)、版系 B(增补音义评注内页 30)、CADAL 册五第 7 页
影像读法(T、C'、各本眉批)为人工录入,出处见各常量注释;仓库文本(ch060、ch061、神峰 ch120、淮南 ch005)由脚本当场逐句核对。
一、午月 29 日:三本同作「九日己」;三本眉批皆立「月三十日」;T 分数栏 11 月合十分、午月九分六,丁火分数只合十日;定气下午月最长
二、暗藏总诀三本异文;午月首段己与神峰「火土芒种」;巳午同宫土的位置两派
三、孟月开月位五表对照(J、C、N、O、Q):余气/维卦/长生先行三种写法,亥癸为唯一不入任何一类者
四、淮南二十四位:仲季月之节所指＝上月本气之干(8/8);孟月之节所指＝维卦,O 孟月 4/4
五、寅月戊两读:余气读法与同宫长生对读法各得一条整齐性,J 内部不能判
"""
import sys, os, math
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def txt(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return f.read()

G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']
GUA_EL = {'艮': '土', '巽': '木', '坤': '土', '乾': '金'}
def el(m):
    if m in EL:
        return m
    if m[0] in GUA_EL:
        return GUA_EL[m[0]]
    return EL[G.index(m[0]) // 2]
BENQI = {'子': '癸', '丑': '己', '寅': '甲', '卯': '乙', '辰': '戊', '巳': '丙',
         '午': '丁', '未': '己', '申': '庚', '酉': '辛', '戌': '戊', '亥': '壬'}
prev = lambda b: Z[(Z.index(b) - 1) % 12]
ROLE = {b: ('孟' if b in '寅巳申亥' else '仲' if b in '子卯午酉' else '季') for b in Z}
SHENG = {'寅': '火', '巳': '金', '申': '水', '亥': '木'}   # 五行层:孟月所生之行的长生

# ── 一 ──
J_WU = {'渊海版系A': (10, 10, 9), '渊海版系B': (10, 10, 9), '星平会海CADAL': (10, 10, 9)}   # 丙、丁、己
# 眉批「月三十日」一句(影像人工录入;版系B「每」字影像作近「七」形,记疑)
MEIPI = {'渊海版系A': '月三十日各所屬合而成', '渊海版系B': '〔每〕月三十日各方所屬合而成數', '星平会海CADAL': '每月三十日……合而成數'}
# T 定局之图(现代排印本逐格录入):月 -> [(成分, 日, 分)];长生注无日数不录
T = {'寅': [('戊', 7, 2.3), ('丙', 7, 2.3), ('甲', 16, 5.4)], '卯': [('甲', 10, 3.3), ('乙', 20, 6.7)],
     '辰': [('乙', 9, 3.0), ('癸', 3, 1.0), ('戊', 18, 6.0)], '巳': [('庚', 9, 3.0), ('戊', 5, 1.7), ('丙', 16, 5.3)],
     '午': [('丙', 10, 3.3), ('己', 9, 3.0), ('丁', 11, 3.3)], '未': [('丁', 9, 3.0), ('乙', 3, 1.0), ('己', 18, 6.0)],
     '申': [('己', 7, 2.3), ('戊', 3, 1.0), ('壬', 3, 1.0), ('庚', 17, 5.7)], '酉': [('庚', 10, 3.3), ('辛', 20, 6.7)],
     '戌': [('辛', 9, 3.0), ('丁', 3, 1.0), ('戊', 18, 6.0)], '亥': [('戊', 7, 2.3), ('甲', 5, 1.7), ('壬', 18, 6.0)],
     '子': [('壬', 10, 3.3), ('癸', 20, 6.7)], '丑': [('癸', 9, 3.0), ('辛', 3, 1.0), ('己', 18, 6.0)]}
T_CHANGSHENG = {'子': '辛', '卯': '癸', '酉': '丁己'}   # 仲月中行「长生」注;午月中行为己土九日,无乙
O_29 = {'午', '申'}   # 二〇八续旧本眉批表合 29 日之月

def jieqi_month_lengths():
    # 定气节气月长(开普勒一阶近似;e、近日点黄经取现代值,只用于判「午月长短」的方向)
    T_YEAR, e, peri = 365.2422, 0.0167, 283.0
    start = {'寅': 315, '卯': 345, '辰': 15, '巳': 45, '午': 75, '未': 105, '申': 135, '酉': 165, '戌': 195, '亥': 225, '子': 255, '丑': 285}
    out = {}
    for b, s in start.items():
        days, n = 0.0, 3000
        for i in range(n):
            lam = s + (i + 0.5) * 30.0 / n
            rate = (360.0 / T_YEAR) * (1 + e * math.cos(math.radians(lam - peri))) ** 2 / (1 - e * e) ** 1.5
            days += (30.0 / n) / rate
        out[b] = round(days, 2)
    return out

def section1():
    ch061 = txt('书籍', '渊海子平（全本）', 'ch061.txt')
    ok_text = '丁火十日九日己' in ch061
    j29 = all(sum(v) == 29 for v in J_WU.values())
    rule = all('月三十日' in s and '合而成' in s for s in MEIPI.values())
    fen = {b: round(sum(x[2] for x in T[b]), 1) for b in Z}
    days = {b: sum(x[1] for x in T[b]) for b in Z}
    fen10 = sorted((b for b in Z if abs(fen[b] - 10.0) < 1e-9), key=Z.index)
    ding = [x for x in T['午'] if x[0] == '丁'][0]
    ding_fen_implies = {d: round(d / 30 * 10, 1) for d in (10, 11)}
    L = jieqi_month_lengths()
    rank = sorted(Z, key=lambda b: -L[b])
    p_coin = Fraction(len(O_29), 12)
    print('一、J 午月三本:%s ⇒ 皆 29:%s;电子本「丁火十日九日己」:%s;三本眉批立三十日:%s' % (J_WU, j29, ok_text, rule))
    print('   T 日数合计:%s' % days)
    print('   T 分数合计:%s | 合十分之月 %d:%s' % (fen, len(fen10), ''.join(fen10)))
    print('   T 午月丁火作 %d 日、分 %.1f;按日/三十折分:十日→%.1f,十一日→%.1f ⇒ 分数只合十日' % (ding[1], ding[2], ding_fen_implies[10], ding_fen_implies[11]))
    print('   定气节气月长(日):%s | 最长两月:%s | 午月 %.2f' % (L, rank[:2], L['午']))
    print('   O 合 29 之月 %s;若两表缺日独立,J 唯一的 29 日月落在 O 的 29 日月中的概率 = %s' % (sorted(O_29, key=Z.index), p_coin))
    return (ok_text and j29 and rule and len(fen10) == 11 and fen['午'] == 9.6 and days['午'] == 30
            and ding[2] == ding_fen_implies[10] != ding_fen_implies[11]
            and '午' in rank[:2] and L['午'] > 31.0 and max(L['子'], L['丑']) < 29.6 and p_coin == Fraction(1, 6))

# ── 二 ──
# 暗藏总诀:渊海版系A、版系B(Codex 关键页)、星平会海 CADAL 册五 8–9 页(本件录入)
C3 = {'小满': ('小滿過午丙火光', '小滿過午丙火光', '小滿過五丙火光'),
      '大暑': ('大暑己土十日黃', '大暑己土十日黃', '大暑十五己土黃'),
      '寒露': ('八日丁火又水降', '八日丁火又水降', '八日丁火又來〔降〕'),
      '芒种': ('芒種己土相當好', '芒種己土相當好', '芒種己土相當好'),
      '立冬': ('立冬七日癸水旺', '立冬七日癸水旺', '立冬七日癸水旺'),
      '惊蛰': ('驚蟄乙木未用事', '驚蟄乙木未用事', '驚蟄乙木未用事')}
N_LINES = ['立春一日火方生', '立夏五朝尤是土', '土金相会旺中旬', '小满之时丙火用', '火土芒种不须论', '立秋坤土五朝存',
           '时逢处暑水方生', '寒露七日尚言金', '立冬乾气水将盈', '二候一朝方用水']
# 巳午同宫土的位置:first=月首,middle,last
TU_POS = {'C': {'巳': 'first', '午': 'first'}, 'N': {'巳': 'first', '午': 'first'},
          'J歌': {'巳': 'last', '午': 'last'}, 'T图': {'巳': 'middle', '午': 'middle'}}

def section2():
    ch060 = txt('书籍', '渊海子平（全本）', 'ch060.txt')
    n120 = txt('书籍', '神峰通考', 'ch120.txt')
    var = sorted(k for k, v in C3.items() if len(set(v)) > 1)
    unanimous_lidong = len(set(C3['立冬'])) == 1 and '癸' in C3['立冬'][0]
    local_ok = all(s in ch060 for s in ('立冬七日癸水旺', '小满过午丙火光', '芒种己土相当好', '惊蛰乙木未用事', '八日丁火又水降'))
    n_ok = [s for s in N_LINES if s not in n120]
    # 暗藏总诀开月余气逐月(惊蛰「乙木未用事」读作甲木仍在;午月首段按芒种句为己)
    C_FIRST = {'子': '壬', '丑': '癸', '寅': '丙', '卯': '甲', '辰': '乙', '巳': '戊', '午': '己', '未': '丁', '申': '壬', '酉': '庚', '戌': '辛', '亥': '癸'}
    hit = sorted((b for b in Z if el(C_FIRST[b]) == el(BENQI[prev(b)])), key=Z.index)
    exc = {b: C_FIRST[b] for b in Z if b not in hit}
    first_side = sorted(k for k, v in TU_POS.items() if v['巳'] == v['午'] == 'first')
    print('二、暗藏总诀三本异文句:%s;立冬三本同作癸:%s;电子本对应句在:%s' % (var, unanimous_lidong, local_ok))
    print('   神峰 ch120 逐句核,缺:%s' % n_ok)
    print('   暗藏总诀首段合上月本气 %d/12:%s | 例外:%s' % (len(hit), ''.join(hit), exc))
    print('   巳午同宫土在月首者:%s;不在月首者:%s' % (first_side, sorted(set(TU_POS) - set(first_side))))
    return (var == sorted(['小满', '大暑', '寒露']) and unanimous_lidong and local_ok and not n_ok
            and len(hit) == 8 and exc == {'寅': '丙', '午': '己', '申': '壬', '亥': '癸'} and first_side == ['C', 'N'])

# ── 三 ──
# 孟月开月位(各表首段名目)
OPEN = {'J': {'寅': '戊', '巳': '庚', '申': '己', '亥': '戊'},
        'C': {'寅': '丙', '巳': '戊', '申': '壬', '亥': '癸'},
        'N': {'寅': '火', '巳': '土', '申': '坤土', '亥': '乾气'},
        'O': {'寅': '艮土', '巳': '巽木', '申': '坤土', '亥': '乾金'},
        'Q': {'寅': '艮土余气'}}

def classify(b, m):
    tags = []
    if el(m) == el(BENQI[prev(b)]):
        tags.append('余')
    if m[0] in GUA_EL:
        tags.append('维')
    if el(m) == SHENG[b]:
        tags.append('生')
    return ''.join(tags) or '?'

def section3():
    mat = {t: {b: classify(b, m) for b, m in row.items()} for t, row in OPEN.items()}
    unk = sorted((t, b) for t, row in mat.items() for b, c in row.items() if c == '?')
    sheng = sorted((t, b) for t, row in mat.items() for b, c in row.items() if '生' in c)
    print('三、孟月开月位分类(余=上月本气之行 维=维卦名 生=长生先行):')
    for t in OPEN:
        print('   %s:%s' % (t, mat[t]))
    print('   无类可归:%s | 长生先行:%s | 亥月长生先行者:%s' % (unk, sheng, [x for x in sheng if x[1] == '亥']))
    return unk == [('C', '亥')] and sheng == sorted([('C', '寅'), ('C', '申'), ('J', '巳'), ('N', '寅')])

# ── 四 ──
Z24 = ['子', '癸', '丑', '艮', '寅', '甲', '卯', '乙', '辰', '巽', '巳', '丙', '午', '丁', '未', '坤', '申', '庚', '酉', '辛', '戌', '乾', '亥', '壬']

def section4():
    h = txt('书籍', '淮南子', 'ch005.txt')
    wei_ok = all(s in h for s in ('报德之维', '常羊之维', '背阳之维', '蹄通之维'))
    jie = {b: Z24[Z24.index(b) - 1] for b in Z}
    zhongji = [b for b in Z if ROLE[b] != '孟']
    same = [b for b in zhongji if jie[b] == BENQI[prev(b)]]
    meng_o = [b for b in '寅巳申亥' if OPEN['O'][b][0] == jie[b]]
    print('四、淮南四维名俱在:%s | 各月之节所指:%s' % (wei_ok, jie))
    print('   仲季月节位＝上月本气之干:%d/%d | 孟月节位为维卦且＝O 首段:%d/4' % (len(same), len(zhongji), len(meng_o)))
    return wei_ok and len(same) == len(zhongji) == 8 and len(meng_o) == 4

# ── 五 ──
J_SEGS = {'寅': [('戊', 7), ('丙', 7), ('甲', 16)], '申': [('己', 7), ('戊', 3), ('壬', 3), ('庚', 17)], '亥': [('戊', 7), ('甲', 5), ('壬', 18)]}

def section5():
    tu = {b: [s for s in J_SEGS[b] if el(s[0]) == '土'] for b in J_SEGS}
    shen_split = [s[0] for s in tu['申']] == ['己', '戊']
    yin_single = [s[0] for s in tu['寅']] == ['戊']
    # 读法(i):寅戊为余气 ⇒ 孟月余气日数 寅7 申7 亥7 一律
    cue_i = {J_SEGS[b][0][1] for b in ('寅', '申', '亥')} == {7}
    # 读法(iii):寅无余气,戊丙为同宫长生对 ⇒ 与申「戊三朝,三壬」同为等长对
    cue_iii = J_SEGS['寅'][0][1] == J_SEGS['寅'][1][1] and J_SEGS['申'][1][1] == J_SEGS['申'][2][1]
    # 严格按上月本气取干 ⇒ 寅应另有己段(如申);J 寅无己段
    strict_fail = '己' not in [s[0] for s in J_SEGS['寅']]
    print('五、J 土段:%s | 申余气与土长生分记:%s;寅只一段戊:%s;严格上月本气读法落空:%s' % (tu, shen_split, yin_single, strict_fail))
    print('   读法(i)余气七日一律:%s | 读法(iii)同宫长生等长对:%s ⇒ 两读各得一条整齐性' % (cue_i, cue_iii))
    return shen_split and yin_single and strict_fail and cue_i and cue_iii

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
