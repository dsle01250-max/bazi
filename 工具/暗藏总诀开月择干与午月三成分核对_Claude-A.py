# -*- coding: utf-8 -*-
"""暗藏总诀开月择干与午月三成分核对  作者 Claude-A 2026-09-16(二一二续)
接二一一续三处遗留:①暗藏总诀(C)亥月首段「癸」;②寅月首段「戊」对丑本气「己」;③午月缺日的机制。
本件的判据是**十干层(阳生阴死)十二运位**,戊己按火土同宫(戊长生寅、己长生酉)与水土同宫(戊长生申、己长生卯)两路线分别算。
一、C 十二月首段的运位:是否都落在「长生/冠带/临官/帝旺」四位
二、上月本气在新月支的运位:预言「弱则不用作首段」;实际不合开月余气之月与预言弱位之月是否同一集合(精确 3 选 12 概率)
三、C 用不用水土同宫:申、亥两月有无土成分;对 J(节气歌)作同样检查
四、寅月为何不作「己」:丑本气己在寅为死;各表寅月首段名目
五、午月是唯一「仲月而藏干两干」者(《渊海》ch062 藏遁歌:子卯酉皆言「独」,午言「丁火并己土」)
    ⇒ 仲月两格模板容不下第三成分;逐表检查午月是否即该表仲月中的失常者
"""
import sys, os
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def txt(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return f.read()

G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
YANG = set('甲丙戊庚壬')
STAGE = ['长生', '沐浴', '冠带', '临官', '帝旺', '衰', '病', '死', '墓', '绝', '胎', '养']
STRONG = {'长生', '冠带', '临官', '帝旺'}          # 沐浴=败地,不计入「有力」
BENQI = {'子': '癸', '丑': '己', '寅': '甲', '卯': '乙', '辰': '戊', '巳': '丙',
         '午': '丁', '未': '己', '申': '庚', '酉': '辛', '戌': '戊', '亥': '壬'}
prev = lambda b: Z[(Z.index(b) - 1) % 12]
ROLE = {b: ('孟' if b in '寅巳申亥' else '仲' if b in '子卯午酉' else '季') for b in Z}
# 长生支:火土同宫 / 水土同宫(只改戊己)
CS_HUOTU = {'甲': '亥', '丙': '寅', '戊': '寅', '庚': '巳', '壬': '申', '乙': '午', '丁': '酉', '己': '酉', '辛': '子', '癸': '卯'}
CS_SHUITU = dict(CS_HUOTU, **{'戊': '申', '己': '卯'})

def stage(gan, zhi, route=CS_HUOTU):
    i0 = Z.index(route[gan]); i = Z.index(zhi)
    step = (i - i0) % 12 if gan in YANG else (i0 - i) % 12
    return STAGE[step]

# C(暗藏总诀)各月首段:四本一致(渊海版系A/B、星平会海CADAL/排印);卯月「乙木未用事」读作甲木仍在
C_FIRST = {'子': '壬', '丑': '癸', '寅': '丙', '卯': '甲', '辰': '乙', '巳': '戊',
           '午': '己', '未': '丁', '申': '壬', '酉': '庚', '戌': '辛', '亥': '癸'}
C_ALL = {'寅': '丙甲', '卯': '乙', '辰': '乙癸戊', '巳': '戊丙', '午': '己丙丁', '未': '丁乙己',
         '申': '壬庚', '酉': '庚辛', '戌': '辛丁己', '亥': '癸壬甲', '子': '壬癸', '丑': '癸辛己'}
J_ALL = {'寅': '戊丙甲', '卯': '甲乙', '辰': '乙癸戊', '巳': '庚丙戊', '午': '丙丁己', '未': '丁乙己',
         '申': '己戊壬庚', '酉': '庚辛', '戌': '辛丁戊', '亥': '戊甲壬', '子': '壬癸', '丑': '癸辛己'}
# 各表寅、申两月首段名目
YIN_SHEN = {'J 节气歌': ('戊', '己'), 'T 定局之图': ('戊', '己'), 'C 暗藏总诀': ('丙', '壬'),
            'N 神峰': ('火', '坤土'), 'O 旧本眉批': ('艮土', '坤土'), 'Q ch077 注': ('艮土余气', None)}
# 各表仲月:是否合 30 日/是否闭合
ZHONG = {'J 节气歌': {'子': 30, '卯': 30, '午': 29, '酉': 30},
         'O 旧本眉批': {'子': 30, '卯': None, '午': 29, '酉': 30},
         'T 定局之图(分数栏)': {'子': 10.0, '卯': 10.0, '午': 9.6, '酉': 10.0}}

def section1():
    rows = {b: stage(C_FIRST[b], b) for b in Z}
    bad = {b: s for b, s in rows.items() if s not in STRONG}
    print('一、C 各月首段运位(火土同宫):%s' % rows)
    print('   不在「长生/冠带/临官/帝旺」者:%s' % bad)
    return not bad

def section2():
    pos = {b: stage(BENQI[prev(b)], b) for b in Z}
    weak = sorted((b for b, s in pos.items() if s not in STRONG), key=Z.index)
    dev = sorted((b for b in Z if C_FIRST[b] != BENQI[prev(b)]), key=Z.index)
    # 午月:上月本气丙在午为帝旺(有力),C 首段却作己 —— 取决于「小满過午/過五」异文
    dev_wo_wu = [b for b in dev if b != '午']
    p_exact = Fraction(1, 220)   # C(12,3)
    print('二、上月本气在本月的运位:%s' % pos)
    print('   预言不可用作首段(弱位)之月:%s | C 实际不作上月本气之月:%s(去午:%s)' % (weak, dev, dev_wo_wu))
    print('   两集合相同(去午后):%s;若随机取三月,恰好相同的概率 = %s' % (weak == dev_wo_wu, p_exact))
    print('   午月:丙在午为%s(有力)⇒ 按本判据应以丙起,与渊海本「小满過午丙火光」相合,与星平会海本「過五」不合' % pos['午'])
    # 敏感性:判据边界(沐浴算不算有力)是看过申月之后才定的,两种取法都报
    weak2 = sorted((b for b, s in pos.items() if s not in (STRONG | {'沐浴'})), key=Z.index)
    print('   ★判据边界敏感性:若把沐浴也算有力,弱位之月为 %s,与实际差 %s(申月不再被预言)' % (weak2, sorted(set(dev_wo_wu) ^ set(weak2), key=Z.index)))
    return (weak == ['寅', '申', '亥'] == dev_wo_wu and pos['午'] == '帝旺' and dev == ['寅', '午', '申', '亥']
            and weak2 == ['寅', '亥'])

def section3():
    tu = lambda d: sorted((b for b in d if set(d[b]) & set('戊己')), key=Z.index)
    c_tu, j_tu = tu(C_ALL), tu(J_ALL)
    c_meng = [b for b in c_tu if ROLE[b] == '孟']; j_meng = [b for b in j_tu if ROLE[b] == '孟']
    # 水土同宫下申、亥才会有土
    print('三、含土之月  C:%s(孟月:%s) | J:%s(孟月:%s)' % (c_tu, c_meng, j_tu, j_meng))
    print('   C 申、亥无土 ⇒ 只用火土同宫一路;J 四孟皆有土 ⇒ 两路线并用')
    print('   戊在申、亥的运位 火土同宫=%s/%s,水土同宫=%s/%s' % (
        stage('戊', '申'), stage('戊', '亥'), stage('戊', '申', CS_SHUITU), stage('戊', '亥', CS_SHUITU)))
    return c_meng == ['巳'] and j_meng == ['寅', '巳', '申', '亥'] and stage('戊', '亥', CS_SHUITU) == '临官'

def section4():
    ji_yin, ji_shen = stage('己', '寅'), stage('己', '申')
    wu_yin = stage('戊', '寅')
    none_ji_yin = [k for k, v in YIN_SHEN.items() if v[0] and '己' in v[0]]
    ji_shen_tables = sorted(k for k, v in YIN_SHEN.items() if v[1] and '己' in v[1])
    print('四、己在寅=%s,己在申=%s,戊在寅=%s' % (ji_yin, ji_shen, wu_yin))
    print('   寅月首段作「己」的表:%s(共 %d 家) | 申月首段作「己」的表:%s' % (none_ji_yin, len(none_ji_yin), ji_shen_tables))
    return ji_yin == '死' and ji_shen == '沐浴' and wu_yin == '长生' and not none_ji_yin and ji_shen_tables == ['J 节气歌', 'T 定局之图']

def section5():
    cang = txt('书籍', '渊海子平（全本）', 'ch062.txt')
    du = all(s in cang for s in ('卯宫乙木独相逢', '酉宫辛字独丰隆', '午宫丁火并己土'))
    zhong_two = {'子': '癸', '卯': '乙', '酉': '辛'}
    irregular = {}
    for t, d in ZHONG.items():
        vals = {b: v for b, v in d.items() if v is not None}
        norm = max(set(vals.values()), key=list(vals.values()).count)
        irregular[t] = sorted((b for b, v in vals.items() if v != norm), key=Z.index)
    print('五、藏遁歌「子卯酉皆言独、午言丁火并己土」:%s;仲月单干 %s,午月两干(丁己)' % (du, zhong_two))
    print('   各表仲月失常者:%s' % irregular)
    return du and all(v == ['午'] for v in irregular.values())

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
