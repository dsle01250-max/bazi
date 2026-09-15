# -*- coding: utf-8 -*-
"""BPHS 其他 Nakshatra Dasha 簇(源对话 R52)机械核对  作者 Claude-A 2026-09-15(二〇三续)
仓库 BPHS 英译只到 45 章、无大运专章,以下各表数值取自源对话 R52 转述,本件只核其内部算术,不作原典见证。
一、各方案年数合计、Ashtottari 两条等差交错、四套方案的一次式生成器
二、R52 §七「Vimshottari 排序后含 16–20 五个连续整数(120=30+90)」的零假设频率:
    9 个整数(不计次序)合计 120,取值 [5,21] 与 [1,30] 两种范围,均匀计数下「含五个连续整数」的比例
三、子期递归:比例式 d_i·d_j/T 与 al-Biruni《Tafhim》§395 Firdaria「各期年数在七星间均分」两种切法都闭合
"""
import sys
from fractions import Fraction

TAB = {  # R52 转述
    'Vimshottari': ([6, 10, 7, 18, 16, 19, 17, 7, 20], 120),
    'Ashtottari': ([6, 15, 8, 17, 10, 19, 12, 21], 108),
    'Shodashottari': ([11, 12, 13, 14, 15, 16, 17, 18], 116),
    'Dwadashottari': ([7, 9, 11, 13, 15, 17, 19, 21], 112),
    'Panchottari': ([12, 13, 14, 15, 16, 17, 18], 105),
    'Shatabdika': ([5, 5, 10, 10, 20, 20, 30], 100),
    'Chaturashiti-sama': ([12] * 7, 84),
    'Dwisaptati-sama': ([9] * 8, 72),
    'Shat-trimshat-sama': ([1, 2, 3, 4, 5, 6, 7, 8], 36),
}

def affine(seq):
    return len(set(b - a for a, b in zip(seq, seq[1:]))) == 1

def section1():
    sums_ok = {k: sum(v) == T for k, (v, T) in TAB.items()}
    a = TAB['Ashtottari'][0]
    inter = affine(a[0::2]) and affine(a[1::2]) and a[0::2] == [6, 8, 10, 12] and a[1::2] == [15, 17, 19, 21]
    lin = {k: affine(TAB[k][0]) for k in ('Shodashottari', 'Dwadashottari', 'Panchottari', 'Shat-trimshat-sama', 'Vimshottari')}
    v = sorted(TAB['Vimshottari'][0])
    split = (sum(v[:4]), sum(v[4:]), v[4:] == list(range(16, 21)))
    print('一、合计闭合:', all(sums_ok.values()), '| Ashtottari 两等差交错:', inter, '| 一次式:', lin, '| Vimshottari 排序分段:', split)
    return all(sums_ok.values()) and inter and lin == {'Shodashottari': True, 'Dwadashottari': True, 'Panchottari': True,
                                                     'Shat-trimshat-sama': True, 'Vimshottari': False} and split == (30, 90, True)

def parts(n, k, lo, hi):
    if k == 0:
        if n == 0:
            yield ()
        return
    for x in range(lo, hi + 1):
        if x * k > n:
            break
        if n - x > hi * (k - 1):
            continue
        for rest in parts(n - x, k - 1, x, hi):
            yield (x,) + rest

def has_run5(s):
    u = sorted(set(s)); best = cur = 1
    for p, q in zip(u, u[1:]):
        cur = cur + 1 if q == p + 1 else 1
        best = max(best, cur)
    return best >= 5

def section2():
    out = {}
    for lo, hi in ((5, 21), (1, 30)):
        tot = hit = 0
        for p in parts(120, 9, lo, hi):
            tot += 1; hit += has_run5(p)
        out[(lo, hi)] = (tot, hit)
        print('二、取值[%d,%d]:9 数合计120 的多重集 %d 个,含五连整数 %d 个,比例 %.4f' % (lo, hi, tot, hit, hit / tot))
    assert has_run5(TAB['Vimshottari'][0]) and not has_run5([6, 10, 7, 18, 16, 19, 17, 7, 8, 12][:9])
    return out[(5, 21)] == (44595, 803) and out[(1, 30)] == (1778161, 7324)

def section3():
    ok = True
    for name in ('Vimshottari', 'Ashtottari'):
        d, T = TAB[name]
        prop = all(sum(Fraction(di * dj, T) for dj in d) == di for di in d)
        equal = all(sum(Fraction(di, len(d)) for _ in d) == di for di in d)
        print('三、%s:比例切 d_i·d_j/T 闭合=%s;均分切 d_i/n 闭合=%s' % (name, prop, equal))
        ok &= prop and equal
    return ok

if __name__ == '__main__':
    ok = [section1(), section2(), section3()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
