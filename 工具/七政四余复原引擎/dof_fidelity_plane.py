#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DoF × 机器保真度 二维平面 dof_fidelity_plane (2026-08-11, Claude-A)
====================================================================
七七续待办②(反向研究线最后一条)。此前"机器保真度"只是**定性阶梯**
(恒等/推步 > 保序直读 > 量化 > 多对一scramble > 无输入照抄),
本轮把它**变成可测量**,与 DoF 一起构成二维平面。

★保真度的操作化(联合保真 joint retention):
   给定系统消耗的天文输入空间(每个被消耗轴取 12 个相位 ⇒ 理论态数 = 12^DoF),
   实测它**实际能区分出多少个互异签名**:
        retention = 互异签名数 / min(N_sample, 12^DoF)
   = 1.0  ⇒ 输入空间被完全保留(单射·保序直读/推步)
   < 1.0  ⇒ 机器把多个输入态压成同一输出(量化/做差/scramble)

★为什么必须用【联合】而不是【逐轴】:
   六壬把两个太阳量做**差**,**逐轴看每轴都保真(各12种)**,
   但**联合只剩 12 种而非 144 种** —— 损失只在联合层显形。
   逐轴保真度会把这种算子层的坍缩**完全漏掉**。(本文件即为此设计。)

★守 §2#1:只产结构/信息量统计,非命运解读。
"""
import math, os, random, sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE, ASTRO_KEYS, SYSTEMS, sensitivity

PHASES = [i * 30.0 for i in range(12)]      # 每轴 12 个相位
N_SAMPLE = 20000


def joint_retention(fn, seed=0):
    """联合保真度 + 逐轴保真度。返回 (dof, retention, per_axis, distinct, cap)。"""
    used = [k for k in ASTRO_KEYS if k in sensitivity(fn)]
    dof = len(used)
    if dof == 0:
        return 0, float('nan'), float('nan'), 0, 0
    theo = 12 ** dof
    # ── 联合:全枚举(小空间)或随机抽样(大空间)──
    if theo <= N_SAMPLE:
        seen = set()
        for combo in product(PHASES, repeat=dof):
            v = dict(BASE)
            for k, val in zip(used, combo):
                v[k] = val
            seen.add(fn(v))
        cap = theo
        sample_limited = False
    else:
        rng = random.Random(seed); seen = set()
        for _ in range(N_SAMPLE):
            v = dict(BASE)
            for k in used:
                v[k] = rng.choice(PHASES)
            seen.add(fn(v))
        cap = N_SAMPLE
        sample_limited = True
    retention = len(seen) / cap
    # ── 逐轴:只扰一轴,其余固定 ──
    per = []
    for k in used:
        s = set()
        for val in PHASES:
            v = dict(BASE); v[k] = val
            s.add(fn(v))
        per.append(len(s) / 12.0)
    per_axis = sum(per) / len(per)
    return dof, retention, per_axis, len(seen), cap, sample_limited


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 84)
    print('DoF × 机器保真度 二维平面 —— 把定性阶梯变成可测量(七七续待办②)')
    print('=' * 84)
    print('  保真度 = 互异签名数 / min(N, 12^DoF)  ;  1.0=单射(无损)  <1.0=机器压缩')
    print()
    print('  %-16s %4s %10s %12s %22s' % ('系统', 'DoF', '逐轴保真', '★联合保真', '互异/理论(或抽样)'))
    print('  ' + '-' * 72)
    rows = []
    for name, fn in SYSTEMS:
        r = joint_retention(fn)
        if r[0] == 0:
            print('  %-16s %4d %10s %12s %22s' % (name, 0, '—', '—', '(无天文输入)'))
            rows.append((name, 0, float('nan'), float('nan'), False))
            continue
        dof, ret, per, dis, cap, lim = r
        print('  %-16s %4d %10.3f %12.3f %14d /%6d%s'
              % (name, dof, per, ret, dis, cap, ' (抽样)' if lim else ''))
        rows.append((name, dof, per, ret, lim))

    print()
    print('=' * 84)
    print('  ★读图要点')
    print('=' * 84)
    print("""  ① **逐轴保真 ≠ 联合保真**:六壬逐轴 1.000(每轴12种全保)但联合只有
     12/144 = 0.083 —— 因为它把两个太阳量**做差**,一维信息在算子层被吃掉。
     这正是分歧清单 D2(六壬做差 / 子平做并列)的**定量版**:
     同样吃 2 个自由度,子平留下 144 态,六壬只留 12 态。
  ② **压缩沿两根轴发生**:向左(丢自由度)与向下(机器压缩)是**两件独立的事**;
     单看 DoF 会把"吃得多但压得狠"的系统误判成信息丰富。
  ③ 高 DoF 系统为**抽样下界**(理论态数 > 抽样数),其真实保真度只会更高或相当。""")

    # ── 落一张 SVG(二维散点) ──
    W, H = 760, 470; L, Bm, R, T = 90, 70, 40, 60
    pw, ph = W - L - R, H - T - Bm
    pts = [(n, d, r) for (n, d, p, r, l) in rows if r == r]
    xs = [d for _, d, _ in pts]
    xmax = max(xs) if xs else 1
    def X(d): return L + pw * (d / (xmax + 0.6))
    def Y(r): return T + ph * (1 - r)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
           'font-family="system-ui,\'Microsoft YaHei\',sans-serif">' % (W, H, W, H)]
    svg.append('<text x="26" y="26" font-size="15" font-weight="600" fill="#2C2C2A">'
               'DoF × 机器保真度 —— 压缩沿两根轴发生</text>')
    svg.append('<text x="26" y="45" font-size="11" fill="#5F5E5A">'
               '横轴=消耗的天文自由度;纵轴=联合保真度(互异签名 / 输入态数)。1.0=单射无损。</text>')
    svg.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#FAFAF7" stroke="#C9C7BE"/>'
               % (L, T, pw, ph))
    for r_ in [0, 0.25, 0.5, 0.75, 1.0]:
        y = Y(r_)
        svg.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#E3E1D8"/>' % (L, y, L + pw, y))
        svg.append('<text x="%d" y="%.1f" font-size="10" fill="#8A8880" text-anchor="end">%.2f</text>'
                   % (L - 8, y + 3, r_))
    for d in range(0, xmax + 1, 2):
        x = X(d)
        svg.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#E3E1D8"/>' % (x, T, x, T + ph))
        svg.append('<text x="%.1f" y="%d" font-size="10" fill="#8A8880" text-anchor="middle">%d</text>'
                   % (x, T + ph + 16, d))
    svg.append('<text x="%.1f" y="%d" font-size="11" fill="#5F5E5A" text-anchor="middle">'
               '天文自由度 DoF →</text>' % (L + pw / 2, H - 24))
    svg.append('<text x="20" y="%.1f" font-size="11" fill="#5F5E5A" '
               'transform="rotate(-90 20 %.1f)" text-anchor="middle">联合保真度 →</text>'
               % (T + ph / 2, T + ph / 2))
    for n, d, r_ in pts:
        x, y = X(d), Y(r_)
        col = '#0F6E56' if r_ >= 0.9 else ('#854F0B' if r_ >= 0.3 else '#993C1D')
        svg.append('<circle cx="%.1f" cy="%.1f" r="6" fill="%s" fill-opacity="0.85"/>' % (x, y, col))
        svg.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="#3A3A36">%s</text>'
                   % (x + 10, y + 4, n))
    svg.append('<text x="%d" y="%d" font-size="10.5" fill="#993C1D">'
               '★六壬:逐轴全保真,联合只剩 0.083 —— 做差算子在联合层吃掉一维</text>'
               % (L + 10, T + ph - 12))
    svg.append('</svg>')
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))), '短文', 'DoF×机器保真度_二维平面.svg')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(svg))
    print('\n  SVG 已写:%s' % out)


if __name__ == '__main__':
    main()
