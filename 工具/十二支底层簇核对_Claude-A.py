# -*- coding: utf-8 -*-
"""十二支底层簇(源对话 R20/R21/R25/R26/R55/R57)的机械核对

作者: Claude-A  2026-09-15(一九六续)
配套备忘: 备忘/增量备忘_20260915_十二支底层簇审查_五行层十干层分叉与原典核对_Claude-A.md

一、非土藏干各成员在两种十二长生下的阶段:五行层(阴阳同生、顺行) vs 十干层(阳生阴死)
二、R55「对宫元素∈绝胎养」与《考原》三杀两说(三合五行绝胎养之位 / 三合五行当旺之冲)外延是否相同
三、R57 坐标换算 c=p−s、e=1−c;R20 阴干相位 p₋=7−p₊
四、R26「60=5×6×2 共享阴阳位」的状态计数
运行: python 工具/十二支底层簇核对_Claude-A.py   (与期望不符则非零退出)
"""
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
ST = ['长生', '沐浴', '冠带', '临官', '帝旺', '衰', '病', '死', '墓', '绝', '胎', '养']
# 常见固定藏干(与 Codex A04 所用《渊海》藏遁歌系一致)
HID = {'子': '癸', '丑': '己癸辛', '寅': '甲丙戊', '卯': '乙', '辰': '戊乙癸', '巳': '丙戊庚',
       '午': '丁己', '未': '己丁乙', '申': '庚壬戊', '酉': '辛', '戌': '辛丁戊', '亥': '壬甲'}
ELEM = dict(zip('甲乙丙丁戊己庚辛壬癸', ['木', '木', '火', '火', '土', '土', '金', '金', '水', '水']))
ELEM_ANCHOR = {'木': '亥', '火': '寅', '金': '巳', '水': '申'}              # 《五行大义》ch003:693-715
YANG = {'甲': '亥', '丙': '寅', '庚': '巳', '壬': '申'}
YIN = {'乙': '午', '丁': '酉', '辛': '子', '癸': '卯'}                        # 阳生阴死

def stage_elem(e, b):
    return (Z.index(b) - Z.index(ELEM_ANCHOR[e])) % 12

def stage_stem(g, b):
    if g in YANG:
        return (Z.index(b) - Z.index(YANG[g])) % 12
    return (Z.index(YIN[g]) - Z.index(b)) % 12

# canary:口诀锚点
assert ST[stage_elem('木', '未')] == '墓' and ST[stage_elem('水', '卯')] == '死'      # 五行大义「死于卯,葬于辰」之水
assert ST[stage_stem('乙', '午')] == '长生' and ST[stage_stem('乙', '亥')] == '死' and ST[stage_stem('乙', '戌')] == '墓'
assert ST[stage_stem('癸', '丑')] == '冠带' and ST[stage_stem('辛', '丑')] == '养'    # 探原「丑为癸之冠带」;辛在丑=养

def section1():
    bad_e, bad_s, rows = [], [], []
    for b in '寅卯辰巳午未申酉戌亥子丑':
        cells = []
        for g in HID[b]:
            if ELEM[g] == '土':
                continue
            se, ss = stage_elem(ELEM[g], b), stage_stem(g, b)
            if se >= 9: bad_e.append(b + g)
            if ss >= 9: bad_s.append(b + g)
            cells.append('%s:%s/%s' % (g, ST[se], ST[ss]))
        rows.append('  %s %-4s %s' % (b, HID[b], '  '.join(cells)))
    print('一、非土藏干阶段(五行层/十干层)'); print('\n'.join(rows))
    print('  落绝胎养: 五行层=%s  十干层=%s' % (bad_e or '无', bad_s))
    return bad_e == [] and sorted(bad_s) == sorted(['辰癸', '未乙', '戌丁', '丑辛'])

def section2():
    season = {b: i // 3 for i, b in enumerate('寅卯辰巳午未申酉戌亥子丑')}
    C = ['木', '火', '金', '水']
    SANHE_WANG = {'木': '卯', '火': '午', '金': '酉', '水': '子'}
    ok_all = True
    for e in C:
        jty = {b for b in Z if stage_elem(e, b) in (9, 10, 11)}                       # 曹氏说
        chong = Z[(Z.index(SANHE_WANG[e]) + 6) % 12]
        s = season[chong]; chong_season = {b for b in season if season[b] == s}        # 当旺之冲所在季
        opp = {b for b in season if C[(season[b] + 2) % 4] == e}                       # R55 对宫季
        same = jty == chong_season == opp
        ok_all &= same
        print('  %s: 绝胎养=%s 当旺之冲季=%s 对宫季=%s 相同=%s' % (e, ''.join(sorted(jty, key=Z.index)),
              ''.join(sorted(chong_season, key=Z.index)), ''.join(sorted(opp, key=Z.index)), same))
    print('二、三说外延相同:', ok_all)
    return ok_all

def section3():
    ok1 = all((n % 4) == (((n % 3) - (n // 3)) % 4) for n in range(12))                # c = p - s(寅=0)
    ok2 = all((((n // 3) + 1 - (n % 3)) % 4) == ((1 - (n % 4)) % 4) for n in range(12))  # e = 1 - c
    ok3 = all((stage_stem(y, b) == (7 - stage_stem(x, b)) % 12) for x, y in zip('甲丙庚壬', '乙丁辛癸') for b in Z)
    print('三、c=p−s:%s  e=1−c:%s  p₋=7−p₊:%s' % (ok1, ok2, ok3))
    return ok1 and ok2 and ok3

def section4():
    a = len({(n % 5, n % 6, n % 2) for n in range(60)})
    b = len({(n % 5, n % 12) for n in range(60)})
    same_parity = all(x % 2 == (x + 6) % 2 for x in range(12))
    print('四、(mod5,mod6,阴阳)=%d 态  (mod5,mod12)=%d 态  对冲两支同奇偶=%s' % (a, b, same_parity))
    return a == 30 and b == 60 and same_parity

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
