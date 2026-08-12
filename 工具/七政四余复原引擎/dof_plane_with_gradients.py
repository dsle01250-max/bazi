#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DoF 平面 + 三条梯度 dof_plane_with_gradients (2026-08-13, Claude-A)
===================================================================
把欠了四轮的那件做掉:**中国侧 / 吠陀侧 / S0–S3 通路 三条梯度并入二维平面**。

★为什么不能直接画在原来的 y 轴(联合保真度)上:
   原平面的 y = 互异签名数 / min(N, 12^DoF),**N=20000**。
   12^4 = 20736 已超过 N ⇒ **DoF ≥ 4 的点全部撞抽样上限、一律显示 1.000**。
   三条梯度的高 DoF 端(7、8)正好全落在这个饱和区里 —— 画上去只会得到一条
   贴着 1.0 的假直线。**这是原图的已知限制,不是本轮新发现的问题**,
   故本图把 y 换成**解析状态空间 log2(种数) bit**,并把原平面保留为下panel、
   把饱和区**显式画出来**。

★上panel y 轴定义(全部**解析**,不抽样):
   中国侧:role_space_analytic(k) = (10 if k>0 else 1) × 12^(7−k)
           〔10 = 年干计数键的取值数;12 = 每颗曜的宫位数〕
   吠陀侧:role_space_analytic(k) = 7^(7−k) × (VĀRA=7 if k>0 else 1)
           〔7 = Rāśi 主星多对一后每颗曜的取值数;VĀRA=7 = 七曜日计数键〕
   通路:  S0 = 360^8(度级) · S1 = 12^8(宫级) · S2/S3 = 10(年干计数键)
           · C1 = 12^7(量化+归五行但**不换键**)
   ⇒ 三条曲线的 y 在**同一定义**(可区分状态的对数)下可比;
     绝对高度受各自符号表基数影响(中国 12 vs 吠陀 7),**看的是斜率与断点**。

