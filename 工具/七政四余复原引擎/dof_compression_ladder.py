#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
天文自由度压缩阶梯 dof_compression_ladder (2026-08-10, Claude-A)
================================================================
用户命题:"八字反向还原占星"已做多轮;现在反向——**让占星往八字方向压缩,
看最后能压到什么程度**,以"互证源头"。

★方法论前置(守 CLAUDE.md §5,必须先说清):
  两套系统吃的是**同一片真实天空**,故"压缩后功能趋同"是**物理强制的平行预期**,
  本身**不构成同源证据**。本工具因此不测"是否趋同",而测两件可证伪的事:
   (1) 每个系统**消耗几个独立的真天文自由度(DoF)** —— 压缩的下限在哪;
   (2) 在**同一 DoF 层级**上,两侧的**任意选择**是否撞车(撞=同源信号,§5三分法)。

测法=**扰动法(sensitivity)**,不靠断言:把天文状态向量的某一分量单独扰动,
看该系统的符号输出是否改变。**变=该系统消耗此自由度;不变=对此自由度免疫。**
(与既有 huayao_de_test / liuren_ziwei_de_test 同一判别精神。)

研究定位(守 §2#1):只产出**结构/敏感性分类**,非命运解读。
"""
import math

# ---------- 天文状态向量(显式化=功能化的前提) ----------
# 各分量为独立可扰动量;真实天空中它们由历元决定,此处显式化以便做反事实扰动。
BASE = dict(
    lam_sun = 280.379,   # 太阳黄经(deg)      —— 年内相位/节气
    H_sun   = 45.0,      # 太阳时角(deg)      —— 日内相位/时辰
    psi     = 302.949,   # 日月角距(deg)      —— 月相/农历日
    lam_moon= 199.478,   # 月亮黄经(deg)      —— 月宿/Nakṣatra
    lam_mars= 304.121, lam_merc= 248.049, lam_jup = 1.406,
    lam_ven = 217.724, lam_sat = 16.547,   # 五星真黄经
    node    = 123.0,     # 月交点(罗计)
    daycount= 2451545,   # 日计数(整数·非天文量,纯计数器)
    yearidx = 2000,      # 年计数(整数·非天文量)
)
ASTRO_KEYS = ['lam_sun','H_sun','psi','lam_moon','lam_mars','lam_merc',
              'lam_jup','lam_ven','lam_sat','node']   # 真天文分量(可扰动)

# ---------- 各系统:显式写成 f(状态向量) ----------
def s_lixuzhong(v):
    """李虚中三柱(年月日·无时)。年支/月支由太阳黄经定,日柱=纯计数。"""
    yz = int(((v['lam_sun']-315)%360)//30)          # 立春起寅=太阳黄经315°
    mz = yz
    return ('三柱', v['yearidx']%60, mz, v['daycount']%60)

def s_ziping(v):
    """子平四柱=三柱+时支(由太阳时角定)。"""
    base = s_lixuzhong(v)
    sz = int(((v['H_sun']+180)%360)//30)             # 时辰=时角12分
    return base + (sz,)

def s_liuren(v):
    """六壬 月将加时=月将(太阳所躔次)+时辰 → 天地盘旋转量。"""
    jiang = int((v['lam_sun']%360)//30)
    shi   = int(((v['H_sun']+180)%360)//30)
    return ('六壬', (jiang - shi) % 12)

def s_ziwei(v):
    """紫微:农历月(≈太阳黄经)+农历日(≈月相ψ)+时辰 → 命宫/紫微宫位。"""
    lm  = int((v['lam_sun']%360)//30)
    ld  = int((v['psi']%360)/360*30)+1               # 农历日≈月相
    shi = int(((v['H_sun']+180)%360)//30)
    ming = (2+(lm-1)-shi)%12
    ju   = 2+(ming%5)                                # 简化五行局(结构等价:干支查表)
    r = ld % ju
    jie, shang = (0, ld//ju) if r==0 else (ju-r, ld//ju+1)
    base=(2+shang-1)%12
    P = base if jie==0 else ((base+jie)%12 if jie%2==0 else (base-jie)%12)
    return ('紫微', ming, P)

def s_qizheng(v):
    """七政四余:诸曜真黄经→宫位(度级信息保留在此处以宫位代表)。"""
    return ('七政', tuple(int(v[k]%360//30) for k in
            ['lam_sun','lam_moon','lam_mars','lam_merc','lam_jup','lam_ven','lam_sat','node']))

def s_jyotisa(v):
    """Jyotiṣa:七曜Rāśi + Lagna(由时角+黄经定) + 月宿。"""
    lagna = int(((v['H_sun']*1.0 + v['lam_sun'])%360)//30)   # 结构代理:随时角与太阳黄经变
    nak   = int((v['lam_moon']%360)//(360/27))
    return ('吠陀', tuple(int(v[k]%360//30) for k in
            ['lam_sun','lam_moon','lam_mars','lam_merc','lam_jup','lam_ven','lam_sat']), lagna, nak)

def s_huayao(v):
    """化曜:年干→曜(纯计数键)。"""
    return ('化曜', (v['yearidx']%10))

def s_qiyuan(v):
    """七元甲子值日宿:日计数 mod 28。"""
    return ('七元甲子', v['daycount']%28)

def s_jiugong(v):
    """九宫行年:年计数 mod 9。"""
    return ('九宫行年', v['yearidx']%9)

SYSTEMS = [('李虚中三柱',s_lixuzhong), ('子平四柱',s_ziping), ('六壬月将加时',s_liuren),
           ('紫微(命宫+紫微)',s_ziwei), ('七政四余',s_qizheng), ('Jyotiṣa全盘',s_jyotisa),
           ('化曜',s_huayao), ('七元甲子值日宿',s_qiyuan), ('九宫行年',s_jiugong)]

def sensitivity(fn, trials=(7.0, 23.0, 61.0, 137.0)):
    """对每个真天文分量单独扰动,看输出是否改变。返回被消耗的分量集合。"""
    used=set()
    base = fn(BASE)
    for k in ASTRO_KEYS:
        for d in trials:
            v = dict(BASE); v[k] = (v[k]+d) % 360
            if fn(v) != base:
                used.add(k); break
    return used

def main():
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print('='*78)
    print('天文自由度(DoF)压缩阶梯 — 扰动法实测:每系统消耗哪些真天文量')
    print('★前置:两侧吃同一片天空,"压缩后趋同"=物理强制的平行预期,不是同源证据(§5)')
    print('='*78)
    label = {'lam_sun':'太阳黄经','H_sun':'太阳时角','psi':'月相ψ','lam_moon':'月黄经',
             'lam_mars':'火','lam_merc':'水','lam_jup':'木','lam_ven':'金','lam_sat':'土','node':'交点'}
    rows=[]
    for name, fn in SYSTEMS:
        used = sensitivity(fn)
        rows.append((name, used))
        tag = '·'.join(label[k] for k in ASTRO_KEYS if k in used) or '(无·纯计数器)'
        print('  %-16s DoF=%-2d  消耗: %s' % (name, len(used), tag))

    print('\n' + '='*78)
    print('★压缩阶梯(按 DoF 排序)——"占星往八字压缩"能压到哪一级')
    print('='*78)
    ladder = sorted(rows, key=lambda r: len(r[1]))
    for name, used in ladder:
        bar = '█'*len(used) if used else '·'
        print('  DoF=%-2d %-16s %s' % (len(used), name, bar))
    print("""
  解读(阶梯是物理强制的,不是文化选择):
    DoF=0  纯计数器(化曜/七元甲子/九宫行年) —— 对真天空完全免疫,可无限压缩
    DoF=1  只吃太阳黄经  → 李虚中三柱(年月日·无时)
    DoF=2  +太阳时角     → 子平四柱 / 六壬月将加时   ★压缩下限(见下)
    DoF=3  +月相         → 紫微(农历日)
    DoF≥7  +月与五星真位 → 七政四余 / Jyotiṣa 全盘
""")
    print('★压缩下限为什么是 DoF=2(可证伪陈述):')
    print('  低于2则无法区分【同日不同时辰】出生 —— 丢掉时角=丢掉日内分辨率;')
    print('  丢掉太阳黄经=丢掉年内分辨率。故任何"要区分同年同日不同时"的系统,')
    print('  DoF 不可能<2。李虚中三柱正是 DoF=1 的历史实例(无时柱),')
    print('  徐子平加时柱=DoF 1→2 —— ★压缩阶梯与真实历史演化同向。')
    print()
    print('★"互证源头"的正确用法(§5三分法):')
    print('  ① 同 DoF ⇒ 平行预期,不报同源(物理强制:能压到2就都会压到2);')
    print('  ② 同 DoF 但【任意选择】撞车 ⇒ 同源信号(可定级);')
    print('  ③ 本工具已暴露一处关键【分歧】:六壬与子平同为 DoF=2、吃同样两个太阳量,')
    print('     但六壬把二者做【差】(月将-时辰=天地盘旋转),子平把二者做【并列】(月支+时支),')
    print('     ⇒ 同输入、异算子 = 独立发展的证据,非同源。')

if __name__ == '__main__':
    main()
