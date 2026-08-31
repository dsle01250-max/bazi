#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
天文侧 vs 计数侧 信息预算 astro_vs_counter_budget (2026-08-11, Claude-A)
========================================================================
把七七续提出的 **"压缩不是均匀丢弃,而是【丢天文、补计数】"**(当时=B级结构观察)
做成**可实测量**,以验证/证伪"符号复杂度与天文自由度反向补偿"。

★方法(复用 dof_compression_ladder 的扰动框架,不新造判据):
  对每个系统的签名函数 f(状态向量):
    H_astro   = **只扰动天文分量**(太阳黄经/时角/月相/月黄经/五星/交点),
                计数器(daycount/yearidx)**保持固定** ⇒ 得到的互异签名数取 log2
    H_counter = **只扰动计数器**(daycount/yearidx),
                天文分量**保持固定** ⇒ 互异签名数取 log2
  两者都在**同一枚举网格**上算,故可直接比较。

★可证伪判据(开跑前钉死):
  "反向补偿"成立 ⇔ H_counter 与 DoF **负相关**(DoF 低的系统靠计数器补信息)。
  若 H_counter 与 DoF 无关或正相关 ⇒ 该主张**证伪**,七七续第③条须降级/撤回。

★守 §2#1:只产信息量统计,非命运解读。
"""
import math, sys, os
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE, ASTRO_KEYS, SYSTEMS, sensitivity

# 枚举网格:天文分量取 12 个相位点(覆盖整圈),计数器取 60/9 的完整周期
ASTRO_STEPS = [i * 30.0 for i in range(12)]
DAY_STEPS = list(range(60))          # 日计数完整 60 周期
YEAR_STEPS = list(range(60))         # 年计数完整 60 周期


def distinct_astro(fn, n_axes=3):
    """只扰动天文分量(计数器固定),数互异签名。
    为控制组合爆炸,对天文键做**逐轴扫描的联合**:每次扫一轴的 12 个相位,
    并把各轴结果做笛卡尔积的**上界估计**改为**实际联合枚举前 n_axes 个被消耗的轴**。"""
    used = [k for k in ASTRO_KEYS if k in sensitivity(fn)]
    if not used:
        return 1, used
    axes = used[:n_axes]                      # 联合枚举的轴(其余轴逐一扫描并入)
    seen = set()
    for combo in product(ASTRO_STEPS, repeat=len(axes)):
        v = dict(BASE)
        for k, val in zip(axes, combo):
            v[k] = val
        seen.add(fn(v))
    for k in used[len(axes):]:                # 其余被消耗的轴:单轴扫描并入
        for val in ASTRO_STEPS:
            v = dict(BASE); v[k] = val
            seen.add(fn(v))
    return len(seen), used


def distinct_counter(fn):
    """只扰动计数器(天文分量固定),数互异签名。"""
    seen = set()
    for d in DAY_STEPS:
        for y in YEAR_STEPS:
            v = dict(BASE); v['daycount'] = BASE['daycount'] + d; v['yearidx'] = BASE['yearidx'] + y
            seen.add(fn(v))
    return len(seen)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 80)
    print('天文侧 vs 计数侧 信息预算 —— 检验"丢天文·补计数"(七七续③,原判B级)')
    print('=' * 80)
    print('判据(开跑前钉死):反向补偿成立 ⇔ H_counter 与 DoF 负相关;')
    print('                无关或正相关 ⇒ 主张证伪,七七续③须降级/撤回。')
    print()
    print('  %-16s %5s %10s %12s %10s' % ('系统', 'DoF', 'H_astro', 'H_counter', '计数占比'))
    print('  ' + '-' * 62)
    rows = []
    for name, fn in SYSTEMS:
        dof = len(sensitivity(fn))
        na, used = distinct_astro(fn)
        nc = distinct_counter(fn)
        Ha, Hc = math.log2(na), math.log2(nc)
        share = Hc / (Ha + Hc) if (Ha + Hc) > 0 else float('nan')
        rows.append((name, dof, Ha, Hc, share))
        print('  %-16s %5d %10.2f %12.2f %9.1f%%'
              % (name, dof, Ha, Hc, 100 * share if share == share else float('nan')))

    # ── 判据检验:DoF 与 H_counter 的相关 ──
    xs = [r[1] for r in rows]; ys = [r[3] for r in rows]
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    sxx = sum((a - mx) ** 2 for a in xs); syy = sum((b - my) ** 2 for b in ys)
    r = sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else float('nan')
    # ★必带 p(项目实验SOP):初版判据只写 r<-0.3 而**未要求显著性**,
    #   会把 n=9 的非显著相关报成"支持"。已补 t 检验 + 置换检验双路。
    df = n - 2
    t = r * math.sqrt(df / (1 - r * r)) if abs(r) < 1 else float('inf')
    # 置换检验(不依赖正态假设,且与手写 t 分布互为对账)
    import random
    random.seed(0); perm = 0; N = 20000
    for _ in range(N):
        sh = ys[:]; random.shuffle(sh)
        s2 = sum((a - mx) * (b - my) for a, b in zip(xs, sh))
        r2 = s2 / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else 0.0
        if r2 <= r:
            perm += 1
    p_perm = perm / N          # 单尾:H1 为负相关
    print()
    print('=' * 80)
    print('  ★判据检验:corr(DoF, H_counter) = %.3f  (n=%d, df=%d, t=%.2f)' % (r, n, df, t))
    print('  置换检验(单尾·负相关方向, %d 次): p = %.3f' % (N, p_perm))
    SIG = 0.05
    if r == r and r < -0.3 and p_perm < SIG:
        print('  ⇒ **负相关且显著**:反向补偿**得到支持**。')
    elif r == r and r < -0.3:
        print('  ⇒ ★**方向对但未达显著(p=%.3f ≥ %.2f)** ⇒ 判 **未测出**,' % (p_perm, SIG))
        print('     **不得**报成"得到支持";七七续③维持 B 级或降为"未测出"。')
        print('     〔初版判据只要 r<-0.3 而不要 p —— 这条判据本身写错了,已当面记录。〕')
    elif r == r and abs(r) <= 0.3:
        print('  ⇒ **无相关**:反向补偿**未获支持** ⇒ 七七续③降级为"未测出"。')
    else:
        print('  ⇒ **正相关**:与主张方向相反 ⇒ 七七续③**证伪**,须撤回。')
    print('=' * 80)
    print()
    print('  〔诚实注〕H_astro 为**联合枚举前3轴 + 其余轴单轴扫描**的下界估计:')
    print('   高 DoF 系统(七政/Jyotiṣa)的真实 H_astro 只会**更高**,')
    print('   即本表**低估**了高 DoF 侧的天文信息量 ⇒ 若结论为负相关,该低估**只会削弱**')
    print('   而非制造该结论(方向保守),故不影响判据方向。')


if __name__ == '__main__':
    main()
