#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
七政四余 → 八字化 分步压缩通路 qizheng_to_bazi_pathway (2026-08-12, Claude-A)
=============================================================================
前几轮(七七–九一续)测的是"**能压到哪**"(DoF 阶梯 / 消融 / 分歧清单),
**没做过压缩本身**。本轮真做:把七政四余**分步八字化**,每一步量化代价。

★关键前提:"八字化"**不是一个动作,是三个可分离的操作**
   (由分歧清单 D1/D3/D5 拆出,各自独立可施加):
     ① **量化**   真黄经 → 宫(30°)          —— 分辨率操作
     ② **换键**   位置键 K1 → 计数键 K3      —— **架构操作**(谁决定"主事者")
     ③ **归五行** 七曜身份 → 五行角色         —— 符号表操作
   分步施加 ⇒ 可定位**信息死在哪一步**,而不是笼统说"压缩有损"。

★三个量(全部复用既有框架,不新造判据):
   DoF          = 消耗的独立真天文分量数(扰动法)
   联合保真     = 互异签名 / min(N, 12^DoF)  —— 机器是否把输入空间压掉
   判别力(bit)  = log2(互异签名数) 在同一历元样本上

★守 §2#1:只产结构/信息量统计,非命运解读。
"""
import math, os, random, sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE, ASTRO_KEYS, sensitivity

PHASES = [i * 30.0 for i in range(12)]
N_SAMPLE = 20000
PLANETS = ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc', 'lam_jup', 'lam_ven', 'lam_sat']
# 七曜→五行(传统配属;戊己土=土星,壬癸水=水星…此处按曜的五行属性)
WUXING = {'lam_sun': '火', 'lam_moon': '水', 'lam_mars': '火', 'lam_merc': '水',
          'lam_jup': '木', 'lam_ven': '金', 'lam_sat': '土'}


# ── S0 原始:七政真黄经(度级) ────────────────────────────────
def s0_raw(v):
    return ('S0', tuple(int(v[k] % 360 // 1) for k in PLANETS),
            int((v['H_sun'] + v['lam_sun']) % 360 // 1))          # 命宫代理(度级)


# ── S1 +量化:真黄经 → 宫(30°) ───────────────────────────────
def s1_quantized(v):
    return ('S1', tuple(int(v[k] % 360 // 30) for k in PLANETS),
            int((v['H_sun'] + v['lam_sun']) % 360 // 30))


# ── S2 +换键:主事者不再由真位决定,改由计数器(年干)决定 ──────
#     = 化曜的形式:年干 → 指派一颗曜;真位不再进入"谁主事"的判定。
#     盘上仍保留诸曜宫位吗?历史上化曜**不带位置**,故此处同步丢弃位置。
def s2_keyswap(v):
    lord = v['yearidx'] % 10                                       # 年干计数键
    return ('S2', lord)


# ── S3 +归五行:曜身份 → 相对日干的五行角色(十神式) ───────────
#     即使保留位置,也只保留"五行角色"这一层。
def s3_wuxing(v):
    day = v['daycount'] % 10                                       # 日干计数键
    lord = v['yearidx'] % 10
    return ('S3', (lord - day) % 10)                               # 十神式相对角色


# ── 对照:只施加①②不施加③;以及只施加①③不施加② ──────────
def s12_only(v):                       # 量化+换键(=化曜形态)
    return s2_keyswap(v)
def s13_only(v):                       # 量化+归五行,但**保留位置键**
    day = v['daycount'] % 10
    return ('S13', tuple((int(v[k] % 360 // 30) - day) % 12 for k in PLANETS))


STAGES = [
    ('S0 原始(真黄经·度级)', s0_raw),
    ('S1 +量化(→宫30°)', s1_quantized),
    ('S2 +换键(位置键→年干计数键)', s2_keyswap),
    ('S3 +归五行(→十神式相对角色)', s3_wuxing),
]
CONTROLS = [
    ('C1 只①③(量化+归五行·保留位置键)', s13_only),
]


# ★2026-08-12 修两个测量假象(报之前自查抓到):
#   假象1 判别力饱和:N_SAMPLE=20000 ⇒ log2 上限 14.29;S0/S1 双双撞顶,
#          报的是**我的样本数**不是系统 ⇒ 必须显式标注饱和,不得当读数比较。
#   假象2 量化"免费":枚举网格步长 30° == 待测的量化粒度 ⇒ 格子本身已是宫级,
#          当然测不出损失 ⇒ 步骤①必须用**细网格**单独测,不能用宫级网格。
def per_axis_resolution(fn, axis='lam_mars', n=360):
    """单轴细扫(1°步长):该轴上系统能区分多少个互异输出 ⇒ 真实分辨率。"""
    seen = set()
    for i in range(n):
        v = dict(BASE); v[axis] = i * 360.0 / n
        seen.add(fn(v))
    return len(seen)


def measure(fn):
    used = [k for k in ASTRO_KEYS if k in sensitivity(fn)]
    dof = len(used)
    if dof == 0:
        return 0, float('nan'), 0.0, False
    theo = 12 ** dof
    if theo <= N_SAMPLE:
        seen = set()
        for combo in product(PHASES, repeat=dof):
            v = dict(BASE)
            for k, val in zip(used, combo):
                v[k] = val
            seen.add(fn(v))
        cap = theo
    else:
        rng = random.Random(0); seen = set()
        for _ in range(N_SAMPLE):
            v = dict(BASE)
            for k in used:
                v[k] = rng.choice(PHASES)
            seen.add(fn(v))
        cap = N_SAMPLE
        return dof, len(seen)/cap, math.log2(max(1,len(seen))), True   # ★饱和
    return dof, len(seen) / cap, math.log2(max(1, len(seen))), False


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 86)
    print('七政四余 → 八字化:分步压缩通路(每一步的代价)')
    print('=' * 86)
    print('  三个可分离操作:①量化(真黄经→宫) ②换键(位置键→计数键) ③归五行(曜→五行角色)')
    print()
    print('  %-30s %5s %12s %12s %10s' % ('阶段','DoF','联合保真','判别力(bit)','单轴分辨率'))
    print('  ' + '-' * 76)
    rows = []
    for name, fn in STAGES:
        d, r, b, sat = measure(fn)
        res = per_axis_resolution(fn)
        rows.append((name, d, r, b, sat, res))
        print('  %-30s %5d %12s %10.2f%s %10d'
              % (name, d, ('%.3f' % r) if r == r else '—', b,
                 '★饱和' if sat else '   ', res))
    print('  ' + '-' * 76)
    for name, fn in CONTROLS:
        d, r, b, sat = measure(fn)
        print('  %-30s %5d %12s %10.2f%s %10d'
              % (name, d, ('%.3f' % r) if r == r else '—', b,
                 '★饱和' if sat else '   ', per_axis_resolution(fn)))

    print()
    print('=' * 86)
    print('  ★读数')
    print('=' * 86)
    s0, s1, s2, s3 = [r for r in rows]
    print('  ★先声明两处已修的测量假象:')
    print('    (a) 判别力列标★饱和者 = 撞到抽样上限 log2(%d)=%.2f,**不得当读数比较**;'
          % (N_SAMPLE, math.log2(N_SAMPLE)))
    print('    (b) 步骤①必须看**单轴分辨率**(1°细扫),不能看宫级网格 —— 网格步长若等于')
    print('        待测量化粒度,量化会假装免费。')
    print()
    print('  ① 量化(S0→S1):DoF %d→%d(不变);**单轴分辨率 %d→%d**(每轴丢 %.2f bit)'
          % (s0[1], s1[1], s0[5], s1[5], math.log2(max(1,s0[5]))-math.log2(max(1,s1[5]))))
    print('     ⇒ **分辨率损失·可量化**:丢的是宫内度数,系统仍吃真位、仍可复原到宫级。')
    print('  ② 换键(S1→S2):DoF %d→%d;单轴分辨率 %d→%d'
          % (s1[1], s2[1], s1[5], s2[5]))
    print('     ⇒ ★**架构损失·断崖**:DoF 直接归零 —— 系统**不再吃真天空**。')
    print('        这一步不是"少了点精度",是**换了发动机**。')
    print('  ③ 归五行(S2→S3):DoF %d→%d;单轴分辨率 %d→%d'
          % (s2[1], s3[1], s2[5], s3[5]))
    print('     ⇒ **符号表操作**:在已无真位的盘上重排标签,天文上不再有代价可言。')
    print()
    print('  ★对照 C1(只做①③、**不换键**):DoF 仍为 %d ⇒ **只要不换键,系统就还吃真天空**;'
          % measure(s13_only)[0])
    print('     可见"八字化"的**不可逆点是②换键**,不是量化、也不是归五行。')
    print()
    print('  ★历史落点:**化曜正好坐在 S2**(年干→曜、不带位置)——')
    print('    这解释了七九续的历史观察:八字"想要行星"时得到的是化曜(计数键伪行星层),')
    print('    而不是融合成七政;因为跨过 S2 之后,**位置信息已经不在盘上了**。')
    print('    同理 **星平合参 = 拒绝跨 S2**:保留两套盘并置,而非把七政压过换键这一步。')


if __name__ == '__main__':
    main()
