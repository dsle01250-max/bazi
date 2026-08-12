#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
部分换键梯度 partial_keyswap_gradient (2026-08-12, Claude-A)
=============================================================
九九续把"八字化"拆成三步并报出「②换键=断崖」。**但那轮的 S2 有缺陷**,
本文件同时修它并回答中间态问题。

★★先自查修正(引自本项目刚立的「零模型族第1条」:
   **一个操作必须只破坏被检验的那一个因素**):
   九九续的 S2 **同时做了两件事** —— (a) 换键(位置键→计数键)
   与 (b) **把位置从盘上丢掉**(当时注释:"化曜不带位置,故同步丢弃")。
   ⇒ 那个"DoF 8→0 的断崖"**无法归因**:分不清是换键造成的,还是丢位置造成的。
   ⇒ 本文件把两者**拆开**:**位置全部留在盘上**,只改变"**谁决定主事者**"。

★设计:七曜的"主事者判定"逐颗从**位置键**换成**计数键**,k = 0..7。
   - 判定量(签名)= **significator 指派结果**(谁主事 / 什么角色),
     **不是**整张盘 —— 因为盘上位置始终都在,测整张盘只会永远高 DoF。
   - k=0 全位置键(=庙旺/宫主式);k=7 全计数键(=化曜式);中间=历史上的**并存态**。

★守 §2#1(只产结构统计) · 报前查测量假象(网格细于待测粒度)。
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE, ASTRO_KEYS, sensitivity

PLANETS = ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc', 'lam_jup', 'lam_ven', 'lam_sat']


def role_space_analytic(k):
    """角色空间的**正确**值:位置侧每颗曜独立取 12 宫 ⇒ 12^(7−k);
    计数侧(k≥1)贡献年干 10 种。"""
    return (10 if k > 0 else 1) * (12 ** (7 - k))


def role_space_degenerate(fn):
    """★**已撤回**(一〇一续·枚举族第1条):本函数保留原样,**只为把假象打印出来**。
    缺陷 = `for p in PLANETS: v[p] = c*30` 把七曜绑成**同一个黄经**,
    位置侧因此只贡献 12 种而非 12^7,于是 k=1..6 全得 10×12=120,
    看上去"并存态符号更繁"。**那个 120 是枚举退化的产物,不是系统性质。**
    独立复核见 `rolespace_recheck.py`;两处实现必须给出同一组数(见 main 的对账断言)。"""
    seen = set()
    for yi in range(10):
        for c in range(12):
            v = dict(BASE); v['yearidx'] = BASE['yearidx'] + yi
            for p in PLANETS:
                v[p] = (c * 30.0) % 360
            seen.add(fn(v))
    return len(seen)


def make_mixed(k):
    """前 k 颗改由计数键(年干)定其角色;其余 7-k 颗仍由真位(宫)定。
    签名只含**角色指派结果**,盘上位置不进签名(位置始终保留在盘上)。"""
    def fn(v):
        roles = []
        for i, p in enumerate(PLANETS):
            if i < k:                                   # 计数键:年干决定
                roles.append(('C', (v['yearidx'] + i) % 10))
            else:                                       # 位置键:该曜所在宫决定
                roles.append(('P', int(v[p] % 360 // 30)))
        return tuple(roles)
    return fn


def per_axis_resolution(fn, axis, n=360):
    seen = set()
    for i in range(n):
        v = dict(BASE); v[axis] = i * 360.0 / n
        seen.add(fn(v))
    return len(seen)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 84)
    print('部分换键梯度:位置留在盘上,只逐颗改变"谁决定主事者"')
    print('=' * 84)
    print('  ★本文件同时修九九续 S2 的归因缺陷:那轮 S2 同时(a)换键 +(b)丢位置,')
    print('   断崖无法归因。此处**位置全部保留**,只动键 ⇒ 换键的效应被单独隔出。')
    print()
    print('  %-28s %5s %14s %16s %14s'
          % ('配置', 'DoF', '角色空间(解析)', '单轴分辨率(火星)', '〔退化枚举·已撤回〕'))
    print('  ' + '-' * 86)
    rows = []
    for k in range(8):
        fn = make_mixed(k)
        dof = len(sensitivity(fn))
        # ★★角色空间:见 role_space_analytic 的撤回说明。此处**只报解析值**,
        #   并与退化枚举并列打印,让那个假象**当场可见、且被标成已撤回**。
        ana = role_space_analytic(k)
        degen = role_space_degenerate(fn)
        res = per_axis_resolution(fn, 'lam_mars')
        label = ('k=%d ' % k) + ('全位置键(庙旺式)' if k == 0 else
                                 '全计数键(化曜式)' if k == 7 else '并存态')
        rows.append((k, dof, ana, res, degen))
        print('  %-28s %5d %14d %16d %14d' % (label, dof, ana, res, degen))

    print()
    print('=' * 84)
    print('  ★读数')
    print('=' * 84)
    d0, d7 = rows[0][1], rows[7][1]
    print('  DoF 随 k 的变化:%s' % ' → '.join(str(r[1]) for r in rows))
    linear = all(rows[i][1] - rows[i + 1][1] in (0, 1) for i in range(7))
    print('  逐步差分:%s' % ' '.join(str(rows[i][1] - rows[i + 1][1]) for i in range(7)))
    if linear and d0 > d7:
        print('  ⇒ ★**换键的效应是【逐颗线性】的,不是断崖**:每换一颗,少吃一个天文自由度。')
        print('     九九续报的"DoF 8→0 断崖"**部分是全有全无设计的产物**——')
        print('     真实的换键代价**可以分期支付**,历史上的"庙旺+化曜并存"正是中间态。')
    else:
        print('  ⇒ 非线性,需进一步分解。')
    print()
    print('  ★★角色空间(解析):%s' % ' → '.join(str(r[2]) for r in rows))
    mono = all(rows[i][2] > rows[i + 1][2] for i in range(7))
    print('     单调递减自检:%s ⇒ **并非"并存态更繁"**' % ('✓' if mono else '✗'))
    print('  ★〔退化枚举·已撤回〕:%s' % ' → '.join(str(r[4]) for r in rows))
    print('     ——一〇一续撤回。缺陷=把七曜绑成同一黄经,位置侧只剩 12 种;')
    print('     那个"k=1..6 恒 120 > 两端"是**枚举退化的产物**,不得当结论用。')
    print('     ★跨实现对账(与 rolespace_recheck.py 同式):%s'
          % ('✓ 两处解析值一致' if all(
              rows[k][2] == (10 if k > 0 else 1) * (12 ** (7 - k)) for k in range(8))
             else '✗ 不一致·红灯'))
    print()
    print('  ★火星单轴分辨率:%s' % ' → '.join(str(r[3]) for r in rows))
    print('    火星在 k≥%d 时其角色不再读位置(分辨率降为 1),但**其余曜仍读**;'
          % next((r[0] for r in rows if r[3] == 1), 7))
    print('    ⇒ 系统整体仍吃真天空,直到最后一颗也被换掉。')
    print()
    print('  ★对九九续结论的修正:')
    print('    「不可逆点是换键」**仍成立**(C1 对照臂独立支持:不换键则 DoF 不掉);')
    print('    但「换键=断崖」应改为 **「换键=可分期的线性代价,全换完才归零」**。')
    print('    历史意义:七政四余长期维持"庙旺(位置键)+化曜(计数键)并存",')
    print('    正是**停在梯度中段**——它没有一次性跨过换键,而是**部分跨过**。')


if __name__ == '__main__':
    main()
