# -*- coding: utf-8 -*-
"""五运六气簇(源对话 R28–R32)机械核对  作者 Claude-A 2026-09-15(一九九续)
一、六十年中 天符/岁会/同天符/同岁会/太乙天符 与 五种气运关系(δ=U−S)的计数,及单一运内部是否均匀
二、司天 q=(b+1) mod 6(标序编号)与《天元纪大论》「子午之岁上见少阴……」对表;在泉=司天+3
三、标序→主气序:在「两火相邻、合并后为木火土金水、少阴先于少阳」约束下,距标序逆序数最小的排列是否唯一
四、中气三对在「开阖枢」坐标下是否为固定一格错位,在「太少等级」坐标下是什么
五、六气(阴阳,等级)与 b mod 6:是分块坐标还是 CRT 坐标
"""
import sys, itertools
G = '甲乙丙丁戊己庚辛壬癸'; Z = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']; E = {e: i for i, e in enumerate(EL)}
YUN = lambda g: EL[(G.index(g) % 5 + 2) % 5]                      # 甲己土 乙庚金 丙辛水 丁壬木 戊癸火
BIAO = ['厥阴', '少阴', '太阴', '少阳', '阳明', '太阳']              # 标序编号 0..5
BEN = {'厥阴': '木', '少阴': '火', '太阴': '土', '少阳': '火', '阳明': '金', '太阳': '水'}
TIANYUAN = {'子': '少阴', '午': '少阴', '丑': '太阴', '未': '太阴', '寅': '少阳', '申': '少阳',
            '卯': '阳明', '酉': '阳明', '辰': '太阳', '戌': '太阳', '巳': '厥阴', '亥': '厥阴'}   # 天元纪 ch 行673
sitian = lambda b: BIAO[(Z.index(b) + 1) % 6]
zaiquan = lambda b: BIAO[(BIAO.index(sitian(b)) + 3) % 6]
ZHENGWEI = {'子': '水', '卯': '木', '午': '火', '酉': '金', '辰': '土', '戌': '土', '丑': '土', '未': '土'}
assert YUN('甲') == '土' and YUN('戊') == '火' and sitian('子') == '少阴' and zaiquan('子') == '阳明'

def years():
    return [(G[n % 10], Z[n % 12]) for n in range(60)]

def section1():
    c = dict(天符=0, 岁会=0, 同天符=0, 同岁会=0, 太乙=0)
    d = [0] * 5; per_yun = {}
    for g, b in years():
        U, S, I = YUN(g), BEN[sitian(b)], BEN[zaiquan(b)]
        yang = G.index(g) % 2 == 0
        tf = U == S; sh = ZHENGWEI.get(b) == U
        c['天符'] += tf; c['岁会'] += sh; c['太乙'] += tf and sh
        if U == I: c['同天符' if yang else '同岁会'] += 1
        k = (E[U] - E[S]) % 5; d[k] += 1
        per_yun.setdefault(U, [0] * 5)[k] += 1
    print('一、', c, '| δ=0..4 各:', d, '| 土运内部 δ 分布:', per_yun['土'])
    return c == dict(天符=12, 岁会=8, 同天符=6, 同岁会=6, 太乙=4) and d == [12] * 5 and per_yun['土'] != [2] * 5

def section2():
    ok = all(sitian(b) == TIANYUAN[b] for b in Z)
    pairs = {sitian(b) + '→' + zaiquan(b) for b in Z}
    print('二、司天公式与天元纪逐支一致:', ok, '| 司天→在泉:', sorted(pairs))
    return ok and pairs == {'少阴→阳明', '太阴→太阳', '少阳→厥阴', '阳明→少阴', '太阳→太阴', '厥阴→少阳'}

def section3():
    sols = []
    for p in itertools.permutations(BIAO[1:]):
        seq = ['厥阴'] + list(p)
        els = [BEN[x] for x in seq]
        i1, i2 = seq.index('少阴'), seq.index('少阳')
        if abs(i1 - i2) != 1 or i1 > i2:
            continue
        merged = [e for j, e in enumerate(els) if not (e == '火' and j > 0 and els[j - 1] == '火')]
        if merged != ['木', '火', '土', '金', '水']:
            continue
        inv = sum(1 for a, b2 in itertools.combinations(seq, 2) if BIAO.index(a) > BIAO.index(b2))
        sols.append((inv, seq))
    sols.sort()
    print('三、满足约束的排列(逆序数):', [(i, ''.join(s)) for i, s in sols])
    return len(sols) >= 1 and sols[0][1] == ['厥阴', '少阴', '少阳', '太阴', '阳明', '太阳'] and (len(sols) == 1 or sols[1][0] > sols[0][0])

def section4():
    ZHONG = {'太阳': '少阴', '阳明': '太阴', '少阳': '厥阴'}
    KHS = {'太阳': 0, '阳明': 1, '少阳': 2, '太阴': 0, '厥阴': 1, '少阴': 2}      # 开0 阖1 枢2(阴阳离合论)
    RANK = {'少阳': 1, '阳明': 2, '太阳': 3, '厥阴': 1, '少阴': 2, '太阴': 3}      # 一二三阳/阴
    off = {(KHS[y] - KHS[a]) % 3 for a, y in ZHONG.items()}
    rank_map = sorted((RANK[a], RANK[y]) for a, y in ZHONG.items())
    idx = sorted((BIAO.index(a), BIAO.index(y)) for a, y in ZHONG.items())
    print('四、开阖枢坐标下阴−阳偏移:', off, '| 太少等级坐标(阳级,阴级):', rank_map, '| 标序编号:', idx)
    return off == {2} and rank_map == [(1, 1), (2, 3), (3, 2)]

def section5():
    grade = {'少阳': 1, '阳明': 2, '太阳': 3, '厥阴': 1, '少阴': 2, '太阴': 3}
    yinyang = lambda q: '阳' if q in ('少阳', '阳明', '太阳') else '阴'
    rows = [(r, yinyang(sitian(Z[r])), grade[sitian(Z[r])]) for r in range(6)]
    block = all(yinyang(sitian(Z[r])) == ('阳' if r in (2, 3, 4) else '阴') for r in range(6))
    parity_equal = all((yinyang(sitian(Z[r])) == '阳') == (r % 2 == 0) for r in range(6))
    print('五、b mod 6 → (阴阳,等级):', rows, '| 阴阳为连续分块:', block, '| 阴阳等于 b 奇偶:', parity_equal)
    return block and not parity_equal

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
