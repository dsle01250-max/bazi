# -*- coding: utf-8 -*-
"""显潜令簇(源对话 R46–R47)机械核对  作者 Claude-A 2026-09-15(二〇二续)
一、《子平真诠》正文通根判例(ch009:9、ch009:11、ch006:11)对三种根判据:
    P1 藏干成员(同五行);P2 五行层 十二长生∈{长生,临官,帝旺,墓} 或 三会同气(R46 §十二–十三「根首先是五行层概念」);
    P3 十干层(阴干逆行自有长生)同上。另以徐注「仅有五行长生而无十干长生」读法(阴长生不作根)重判
二、十干×十二支全表上 P1 与 P2 的分歧格:是否只出在土(R46「藏干是长生承载的缓存」的可区分处),
    分「土同火长生寅」「土同水长生申」两种约定
三、R47「通根＝K、透干＝Kᵀ,同一连接两方向」:沈氏判为有根而支中无同气藏干的判例(根边存在、透边不存在)
"""
import sys
G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']
elem = lambda g: EL[G.index(g) // 2]
STAGES = ['长生', '沐浴', '冠带', '临官', '帝旺', '衰', '病', '死', '墓', '绝', '胎', '养']
ROOT_STAGES = {'长生', '临官', '帝旺', '墓'}
SANHUI = {b: e for e, bs in (('木', '寅卯辰'), ('火', '巳午未'), ('金', '申酉戌'), ('水', '亥子丑')) for b in bs}
YIN_SHENG = {'乙': '午', '丁': '酉', '己': '酉', '辛': '子', '癸': '卯'}
# 通行藏干表(与《渊海》ch062 等同;亥取壬甲)
CANG = {'子': '癸', '丑': '己癸辛', '寅': '甲丙戊', '卯': '乙', '辰': '戊乙癸', '巳': '丙戊庚',
        '午': '丁己', '未': '己丁乙', '申': '庚壬戊', '酉': '辛', '戌': '戊辛丁', '亥': '壬甲'}

def yang_sheng(e, tu):
    return {'木': '亥', '火': '寅', '金': '巳', '水': '申', '土': '寅' if tu == '火' else '申'}[e]

def stage(g, b, layer, tu='火'):
    if layer == '十干层' and G.index(g) % 2 == 1:
        return STAGES[(Z.index(YIN_SHENG[g]) - Z.index(b)) % 12]
    return STAGES[(Z.index(b) - Z.index(yang_sheng(elem(g), tu))) % 12]

P = {
    'P1藏干': lambda g, b, tu='火': any(elem(x) == elem(g) for x in CANG[b]),
    'P2五行层': lambda g, b, tu='火': stage(g, b, '五行层', tu) in ROOT_STAGES or SANHUI.get(b) == elem(g),
    'P3十干层': lambda g, b, tu='火': stage(g, b, '十干层', tu) in ROOT_STAGES or SANHUI.get(b) == elem(g),
}
assert stage('甲', '亥', '五行层') == '长生' and stage('乙', '戌', '十干层') == '墓' and stage('乙', '戌', '五行层') == '养'

# 沈氏正文判例:True=有根,False=不作根
SHEN = [('甲亥', True), ('甲子', True), ('甲寅', True), ('甲卯', True),     # ch009:9「得一长生禄刃，如甲逢亥子寅卯之类」
        ('甲未', True), ('丙戌', True),                                    # 「得支中一墓库，如甲逢未、丙逢戌之类」
        ('乙戌', False), ('丁丑', False),                                  # 「乙逢戌、丁逢丑、不作此论，以戌中无藏木，丑中无藏火也」
        ('乙辰', True), ('丁未', True),                                    # 「得一余气，如乙逢辰、丁逢未之类」
        ('乙午', True), ('丁酉', True),                                    # 「阴长生不作此论，如乙逢午、丁逢酉之类，然亦为明根，比得一余气」
        ('壬辰', True)]                                                    # ch009:11「阳干逢库，如壬逢辰、丙坐戌之类……水火通根身库」
XU = {k: (False if k in ('乙午', '丁酉') else v) for k, v in SHEN}         # 徐注第26页「仅有五行长生而无十干长生」

def section1():
    res = {}
    for name, f in P.items():
        miss_shen = [k for k, v in SHEN if f(k[0], k[1]) != v]
        miss_xu = [k for k, v in XU.items() if f(k[0], k[1]) != v]
        res[name] = (len(SHEN) - len(miss_shen), miss_shen, len(XU) - len(miss_xu), miss_xu)
    for k, v in res.items():
        print('一、%s:沈正文 %d/13 失配%s | 徐注读法 %d/13 失配%s' % (k, v[0], v[1], v[2], v[3]))
    same12 = all(P['P1藏干'](k[0], k[1]) == P['P2五行层'](k[0], k[1]) for k, _ in SHEN)
    print('   P1 与 P2 在 13 判例上外延相同:', same12)
    return (res['P1藏干'][1] == ['甲子', '乙午', '丁酉'] and res['P2五行层'][1] == ['甲子', '乙午', '丁酉']
            and res['P3十干层'][1] == ['甲子', '乙戌', '丁丑'] and res['P2五行层'][3] == ['甲子'] and same12)

def section2():
    out = {}
    for tu in ('火', '水'):
        diff = [(g, b, P['P1藏干'](g, b), P['P2五行层'](g, b, tu)) for g in G for b in Z
                if P['P1藏干'](g, b) != P['P2五行层'](g, b, tu)]
        elems = sorted({elem(g) for g, *_ in diff})
        cells = sorted({b + ('藏有' if p1 else '长生有') for g, b, p1, _ in diff if elem(g) == '土'}, key=lambda s: Z.index(s[0]))
        out[tu] = (len(diff), elems, cells)
        print('二、土同%s长生:P1≠P2 格数 %d(按干计),涉及五行 %s,土的分歧支 %s' % (tu, len(diff), elems, cells))
    return out['火'][1] == ['土'] and out['水'][1] == ['土'] and out['火'][0] > 0 and out['水'][0] > 0

def section3():
    asym = [k for k, v in SHEN if v and not P['P1藏干'](k[0], k[1])]
    print('三、沈判有根而支中无同气藏干(根边有、透边无):', asym)
    return asym == ['甲子', '乙午', '丁酉']

if __name__ == '__main__':
    ok = [section1(), section2(), section3()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
