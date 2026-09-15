# -*- coding: utf-8 -*-
"""十干与河洛定位簇(源对话 R01/R02/R07/R11/R13)的机械核对

作者: Claude-A  2026-09-15(一九八续)
配套备忘: 备忘/增量备忘_20260915_十干与河洛定位簇审查_洛书能表达什么与三个土模型_Claude-A.md

一、地支经后天八卦落洛书数后,六冲/三会/三合/六合/六害/生旺墓各有没有不变量(R02「洛书=位置空间,适合解释冲合三合三会」)
二、五合化气 C=U+2(R07)是否等同《渊海》眉批「逢龙即化」:五虎遁起月推到辰月之干的五行
三、河图两种纳干法:A 五行生成数(甲3乙8…)与 B 十干序数(甲1…癸10,《考原》ch004:285)下「相差 5 成对」各配出什么
四、《渊海》ch061 分日歌按五行汇总天数(R13 所说「不止一套年度分配」)
运行: python 工具/十干与河洛簇核对_Claude-A.py   (与期望不符则非零退出)
"""
import sys

Z = '子丑寅卯辰巳午未申酉戌亥'
G = '甲乙丙丁戊己庚辛壬癸'
EL = ['木', '火', '土', '金', '水']
LUO = dict(zip(Z, [1, 8, 8, 3, 4, 4, 9, 2, 2, 7, 6, 6]))   # 坎1 艮8(丑寅) 震3 巽4(辰巳) 离9 坤2(未申) 兑7 乾6(戌亥)
assert LUO['子'] + LUO['午'] == 10 and LUO['寅'] == LUO['丑'] == 8          # canary

def section1():
    chong = [(Z[b], Z[(b + 6) % 12]) for b in range(6)]
    sanhui = ['寅卯辰', '巳午未', '申酉戌', '亥子丑']
    sanhe = ['申子辰', '寅午戌', '巳酉丑', '亥卯未']
    liuhe = ['子丑', '寅亥', '卯戌', '辰酉', '巳申', '午未']
    liuhai = ['子未', '丑午', '寅巳', '卯辰', '申亥', '酉戌']
    s = lambda xs: sorted({sum(LUO[c] for c in x) for x in xs})
    r = {'六冲和': s([a + b for a, b in chong]), '三会和': s(sanhui), '三合和': s(sanhe),
         '六合和': s(liuhe), '六害和': s(liuhai)}
    collide = len({frozenset((LUO[a], LUO[b])) for a, b in chong})
    parity = {k: sorted({LUO[b] % 2 for b in v}) for k, v in
              {'孟(长生)': '寅巳申亥', '仲(帝旺)': '子卯午酉', '季(墓)': '辰未戌丑'}.items()}
    print('一、洛书不变量:', r, '| 六冲在洛书上不同的数对:', collide, '/6 | 奇偶:', parity)
    ok = (r['六冲和'] == [10] and r['三会和'] == [15] and len(r['三合和']) > 1 and len(r['六合和']) > 1
          and len(r['六害和']) > 1 and collide == 4 and parity['孟(长生)'] == parity['季(墓)'] == [0]
          and parity['仲(帝旺)'] == [1])
    return ok

def section2():
    ok = True
    for u in range(5):
        pair = G[u] + G[u + 5]
        yin_month = (2 * u + 2) % 10                 # 年干 u 的寅月干
        chen_stem = G[(yin_month + 2) % 10]          # 推到辰月
        c_formula = EL[(u + 2) % 5]
        c_dragon = EL[G.index(chen_stem) // 2]
        ok &= c_formula == c_dragon
        print('  %s: C=U+2→%s  逢龙(%s辰)→%s' % (pair, c_formula, chen_stem, c_dragon))
    print('二、化气公式与逢龙即化一致:', ok)
    return ok

def section3():
    A = {'甲': 3, '乙': 8, '丙': 7, '丁': 2, '戊': 5, '己': 10, '庚': 9, '辛': 4, '壬': 1, '癸': 6}
    B = {g: i + 1 for i, g in enumerate(G)}
    pairA = sorted(''.join(sorted((a, b), key=G.index)) for a in G for b in G if A[b] - A[a] == 5)
    pairB = sorted(''.join(sorted((a, b), key=G.index)) for a in G for b in G if B[b] - B[a] == 5)
    print('三、A 生成数配对:', pairA, '| B 序数配对:', pairB)
    return pairA == sorted(['甲乙', '丙丁', '戊己', '庚辛', '壬癸']) and pairB == sorted(['甲己', '乙庚', '丙辛', '丁壬', '戊癸'])

def section4():
    # 《渊海子平（全本）》ch061 分日歌,按仓库转录;午宫原句「阳火属上旬,丁火十日九日己」只合 29 日,照录不补
    DUTY = {'子': {'壬': 10, '癸': 20}, '丑': {'癸': 9, '辛': 3, '己': 18}, '寅': {'戊': 7, '丙': 7, '甲': 16},
            '卯': {'甲': 10, '乙': 20}, '辰': {'乙': 9, '癸': 3, '戊': 18}, '巳': {'庚': 9, '丙': 16, '戊': 5},
            '午': {'丙': 10, '丁': 10, '己': 9}, '未': {'丁': 9, '乙': 3, '己': 18},
            '申': {'己': 7, '戊': 3, '壬': 3, '庚': 17}, '酉': {'庚': 10, '辛': 20},
            '戌': {'辛': 9, '丁': 3, '戊': 18}, '亥': {'戊': 7, '甲': 5, '壬': 18}}
    tot = {e: 0 for e in EL}
    for b, d in DUTY.items():
        for g, n in d.items():
            tot[EL[G.index(g) // 2]] += n
    print('四、渊海分日五行合计:', tot, '总', sum(tot.values()))
    return tot == {'木': 63, '火': 55, '土': 110, '金': 68, '水': 63}

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
