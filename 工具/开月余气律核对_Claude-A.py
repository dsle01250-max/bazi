# -*- coding: utf-8 -*-
"""开月余气律核对  作者 Claude-A 2026-09-16(二一〇续)
假说 H:每月首段承接「上一月本气」的余气。检验对象(均为《渊海子平》本书):
  J=ch061 节气歌(歌句自带先后,且有「之余」「仍是」「还有」承接字);C=ch060 暗藏总诀(按节气逐句,节后首句即月首);
  O=卷四候詩訣眉批旧本(NLC416-13jh002326-46442 PDF37–42,行文不表时间,首段按与 J 同构的角色认定);
  Q=ch077:7 注寅月例「艮土余气七日半」。
一、J:12 月首段是否为上月本气(五行层、干层两种比对);符合者首段日数是否按孟/仲/季各自一律;承接字所在月
二、C:可判定月份中首段为上月本气者;例外月及其首段
三、O:仲、季月首段(余气 7 日)是否为上月本气;孟月首段(维卦)与上月本气的五行是否相同
四、「亥宫七戊」三解:开月余气(戌本气戊)/乾维位/土长生水土路线——以 J 申月首段「己」与 J 全表首段日数一律性区分
"""
import sys

G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']
GUA_EL = {'艮': '土', '巽': '木', '坤': '土', '乾': '金'}
def el(m):
    if m[0] in GUA_EL:
        return GUA_EL[m[0]]
    return EL[G.index(m[0]) // 2]
BENQI = {'子': '癸', '丑': '己', '寅': '甲', '卯': '乙', '辰': '戊', '巳': '丙',
         '午': '丁', '未': '己', '申': '庚', '酉': '辛', '戌': '戊', '亥': '壬'}
prev = lambda b: Z[(Z.index(b) - 1) % 12]
ROLE = {b: ('孟' if b in '寅巳申亥' else '仲' if b in '子卯午酉' else '季') for b in Z}

# J 首段(干, 日数),照歌句先后
J_FIRST = {'子': ('壬', 10), '丑': ('癸', 9), '寅': ('戊', 7), '卯': ('甲', 10), '辰': ('乙', 9), '巳': ('庚', 9),
           '午': ('丙', 10), '未': ('丁', 9), '申': ('己', 7), '酉': ('庚', 10), '戌': ('辛', 9), '亥': ('戊', 7)}
J_LINES = {'子': '假如子上十日壬', '丑': '丑宫九日癸之余', '寅': '寅宫戊丙各七朝', '卯': '卯宫阳木朝初旬',
           '辰': '三月九朝仍是乙', '巳': '初夏九日生庚金', '午': '午宫阳火属上旬', '未': '未宫九日丁火明',
           '申': '孟秋己七戊三朝', '酉': '酉宫还有十日庚', '戌': '戌宫九日辛金盛', '亥': '亥宫七戊五日甲'}
# C 首段(按节气首句;None=句意不定)
C_FIRST = {'寅': ('丙', '立春念三丙火用'), '卯': (None, '惊蛰乙木未用事'), '辰': ('乙', '清明乙木十日管'),
           '巳': ('戊', '立夏又伏戊土取'), '午': ('己', '芒种己土相当好'), '未': ('丁', '小暑十日丁火旺'),
           '申': ('壬', '立秋十日壬水涨'), '酉': ('庚', '白露七日庚金旺'), '戌': ('辛', '寒露七日辛金管'),
           '亥': ('癸', '立冬七日癸水旺'), '子': ('壬', '大雪七日壬水管'), '丑': ('癸', '小寒七日癸水养')}
# O 首段(按角色):仲、季为余气 7 日;孟为维卦
O_FIRST = {'子': ('壬', 7), '午': ('丙', 7), '酉': ('庚', 7), '辰': ('乙', 7), '未': ('丁', 7), '戌': ('辛', 7),
           '丑': ('癸', 7), '寅': ('艮土', 3), '巳': ('巽木', 3), '申': ('坤土', 2), '亥': ('乾金', 3)}   # 卯无眉批

def section1():
    el_ok = [b for b in Z if el(J_FIRST[b][0]) == el(BENQI[prev(b)])]
    gan_ok = [b for b in Z if J_FIRST[b][0] == BENQI[prev(b)]]
    lens = {r: sorted({J_FIRST[b][1] for b in el_ok if ROLE[b] == r}) for r in ('孟', '仲', '季')}
    markers = sorted((b for b, s in J_LINES.items() if any(k in s for k in ('之余', '仍是', '还有'))), key=Z.index)
    print('一、J 首段合上月本气(五行):%d/12 例外%s | 合(干):%d/12 例外%s' % (
        len(el_ok), [b for b in Z if b not in el_ok], len(gan_ok), [b for b in Z if b not in gan_ok]))
    print('   符合者首段日数按孟仲季:', lens, '| 歌句承接字所在月:', markers)
    return (len(el_ok) == 11 and [b for b in Z if b not in el_ok] == ['巳'] and sorted(set(Z) - set(gan_ok), key=Z.index) == ['寅', '巳']
            and lens == {'孟': [7], '仲': [10], '季': [9]} and markers == ['丑', '辰', '酉'])

def section2():
    det = [b for b in Z if C_FIRST[b][0]]
    ok = [b for b in det if el(C_FIRST[b][0]) == el(BENQI[prev(b)])]
    exc = {b: C_FIRST[b][0] for b in det if b not in ok}
    print('二、C 可判定 %d 月,首段合上月本气 %d:%s | 例外:%s' % (len(det), len(ok), ok, exc))
    return len(det) == 11 and len(ok) == 7 and exc == {'寅': '丙', '午': '己', '申': '壬', '亥': '癸'}

def section3():
    non_meng = [b for b in O_FIRST if ROLE[b] != '孟']
    nm_ok = [b for b in non_meng if O_FIRST[b][0] == BENQI[prev(b)] and O_FIRST[b][1] == 7]
    meng_el = {b: (el(O_FIRST[b][0]), el(BENQI[prev(b)])) for b in O_FIRST if ROLE[b] == '孟'}
    meng_same = sorted((b for b, (a, p) in meng_el.items() if a == p), key=Z.index)
    print('三、O 仲季首段为上月本气且七日:%d/%d | 孟月维卦五行 vs 上月本气五行:%s | 相同:%s' % (
        len(nm_ok), len(non_meng), meng_el, meng_same))
    return len(nm_ok) == len(non_meng) == 7 and meng_same == ['寅', '申']

def section4():
    # 三解对 J 亥月首段「戊」皆能给出;区分点:
    # (a) 开月余气:申月首段应为未本气「己」,且孟月首段日数与寅、亥同为 7
    # (b) 土长生水土路线:申为土长生,首段应为阳土「戊」;寅巳亥之土与仲季首段日数无关
    # (c) 乾维位土化:只说位置,不预言申首段是己是戊,也不预言仲10季9
    shen_first = J_FIRST['申'][0]
    meng_lens = sorted({J_FIRST[b][1] for b in ('寅', '申', '亥')})
    pred = {'开月余气': BENQI['未'], '土长生水土': '戊'}
    hit = {k: v == shen_first for k, v in pred.items()}
    print('四、J 申月首段=%s;预言:%s;命中:%s | 寅申亥首段日数:%s' % (shen_first, pred, hit, meng_lens))
    return hit == {'开月余气': True, '土长生水土': False} and meng_lens == [7]

# ── 五 ── 零假设:J 各月段落先后随机(成员与日数不变),求「≥11 月首段合上月本气(五行)且符合者首段日数孟仲季各一律」之概率
J_SEGS = {'子': [('壬', 10), ('癸', 20)], '丑': [('癸', 9), ('辛', 3), ('己', 18)], '寅': [('戊', 7), ('丙', 7), ('甲', 16)],
          '卯': [('甲', 10), ('乙', 20)], '辰': [('乙', 9), ('癸', 3), ('戊', 18)], '巳': [('庚', 9), ('丙', 16), ('戊', 5)],
          '午': [('丙', 10), ('丁', 10), ('己', 9)], '未': [('丁', 9), ('乙', 3), ('己', 18)],
          '申': [('己', 7), ('戊', 3), ('壬', 3), ('庚', 17)], '酉': [('庚', 10), ('辛', 20)],
          '戌': [('辛', 9), ('丁', 3), ('戊', 18)], '亥': [('戊', 7), ('甲', 5), ('壬', 18)]}

def section5():
    from fractions import Fraction
    from itertools import product
    # 每月首段在随机先后下等概率为任一段
    per = {b: [(el(m) == el(BENQI[prev(b)]), d, Fraction(1, len(J_SEGS[b]))) for m, d in J_SEGS[b]] for b in Z}
    assert all(J_SEGS[b][0] == J_FIRST[b] for b in Z)
    tot = Fraction(0); both = Fraction(0)
    for choice in product(*[per[b] for b in Z]):
        p = Fraction(1)
        for c in choice:
            p *= c[2]
        matches = [(b, c) for b, c in zip(Z, choice) if c[0]]
        if len(matches) < 11:
            continue
        tot += p
        lens = {}
        for b, c in matches:
            lens.setdefault(ROLE[b], set()).add(c[1])
        if all(len(v) == 1 for v in lens.values()):
            both += p
    print('五、零假设(月内段落先后随机):P(≥11 月合)=%.5f;P(≥11 月合且日数按角色一律)=%.6f' % (float(tot), float(both)))
    return float(tot) < 0.01 and float(both) < 0.001

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
