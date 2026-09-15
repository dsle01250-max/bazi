# -*- coding: utf-8 -*-
"""宫位簇(源对话 R33/R36/R38)机械核对  作者 Claude-A 2026-09-15(二〇〇续)
一、《渊海》ch019 年上起月 / ch020 日上起时:按口诀逐位推(不用公式),检验
    (a) 单一「子=0」编号下 g=2p+b 对时 120/120、对月是否只在子丑失配;(b) 按各自起点编号是否 120/120;
    (c) 月柱跨年、时柱跨日是否连续六十循环;(d) 月柱能否反推年干模 5(信息无方向);(e) 形式组合数
二、三张月内分日/用事表:J=《渊海》ch061 节气歌;K=《渊海》ch198–209 各月候诗诀眉批(卯月无眉批);
    Z=醉醒子(《命理探原》ch037:13)春三月原文。检验 R36「孟5+5+20/仲7+23/季7+5+18」出自哪张表、
    K 季月余气与库的日数分配是否一致、K 墓库成员阴阳是否一致、墓库成员是否进入分日序列
三、「将来者进,功成者退」:《五行精纪》ch015:105 丑月例(庚辛功成、甲丙将来)对 R36 十二长生进退分组,
    分五行层(阴阳同生)与十干层(阳生阴死)两种算
"""
import sys
G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']

# ── 一 ──────────────────────────────────────────────────────────────
# ch019「甲己之年丙作首，乙庚之岁戊为头，丙辛之岁寻庚上，丁壬壬位顺行流，若言戊癸何方发？甲寅之上好追求」;「以正月为丙寅、二月丁卯，一顺数去」
YUE_SHOU = {'甲': '丙', '己': '丙', '乙': '戊', '庚': '戊', '丙': '庚', '辛': '庚', '丁': '壬', '壬': '壬', '戊': '甲', '癸': '甲'}
# ch020「甲己还加甲，乙庚丙作初，丙辛从戊起，丁壬庚子居，戊癸何方发？壬子是真途」;「从时上起甲子，至本人生时」
SHI_SHOU = {'甲': '甲', '己': '甲', '乙': '丙', '庚': '丙', '丙': '戊', '辛': '戊', '丁': '庚', '壬': '庚', '戊': '壬', '癸': '壬'}
assert YUE_SHOU['甲'] == '丙' and SHI_SHOU['戊'] == '壬'

def months_of_year(yg):            # 正月寅起,顺数十二位
    s = G.index(YUE_SHOU[yg])
    return [(G[(s + k) % 10], Z[(2 + k) % 12]) for k in range(12)]

def hours_of_day(dg):              # 子时起,顺数十二位
    s = G.index(SHI_SHOU[dg])
    return [(G[(s + k) % 10], Z[k % 12]) for k in range(12)]

def section1():
    ok = True
    miss_m = []; hit_h = 0; cut_m = 0; cut_h = 0
    for p, pg in enumerate(G):
        for k, (g, b) in enumerate(months_of_year(pg)):
            if G.index(g) != (2 * p + Z.index(b)) % 10:
                miss_m.append(pg + b)
            cut_m += G.index(g) == (2 * p + 2 + k) % 10
        for k, (g, b) in enumerate(hours_of_day(pg)):
            hit_h += G.index(g) == (2 * p + Z.index(b)) % 10
            cut_h += G.index(g) == (2 * p + k) % 10
    miss_br = sorted({m[1] for m in miss_m})
    print('一(a) 子=0 编号 g=2p+b:时 %d/120,月失配 %d 处,失配月支=%s' % (hit_h, len(miss_m), miss_br))
    print('一(b) 各按起点编号(月寅=0/时子=0):月 %d/120,时 %d/120' % (cut_m, cut_h))
    ok &= hit_h == 120 and len(miss_m) == 20 and miss_br == ['丑', '子'] and cut_m == 120 and cut_h == 120

    def cont(seq):
        idx = [next(n for n in range(60) if G[n % 10] == g and Z[n % 12] == b) for g, b in seq]
        return sum((idx[i + 1] - idx[i]) % 60 == 1 for i in range(len(idx) - 1)), len(idx) - 1
    ms = [x for n in range(60) for x in months_of_year(G[n % 10])]
    hs = [x for n in range(60) for x in hours_of_day(G[n % 10])]
    cm, cn = cont(ms); ch, chn = cont(hs)
    print('一(c) 月柱跨年连续 %d/%d,时柱跨日连续 %d/%d' % (cm, cn, ch, chn))
    ok &= cm == cn and ch == chn

    inv = {}
    for p in range(5):
        for g, b in months_of_year(G[p]):
            inv.setdefault(g + b, set()).add(p)
    injective = len(inv) == 60 and all(len(v) == 1 for v in inv.values())
    print('一(d) (年干模5,月支)→月柱 单射:%s(月柱可反推年干所属合化组)' % injective)
    n = 60 * 12 * 60 * 12
    print('一(e) 形式组合数 60×12×60×12 =', n)
    return ok and injective and n == 518400

