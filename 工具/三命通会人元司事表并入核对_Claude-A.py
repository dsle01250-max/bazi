# -*- coding: utf-8 -*-
"""三命通会人元司事表并入核对  作者 Claude-A 2026-09-16(二一三续)
用户许可联网后取得第五张分日表 M=《三命通会》卷二「论人元司事」。
见证(均为电子转录,非影印;版本未直接核对原刻):
  维基文库《三命通會/卷二》、《三命通會(四庫全書本)/卷02》、《欽定古今圖書集成·藝術典》第596卷(转引三命通会)、
  quanxue.cn、hao86.com 两处现代转录。五处对午、巳两条与逐月日数一致。
本件检验:
一、M 十二月逐月合三十日;三种模板(孟 5+5+20、仲 7+23、季 7+5+18),巳月用季月式为孟月中的例外
二、午月三家并比:M 仲月本气 23 ⇒ 旧本眉批 O 午月本气 22 少一日;节气歌 J 午月另有第三成分己九日
三、季月墓库成员三分:M 阳干／J 阴干／O 混合(坐实一九八续 R13「三命通会作阳干」,此前仓库无此书标为?)
四、R36「5、7、18、20、23 来自五日候网格」再判:M 孟月 5+5+20 全在候网格上,仲 7+23、季 7+5+18 不在
五、寅月「戊」:三命通会「寅屬艮，艮為山，山為剛土，即戊土也」「己土生于酉而死于寅」⇒ 二一一续读法(i)得明代子平内证
"""
import sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = '子丑寅卯辰巳午未申酉戌亥'
ROLE = {b: ('孟' if b in '寅巳申亥' else '仲' if b in '子卯午酉' else '季') for b in Z}

# M:《三命通会》卷二 论人元司事(成分, 日数);卦名成分照原文写「艮土」「坤土」
M = {'寅': [('艮土', 5), ('丙', 5), ('甲', 20)], '卯': [('甲', 7), ('乙', 23)],
     '辰': [('乙', 7), ('壬墓库', 5), ('戊', 18)], '巳': [('戊', 7), ('庚', 5), ('丙', 18)],
     '午': [('丙', 7), ('丁', 23)], '未': [('丁', 7), ('甲墓库', 5), ('己', 18)],
     '申': [('坤土', 5), ('壬', 5), ('庚', 20)], '酉': [('庚', 7), ('辛', 23)],
     '戌': [('辛', 7), ('丙墓库', 5), ('戊', 18)], '亥': [('戊', 5), ('甲', 5), ('壬', 20)],
     '子': [('壬', 7), ('癸', 23)], '丑': [('癸', 7), ('庚墓库', 5), ('己', 18)]}
# 午月三家
WU = {'M 三命通会': [('丙', 7), ('丁', 23)], 'O 旧本眉批': [('丙', 7), ('丁', 22)], 'J 节气歌': [('丙', 10), ('丁', 10), ('己', 9)]}
ZI = {'M 三命通会': [('壬', 7), ('癸', 23)], 'O 旧本眉批': [('壬', 7), ('癸', 23)], 'J 节气歌': [('壬', 10), ('癸', 20)]}
# 季月墓库成员
KU = {'M 三命通会': {'辰': '壬', '未': '甲', '戌': '丙', '丑': '庚'},
      'J 节气歌': {'辰': '癸', '未': '乙', '戌': '丁', '丑': '辛'},
      'O 旧本眉批': {'辰': '癸', '未': '癸', '戌': '丙', '丑': '辛'}}
YANG = set('甲丙戊庚壬')
# 三命通会 论天干阴阳生死 两句(电子转录;维基文库《三命通會/卷二》与古今图书集成596卷同)
SMTH_GEN = '寅屬艮，艮為山，山為剛土，即戊土也，賴丙火而生焉'
SMTH_JI = '故己土生于酉而死于寅'