★守 §2#1(只产结构统计) · 报前查测量假象(饱和/退化枚举皆已显式标注)。
"""
import math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import SYSTEMS
from dof_fidelity_plane import joint_retention
import partial_keyswap_gradient as CN
import jyotisa_keyswap_prereg as JY

# ── 通路(S0–S3 + C1):解析状态空间 ──
PATHWAY = [('S0 真黄经·度级', 8, 360 ** 8),
           ('S1 +量化(→宫)', 8, 12 ** 8),
           ('S2 +换键(位置→计数)', 0, 10),
           ('S3 +归五行', 0, 10)]
CONTROL = ('C1 只量化+归五行·不换键', 7, 12 ** 7)


def bits(n):
    return math.log2(n) if n > 0 else 0.0


def gradients():
    cn = [(7 - k, bits(CN.role_space_analytic(k))) for k in range(8)]
    jy = [(7 - k, bits(JY.role_space_analytic(k))) for k in range(8)]
    pw = [(d, bits(n)) for _, d, n in PATHWAY]
    return cn, jy, pw


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 88)
    print('DoF 平面 + 三条梯度 —— 同一张图上比较「分期换键」与「一次性换键」')
    print('=' * 88)
    cn, jy, pw = gradients()
    print('\n  %-6s %5s %14s | %5s %14s' % ('k', '中DoF', '中 log2(状态)', '吠DoF', '吠 log2(状态)'))
    for k in range(8):
        print('  k=%-4d %5d %14.2f | %5d %14.2f' % (k, cn[k][0], cn[k][1], jy[k][0], jy[k][1]))
    print('\n  通路:')
    for (nm, d, n) in PATHWAY:
        print('    %-22s DoF=%d  log2(状态)=%6.2f' % (nm, d, bits(n)))
    print('    %-22s DoF=%d  log2(状态)=%6.2f  ←对照臂' % (CONTROL[0], CONTROL[1], bits(CONTROL[2])))

    # ── 下panel 数据:原 9 系统散点 ──
    rows = []
    for name, fn in SYSTEMS:
        r = joint_retention(fn)
        if r[0] == 0:
            rows.append((name, 0, float('nan'), False))
        else:
            dof, ret, per, dis, cap, lim = r
            rows.append((name, dof, ret, lim))

    print('\n' + '=' * 88)
    print('  ★读图三句话')
    print('=' * 88)
    d_cn = [cn[i][1] - cn[i + 1][1] for i in range(7)]
    d_jy = [jy[i][1] - jy[i + 1][1] for i in range(7)]
    print("""  ① **两条梯度是斜线,通路是断崖 —— 而两端相同。**
     逐颗换键:DoF 7→0,每步降 1;一次性换键(S1→S2):DoF 8→0,
     状态空间 %.1f → %.1f bit。
     ⇒ **"断崖"是【一次性做完】的形状,不是换键这件事的固有形状**(一〇〇续已据此撤回)。

  ② **斜率跨文明一致,截距不一致 —— 但第一步是例外,而且例外本身有意义。**
     中国侧逐步差 = %s
     吠陀侧逐步差 = %s
     · **第 2 步起是常数**:中国 log₂12=%.2f、吠陀 log₂7=%.2f —— 每换一颗曜,
       正好丢掉该曜位置所携带的那一份信息。**差的是符号表基数(12 宫 vs 7 主星),
       不是架构** ⇒ 两条线平行下降 = "换键=可分期的线性代价具普适性"的图形版。
     · ★**第 1 步不同**,因为那一步**同时引入了计数键**:
       中国 −log₂12+log₂10 = %+.2f;**吠陀 −log₂7+log₂7 = %+.2f —— 恰好为 0**。
       吠陀侧第一次换键在状态数上**完全免费**,因为 Vāra 计数键的取值数(7)
       与 Rāśi 主星多对一后每曜的取值数(7)**正好相等**。
       〔这不是我设计出来的巧合:7 来自"七曜日",另一个 7 来自"12 宫→7 主星";
        两个 7 各有来源,撞在一起。**故此点只作观察记录,不升为规律。**〕

  ③ **C1 对照臂钉住不可逆点。** 只量化+归五行而**不换键**,DoF 仍为 7(图中空心点),
     ⇒ 掉下去的那一步**只能**归给换键。"""
          % (bits(12 ** 8), bits(10),
             ' '.join('%+.2f' % -x for x in d_cn), ' '.join('%+.2f' % -x for x in d_jy),
             math.log2(12), math.log2(7), -d_cn[0], -d_jy[0]))

    # ══════════════ SVG(两panel) ══════════════
    W, H = 900, 760
    L, R = 92, 210
    TA, HA = 76, 300          # 上panel
    TB, HB = 470, 210         # 下panel
    pw_ = W - L - R
    XMAX = 8.6

    def X(d):
        return L + pw_ * (d / XMAX)

    YB_MAX = 70.0

    def YA(b):
        return TA + HA * (1 - b / YB_MAX)

    def YB(r):
        return TB + HB * (1 - r)

    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" '
         'font-family="system-ui,\'Microsoft YaHei\',sans-serif">' % (W, H, W, H)]
    s.append('<rect width="%d" height="%d" fill="#FDFDFA"/>' % (W, H))
    s.append('<text x="26" y="30" font-size="16" font-weight="600" fill="#2C2C2A">'
             'DoF × 机器保真度 —— 三条梯度并入同一平面</text>')
    s.append('<text x="26" y="50" font-size="11" fill="#5F5E5A">'
             '上:分期换键(两条斜线)vs 一次性换键(断崖),两端相同。'
             '下:原 9 系统散点(联合保真度),饱和区已显式标出。</text>')

    # ── 上panel ──
    s.append('<text x="%d" y="%d" font-size="12" font-weight="600" fill="#3A3A36">'
             'A · 三条梯度(y = 解析状态空间 log₂ bit)</text>' % (L, TA - 14))
    s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#FAFAF7" stroke="#C9C7BE"/>'
             % (L, TA, pw_, HA))
    for b in range(0, 71, 10):
        y = YA(b)
        s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#E9E7DE"/>' % (L, y, L + pw_, y))
        s.append('<text x="%d" y="%.1f" font-size="9.5" fill="#8A8880" text-anchor="end">%d</text>'
                 % (L - 8, y + 3, b))
    for d in range(0, 9):
        x = X(d)
        s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#E9E7DE"/>' % (x, TA, x, TA + HA))
        s.append('<text x="%.1f" y="%d" font-size="9.5" fill="#8A8880" text-anchor="middle">%d</text>'
                 % (x, TA + HA + 15, d))
    s.append('<text x="%.1f" y="%d" font-size="11" fill="#5F5E5A" text-anchor="middle">'
             '天文自由度 DoF →</text>' % (L + pw_ / 2, TA + HA + 34))
    s.append('<text x="22" y="%.1f" font-size="11" fill="#5F5E5A" transform="rotate(-90 22 %.1f)" '
             'text-anchor="middle">可区分状态 log₂(种) bit →</text>' % (TA + HA / 2, TA + HA / 2))

    def poly(pts, col, dash=''):
        d = ' '.join('%.1f,%.1f' % (X(a), YA(b)) for a, b in pts)
        s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.2" %s/>'
                 % (d, col, ('stroke-dasharray="%s"' % dash) if dash else ''))
        for a, b in pts:
            s.append('<circle cx="%.1f" cy="%.1f" r="3.6" fill="%s"/>' % (X(a), YA(b), col))

    poly(cn, '#0F6E56')
    poly(jy, '#7A4CA0')
    # 通路:S0→S1 水平,S1→S2 断崖
    poly(pw, '#993C1D', '5 3')
    s.append('<circle cx="%.1f" cy="%.1f" r="5.5" fill="#FDFDFA" stroke="#993C1D" stroke-width="2"/>'
             % (X(CONTROL[1]), YA(bits(CONTROL[2]))))
    s.append('<text x="%.1f" y="%.1f" font-size="9.5" fill="#993C1D">C1 不换键(对照臂)</text>'
             % (X(CONTROL[1]) - 118, YA(bits(CONTROL[2])) - 9))
    # 断崖标注
    x2 = X(0)
    s.append('<text x="%.1f" y="%.1f" font-size="10" fill="#993C1D" font-weight="600">'
             '★一次性换键 = 断崖</text>' % (x2 + 8, YA(bits(12 ** 8)) + 4))
    s.append('<text x="%.1f" y="%.1f" font-size="9.5" fill="#993C1D">'
             '28.7 → 3.3 bit,DoF 8 → 0</text>' % (x2 + 8, YA(bits(12 ** 8)) + 18))
    # 图例
    lg = [('中国侧 逐颗换键(第2步起 −log₂12)', '#0F6E56'),
          ('吠陀侧 逐颗换键(第2步起 −log₂7)', '#7A4CA0'),
          ('S0→S3 通路(一次性)', '#993C1D')]
    for i, (t_, c) in enumerate(lg):
        y = TA + 16 + i * 18
        s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="2.4"/>'
                 % (L + pw_ + 12, y, L + pw_ + 34, y, c))
        s.append('<text x="%d" y="%.1f" font-size="9.5" fill="#3A3A36">%s</text>'
                 % (L + pw_ + 39, y + 3.5, esc(t_)))
    s.append('<text x="%d" y="%.1f" font-size="9" fill="#6B6A64">两条斜线**平行**:</text>'
             % (L + pw_ + 12, TA + 86))
    s.append('<text x="%d" y="%.1f" font-size="9" fill="#6B6A64">斜率同=架构一致,</text>'
             % (L + pw_ + 12, TA + 99))
    s.append('<text x="%d" y="%.1f" font-size="9" fill="#6B6A64">截距差=符号表基数</text>'
             % (L + pw_ + 12, TA + 112))
    s.append('<text x="%d" y="%.1f" font-size="9" fill="#6B6A64">(12 宫 vs 7 主星)</text>'
             % (L + pw_ + 12, TA + 125))

    # ── 下panel(原图)──
    s.append('<text x="%d" y="%d" font-size="12" font-weight="600" fill="#3A3A36">'
             'B · 原 9 系统散点(y = 联合保真度)</text>' % (L, TB - 14))
    s.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#FAFAF7" stroke="#C9C7BE"/>'
             % (L, TB, pw_, HB))
    # 饱和区:12^DoF > 20000 ⇒ DoF ≥ 4
    xs4 = X(3.5)
    s.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="#993C1D" fill-opacity="0.07"/>'
             % (xs4, TB, L + pw_ - xs4, HB))
    s.append('<text x="%.1f" y="%d" font-size="9" fill="#993C1D">'
             '★抽样饱和区(12^DoF &gt; N=20000):此区 y 一律 1.000,不可当读数</text>'
             % (xs4 + 6, TB + 14))
    for r_ in [0, 0.5, 1.0]:
        y = YB(r_)
        s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#E9E7DE"/>' % (L, y, L + pw_, y))
        s.append('<text x="%d" y="%.1f" font-size="9.5" fill="#8A8880" text-anchor="end">%.1f</text>'
                 % (L - 8, y + 3, r_))
    for d in range(0, 9):
        x = X(d)
        s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="#E9E7DE"/>' % (x, TB, x, TB + HB))
        s.append('<text x="%.1f" y="%d" font-size="9.5" fill="#8A8880" text-anchor="middle">%d</text>'
                 % (x, TB + HB + 15, d))
    s.append('<text x="%.1f" y="%d" font-size="11" fill="#5F5E5A" text-anchor="middle">'
             '天文自由度 DoF →</text>' % (L + pw_ / 2, TB + HB + 34))
    s.append('<text x="22" y="%.1f" font-size="11" fill="#5F5E5A" transform="rotate(-90 22 %.1f)" '
             'text-anchor="middle">联合保真度 →</text>' % (TB + HB / 2, TB + HB / 2))
    for name, d, r_, lim in rows:
        if r_ != r_:
            continue
        x, y = X(d), YB(r_)
        col = '#0F6E56' if r_ >= 0.9 else ('#854F0B' if r_ >= 0.3 else '#993C1D')
        s.append('<circle cx="%.1f" cy="%.1f" r="5" fill="%s" fill-opacity="%s"/>'
                 % (x, y, col, '0.35' if lim else '0.85'))
        s.append('<text x="%.1f" y="%.1f" font-size="9.5" fill="#3A3A36">%s</text>'
                 % (x + 9, y + 3.5, esc(name)))
    s.append('<text x="%d" y="%.1f" font-size="9.5" fill="#993C1D">'
             '★六壬:逐轴全保真,联合只剩 0.083 —— 做差算子在联合层吃掉一维</text>'
             % (L + 8, YB(0.083) - 8))
    s.append('<text x="26" y="%d" font-size="9" fill="#8A8880">'
             '空心/半透明点 = 撞抽样上限的下界值。y 定义见 dof_plane_with_gradients.py 抬头。</text>'
             % (H - 14))
    s.append('</svg>')

    out = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))), '短文', 'DoF×机器保真度_二维平面.svg')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(s))
    print('\n  SVG 已写(两panel 合并版):%s' % out)


if __name__ == '__main__':
    main()