# ── 二 ──────────────────────────────────────────────────────────────
# J:《渊海》ch061 节气歌(与 工具/十干与河洛簇核对_Claude-A.py 第四节同一转录)
J = {'子': {'壬': 10, '癸': 20}, '丑': {'癸': 9, '辛': 3, '己': 18}, '寅': {'戊': 7, '丙': 7, '甲': 16},
     '卯': {'甲': 10, '乙': 20}, '辰': {'乙': 9, '癸': 3, '戊': 18}, '巳': {'庚': 9, '丙': 16, '戊': 5},
     '午': {'丙': 10, '丁': 10, '己': 9}, '未': {'丁': 9, '乙': 3, '己': 18},
     '申': {'己': 7, '戊': 3, '壬': 3, '庚': 17}, '酉': {'庚': 10, '辛': 20},
     '戌': {'辛': 9, '丁': 3, '戊': 18}, '亥': {'戊': 7, '甲': 5, '壬': 18}}
# K:《渊海》ch198–209 眉批,照录成员名(艮土、丁丙火、乾金不强改为干);卯月 ch199 无眉批
K = {'寅': {'甲': 22, '艮土': 3, '丁丙火': 5},          # ch198:9「甲木旺二十二日，艮土生三日，丁丙火生主五日，戊土寄生于寅」
     '卯': None,
     '辰': {'戊': 18, '癸': 5, '乙': 7},                # ch200:9
     '巳': {'丙': 22, '庚': 5, '戊': 3},                # ch201:9
     '午': {'丁': 22, '丙': 7},                         # ch202:9
     '未': {'己': 18, '丁': 7, '乙': 5},                # ch203:9
     '申': {'庚': 22, '壬': 5, '戊': 2},                # ch204:9
     '酉': {'辛': 23, '庚': 7},                         # ch205:9
     '戌': {'戊': 18, '辛': 7, '丙': 5},                # ch206:9「丙火库五日」
     '亥': {'乾金': 3, '甲': 6, '壬': 21},              # ch207:9
     '子': {'壬': 7, '癸': 23},                         # ch208:9
     '丑': {'癸': 5, '辛': 7, '己': 18}}                # ch209:9「癸水五日，辛金库七日，己土十八日」
