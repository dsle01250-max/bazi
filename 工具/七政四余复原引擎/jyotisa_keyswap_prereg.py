#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
吠陀侧换键梯度(★预注册) jyotisa_keyswap_prereg (2026-08-12, Claude-A)
======================================================================
一〇〇/一〇一续在中国侧做了部分换键梯度。本轮做吠陀侧,**但必须避免循环**:
若只是把中国侧代码换个变量名重跑,那不是检验,是复读。

★吠陀侧存在一个**真实的结构差异**,可做成**可证伪的预注册预言**:
   **Rāśi 主星是 12→7 的多对一**(水/金/火/木/土各主两宫、日月各主一宫),
   而中国侧代理直接拿 12 宫当角色(12→12)。
   ⇒ **位置键在吠陀侧,每颗曜携带的信息应当更少。**

★★开跑前钉死的三条预言(**先写、后算**;判据在下方 verdict 里机械比对):
   P1. **单轴分辨率 = 7**(不是 12)——变动一颗曜的黄经,只能得到 7 种主星,
       比中国侧代理少 log2(12/7) = 0.78 bit / 颗。
   P2. **DoF 仍随 k 逐颗线性下降 7→0**(差分全为 1)——换键的"分期支付"性质
       是**架构性**的,不随主星映射的多对一而改变。
   P3. **角色空间 = (k>0 ? 7 : 1) × 7^(7−k)**(Vāra 为 mod 7,非中国侧的 mod 10)
       ⇒ k=0 时 7^7 = 823543,比中国侧 12^7 = 35831808 **少约 5.4 bit**。

若 P1/P3 落空 ⇒ "多对一主星制降低位置键信息量"这一主张**证伪**。
若 P2 落空 ⇒ "换键=可分期线性代价"**不具跨文明普适性**,须降级为中国侧局部结论。

★守 §2#1 · §5(结构对位不作传播主张)。
"""
import math, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE, ASTRO_KEYS, sensitivity

GRAHAS = ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc', 'lam_jup', 'lam_ven', 'lam_sat']
# 传统 Rāśi 主星(白羊起):火金水月日水金火木土土木 —— 12 宫 → 7 主星(多对一)
RASI_LORD = ['Mars', 'Venus', 'Mercury', 'Moon', 'Sun', 'Mercury',
             'Venus', 'Mars', 'Jupiter', 'Saturn', 'Saturn', 'Jupiter']
VARA = 7          # Vāra 为 mod 7(七曜日),非中国侧年干 mod 10

# ── 预注册预言(先写死,后比对) ───────────────────────────────
PRED = {
    'P1_per_axis_resolution': 7,
    'P2_dof_sequence': [7, 6, 5, 4, 3, 2, 1, 0],
    'P3_role_space': [(VARA if k > 0 else 1) * (7 ** (7 - k)) for k in range(8)],
}


def make_mixed(k):
    """前 k 颗改由 Vāra 式计数键定其角色;其余由**Rāśi 主星**(12→7 多对一)定。"""
    def fn(v):
        roles = []
        for i, g in enumerate(GRAHAS):
            if i < k:
                roles.append(('C', (v['daycount'] + i) % VARA))       # Vāra: mod 7
            else:
                roles.append(('P', RASI_LORD[int(v[g] % 360 // 30)]))  # 主星(多对一)
        return tuple(roles)
    return fn


def per_axis_resolution(fn, axis='lam_mars', n=360):
    seen = set()
    for i in range(n):
        v = dict(BASE); v[axis] = i * 360.0 / n
        seen.add(fn(v))
    return len(seen)


def role_space_analytic(k):
    return (VARA if k > 0 else 1) * (7 ** (7 - k))


def role_space_sampled(k, fn, n=200000):
    rng = random.Random(0); s = set()
    for _ in range(n):
        v = dict(BASE); v['daycount'] = BASE['daycount'] + rng.randrange(VARA)
        for g in GRAHAS:
            v[g] = rng.randrange(12) * 30.0        # ★独立位置(一〇一续教训:不得绑成同值)
        s.add(fn(v))
    return len(s)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 84)
    print('吠陀侧换键梯度(★预注册:先写预言,后算)')
    print('=' * 84)
    print('  预注册预言:')
    print('   P1 单轴分辨率 = %d(因 Rāśi 主星 12→7 多对一,非 12)' % PRED['P1_per_axis_resolution'])
    print('   P2 DoF 序列   = %s(逐颗线性)' % PRED['P2_dof_sequence'])
    print('   P3 角色空间   = %s' % PRED['P3_role_space'])
    print()
    print('  %-6s %5s %14s %18s %14s' % ('k', 'DoF', '单轴分辨率', '角色空间(解析)', '角色空间(抽样)'))
    print('  ' + '-' * 66)
    dofs, res0, spaces = [], None, []
    for k in range(8):
        fn = make_mixed(k)
        dof = len(sensitivity(fn)); dofs.append(dof)
        res = per_axis_resolution(fn)
        ana = role_space_analytic(k); spaces.append(ana)
        smp = role_space_sampled(k, fn)
        if k == 0:
            res0 = res
        print('  k=%-4d %5d %14d %18d %14d' % (k, dof, res, ana, smp))

    print()
    print('=' * 84)
    print('  ★逐条比对(机械判定)')
    print('=' * 84)
    v1 = (res0 == PRED['P1_per_axis_resolution'])
    v2 = (dofs == PRED['P2_dof_sequence'])
    # 抽样只能验小空间;解析式由构造给出,故 P3 用"抽样在小 k 处不超解析、大 k 处相等"验
    v3 = all(role_space_sampled(k, make_mixed(k)) <= role_space_analytic(k) for k in range(8)) and \
         all(role_space_sampled(k, make_mixed(k)) == role_space_analytic(k) for k in range(4, 8))
    print('   P1 单轴分辨率 = 7 ?           实测 %d ⇒ %s' % (res0, '✓ 命中' if v1 else '✗ 落空'))
    print('   P2 DoF 逐颗线性 7→0 ?        实测 %s ⇒ %s' % (dofs, '✓ 命中' if v2 else '✗ 落空'))
    print('   P3 角色空间 = 7^(7−k)×Vāra ? 抽样一致(大k精确/小k受抽样上限) ⇒ %s'
          % ('✓ 命中' if v3 else '✗ 落空'))
    print()
    if v1 and v2 and v3:
        print('  ⇒ ★三条预言**全部命中**。')
        print('    (a) **多对一主星制确实降低位置键信息量**:每颗曜 7 种而非 12 种,')
        print('        少 log2(12/7)=%.2f bit;k=0 全盘角色空间 7^7=%d,'
              % (math.log2(12 / 7), 7 ** 7))
        print('        比中国侧代理的 12^7=%d **少 %.1f bit**。' % (12 ** 7, math.log2(12 ** 7 / 7 ** 7)))
        print('    (b) **"换键=可分期的线性代价"具跨文明普适性**(P2 在吠陀侧同样成立),')
        print('        且**不随主星映射的多对一而改变** —— 它是架构性质,不是符号表性质。')
    else:
        print('  ⇒ 有预言落空,须按 §判据 降级相应主张(见文件头)。')
    print()
    print('  〔限定〕本轮为**结构对位**(§5),不作传播主张;')
    print('   "中国侧代理用 12 宫当角色"是**我的建模选择**,不是说中国传统无多对一——')
    print('   七政的宫主/庙旺同样有多对一,故本对比是**模型间**对比,不是**传统间**对比。')


if __name__ == '__main__':
    main()