def section1():
    tot = {b: sum(d for _, d in M[b]) for b in Z}
    pat = {b: tuple(d for _, d in M[b]) for b in Z}
    byrole = {}
    for b in Z:
        byrole.setdefault(ROLE[b], {}).setdefault(pat[b], []).append(b)
    print('一、M 逐月合计:%s' % tot)
    for r in ('孟', '仲', '季'):
        print('   %s月模板:%s' % (r, {k: ''.join(v) for k, v in byrole[r].items()}))
    return (set(tot.values()) == {30} and byrole['仲'] == {(7, 23): ['子', '卯', '午', '酉']}
            and byrole['季'] == {(7, 5, 18): ['丑', '辰', '未', '戌']}
            and byrole['孟'][(5, 5, 20)] == ['寅', '申', '亥'] and byrole['孟'][(7, 5, 18)] == ['巳'])

def section2():
    s = {k: sum(d for _, d in v) for k, v in WU.items()}
    sz = {k: sum(d for _, d in v) for k, v in ZI.items()}
    j_third = [x for x in WU['J 节气歌'] if x[0] not in '丙丁']
    o_benqi = dict(WU['O 旧本眉批'])['丁']; m_benqi = dict(WU['M 三命通会'])['丁']
    print('二、午月合计:%s | 子月合计:%s' % (s, sz))
    print('   M 与 O 同为「余气七＋本气」型,本气 M=%d、O=%d ⇒ 差 %d 日;J 另有第三成分 %s' % (
        m_benqi, o_benqi, m_benqi - o_benqi, j_third))
    return (s['M 三命通会'] == 30 and s['O 旧本眉批'] == 29 and s['J 节气歌'] == 29
            and sz['O 旧本眉批'] == sz['M 三命通会'] == 30 and m_benqi - o_benqi == 1 and j_third == [('己', 9)])

def section3():
    kind = {}
    for t, d in KU.items():
        ys = {b: ('阳' if g in YANG else '阴') for b, g in d.items()}
        kind[t] = '全阳' if set(ys.values()) == {'阳'} else ('全阴' if set(ys.values()) == {'阴'} else '混合')
    print('三、季月墓库成员:%s' % {t: ''.join(KU[t][b] for b in '辰未戌丑') for t in KU})
    print('   阴阳:%s' % kind)
    return kind == {'M 三命通会': '全阳', 'J 节气歌': '全阴', 'O 旧本眉批': '混合'}

def section4():
    on_grid = {b: all(d % 5 == 0 for _, d in M[b]) for b in Z}
    meng = sorted((b for b in Z if ROLE[b] == '孟' and on_grid[b]), key=Z.index)
    others = sorted((b for b in Z if ROLE[b] != '孟' and on_grid[b]), key=Z.index)
    nums = sorted({d for b in Z for _, d in M[b]})
    print('四、M 所用日数:%s | 全为五日候之倍数的月:孟%s、其他%s' % (nums, meng, others))
    print('   ⇒ 二〇〇续「孟月 5+5+20 两表皆无」撤回:三命通会孟月正是 5+5+20,且全在候网格上;')
    print('     但 7、18、23 仍非五之倍数 ⇒ R36 由「✗」改「✎ 部分成立(限孟月)」')
    return meng == ['寅', '申', '亥'] and others == [] and nums == [5, 7, 18, 20, 23]

def section5():
    ok = '艮' in SMTH_GEN and '即戊土也' in SMTH_GEN and '死于寅' in SMTH_JI
    m_yin = M['寅'][0][0]
    print('五、三命通会:「%s」;「%s」' % (SMTH_GEN, SMTH_JI))
    print('   M 寅月首段名目=%s(与旧本眉批 O、ch077 注 Q 同作艮土;节气歌 J 作戊)' % m_yin)
    print('   ⇒ 「艮土＝戊土」有明代子平书内证,不必只靠清代堪舆《罗经透解》;「己死于寅」亦为该书明文')
    return ok and m_yin == '艮土'

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