# Z:醉醒子春三月,按原文日界落到寅卯辰(寅卯各 30 日为假设,原文只给「惊蛰后六日」「清明后十二日」)
ZS = {'寅': {'甲': 30}, '卯': {'甲': 6, '乙': 24}, '辰': {'乙': 12, '戊': 18}}
KU = {'辰': '水', '未': '木', '戌': '火', '丑': '金'}     # 季月所含墓库五行
YU = {'辰': '木', '未': '火', '戌': '金', '丑': '水'}     # 季月余气五行
MENG, ZHONG, JI = '寅巳申亥', '子卯午酉', '辰未戌丑'
elem = lambda g: EL[G.index(g) // 2] if g in G else None

def section2():
    ok = True
    sums = {b: (sum(v.values()) if v else None) for b, v in K.items()}
    short = sorted(b for b, s in sums.items() if s is not None and s != 30)
    print('二(1) K 各月合计:', sums, '| 不足30日:', short)
    ok &= short == ['午', '申'] and sums['卯'] is None

    pat = {'孟': (MENG, [5, 5, 20]), '仲': (ZHONG, [7, 23]), '季': (JI, [5, 7, 18])}
    found = {}
    for name, tab in (('J', J), ('K', K)):
        for grp, (brs, ms) in pat.items():
            found[(name, grp)] = [b for b in brs if tab[b] and sorted(tab[b].values()) == sorted(ms)]
    print('二(2) R36 日数型出现处:', {f'{a}{g}': v for (a, g), v in found.items()})
    ok &= found[('K', '仲')] == ['子', '酉'] and found[('K', '季')] == ['辰', '未', '戌', '丑'] \
        and not found[('K', '孟')] and not found[('J', '孟')] and not found[('J', '仲')] and not found[('J', '季')]

    role = {}
    for b in JI:
        yu = next(g for g in K[b] if elem(g) == YU[b]); ku = next(g for g in K[b] if elem(g) == KU[b])
        role[b] = (yu + str(K[b][yu]), ku + str(K[b][ku]))
    swapped = [b for b in JI if int(role[b][0][1:]) < int(role[b][1][1:])]
    print('二(3) K 季月(余气,库):', role, '| 余气日数少于库者:', swapped)
    ok &= swapped == ['丑']

    yinyang = lambda tab: {b: ('阳' if G.index(next(g for g in tab[b] if elem(g) == KU[b])) % 2 == 0 else '阴') for b in JI}
    kyy, jyy = yinyang(K), yinyang(J)
    print('二(4) 墓库成员阴阳 K:', kyy, '| J:', jyy)
    ok &= kyy == {'辰': '阴', '未': '阴', '戌': '阳', '丑': '阴'} and set(jyy.values()) == {'阴'}

    in_seq = all(any(elem(g) == KU[b] and n > 0 for g, n in tab[b].items()) for tab in (J, K) for b in JI)
    zs_ku = any(elem(g) == '水' for g in ZS['辰'])
    print('二(5) 墓库成员进入分日序列:J、K 四季月皆是=%s;醉醒子辰月含水=%s' % (in_seq, zs_ku))
    ok &= in_seq and not zs_ku

    cmp_ = {b: (ZS[b], K[b], J[b]) for b in '寅卯辰'}
    print('二(6) 春三月 Z / K / J:', cmp_)
    non_stem = {b: [g for g in v if g not in G] for b, v in K.items() if v}
    non_stem = {b: v for b, v in non_stem.items() if v}
    print('二(7) K 中以卦名或双干记的成员:', non_stem)
    ok &= non_stem == {'寅': ['艮土', '丁丙火'], '亥': ['乾金']}
    return ok

# ── 三 ──────────────────────────────────────────────────────────────
STAGES = ['长生', '沐浴', '冠带', '临官', '帝旺', '衰', '病', '死', '墓', '绝', '胎', '养']
YANG_SHENG = {'木': '亥', '火': '寅', '土': '寅', '金': '巳', '水': '申'}
YIN_SHENG = {'乙': '午', '丁': '酉', '己': '酉', '辛': '子', '癸': '卯'}
JIN = {'胎', '养', '长生', '沐浴', '冠带', '临官'}; TUI = {'衰', '病', '死', '墓', '绝'}

def stage(g, b, layer):
    if layer == '十干层' and G.index(g) % 2 == 1:
        return STAGES[(Z.index(YIN_SHENG[g]) - Z.index(b)) % 12]
    return STAGES[(Z.index(b) - Z.index(YANG_SHENG[elem(g)])) % 12]

def section3():
    assert stage('甲', '亥', '五行层') == '长生' and stage('乙', '午', '十干层') == '长生' and stage('乙', '亥', '十干层') == '死'
    truth = {'甲': '进', '丙': '进', '庚': '退', '辛': '退'}          # 精纪 ch015:105:甲丙将来,庚辛功成
    res = {}
    for layer in ('五行层', '十干层'):
        r = {}
        for g in truth:
            s = stage(g, '丑', layer)
            r[g] = (s, '进' if s in JIN else '退' if s in TUI else '转折')
        res[layer] = (r, sum(r[g][1] == truth[g] for g in truth))
    print('三、丑月 R36 分组 vs 精纪:', res)
    return res['五行层'][1] == 4 and res['十干层'][1] == 3 and res['十干层'][0]['辛'][0] == '养'

if __name__ == '__main__':
    ok = [section1(), section2(), section3()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
