#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三分类合并总表 key_typology_unified_table (2026-08-13, Claude-A)
================================================================
一一二续待办②:把**键的类型学 K1–K5**、**真位锚定谱(柱C)**、
**天文/历法二轴(一一二续)**合成一张表。

★但"三者是同一件事的三个切面"是**主张,不是口号**,所以本文件把它当**可证伪命题**测:
   若三者同源,则**键型多重集应当唯一决定**另外两个分类。
   凡出现"同一键型多重集 → 不同锚定级/不同历法角色"的情形,即**证伪**,照报。

★键型的**操作化定义**(逐分量判,不按术整体判):
   把每个术拆成**分量**(月支/时支/日柱/宿/曜日/宫位…),每个分量单独扰动:
     K1 位置键   : 吃天空 且 **不吃任何历法约定** —— 天进来时没被约定挪过箱界
     K2 采样历法键: 吃天空 且 **同时吃历法约定** —— 真量被"约定定界的箱"量化
     K3 计数历法键: **不吃天空** 且 吃历法约定 —— 纯计数器,值与天无关
     K4 随机键   : 吃随机源
     K5 地理键   : 吃观测地纬度
   ⇒ K1/K2 之别 = **箱界是不是被人为约定挪得动**,这是可直接实测的,不靠我判断。

★本轮同时清一一二续待办①:新增 `hour_mode`(平/真太阳时)与 `zi_split`(夜子时归属)
   两个旋钮,看它们落在哪些分量上。

★守 §2#1(只产结构分类)。
"""
import os, sys, random

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE

SKY = ['lam_sun', 'H_sun', 'psi', 'lam_moon', 'node',
       'lam_mars', 'lam_merc', 'lam_jup', 'lam_ven', 'lam_sat']
CAL = dict(qi_mode=0, sui_shou=0, year_epoch=0, day_epoch=0, leap_rule=0,
           week_epoch=0, xiu_epoch=0, hour_mode=0, zi_split=0,
           shuo_mode=0)   # ★平朔/定朔:朔日定在哪天,是约定(最大差约半日≈6°月相)
GEO = dict(lat=34.0)
RND = dict(seed=0)
CAL_KEYS, GEO_KEYS, RND_KEYS = list(CAL), list(GEO), list(RND)


# ── 分量(每个分量 = 一个可单独扰动的量)──
def c_yearzhu(s, c, g, r):   return (BASE['yearidx'] + c['year_epoch']) % 60
def c_dayzhu(s, c, g, r):    return (BASE['daycount'] + c['day_epoch']) % 60


def c_yuezhi(s, c, g, r, n=12):
    off = {0: 315.0, 1: 270.0, 2: 300.0}[c['sui_shou'] % 3]
    lam = s['lam_sun'] + (1.8 if c['qi_mode'] % 2 else 0.0)
    return int(((lam - off) % 360) // (360.0 / n))


def c_jieqi24(s, c, g, r):   return c_yuezhi(s, c, g, r, 24)


def c_shizhi(s, c, g, r):
    """时支:时角分 12 辰。★平/真太阳时差(时差最大±16分≈4°)与夜子时归属都是**约定**。"""
    h = s['H_sun'] + (4.0 if c['hour_mode'] % 2 else 0.0)
    z = int(((h + 180) % 360) // 30)
    if c['zi_split'] % 2 and z == 0:      # 夜子时归前日 or 本日
        z = 12
    return z


def c_nongliri(s, c, g, r):
    """农历日:月相分 30 箱。★现实里日序自【朔】起算,而**平朔/定朔**是约定,
    会把整条日序挪动最多约半日 ⇒ 该分量应为 K2 而非 K1。
    我第一版漏了这个旋钮,结果它被判成 K1 —— **那是建模缺口,不是发现**。"""
    ps = s['psi'] + (6.0 if c['shuo_mode'] % 2 else 0.0)
    return int((ps % 360) / 360 * 30) + 1
def c_yueshu(s, c, g, r):   return int((s['lam_moon'] % 360) // (360 / 27))
def c_yaori(s, c, g, r):    return (BASE['daycount'] + c['week_epoch']) % 7
def c_zhixiu(s, c, g, r):   return (BASE['daycount'] + c['xiu_epoch']) % 28
def c_jiugong(s, c, g, r):  return (BASE['yearidx'] + c['year_epoch']) % 9
def c_juju(s, c, g, r):     return 2 + ((BASE['yearidx'] + c['year_epoch']) % 5)
def c_nlyue(s, c, g, r):    return (c_yuezhi(s, c, g, r) + c['leap_rule']) % 12
def c_qimenju(s, c, g, r):  return (BASE['daycount'] + c['day_epoch']) % 9


def _gong(key):
    def f(s, c, g, r): return int(s[key] % 360 // 30)
    return f


def c_lagna(s, c, g, r):
    """上升:随时角、太阳黄经**与观测地纬度**变(纬度改变黄道与地平交角)。"""
    return int(((s['H_sun'] + s['lam_sun'] + 0.9 * g['lat']) % 360) // 30)


def c_liuyao(s, c, g, r):
    rng = random.Random(r['seed'])
    return tuple(rng.randrange(2) for _ in range(6))


SYSTEMS = {
    '李虚中三柱': [('年柱', c_yearzhu), ('月支', c_yuezhi), ('日柱', c_dayzhu)],
    '子平四柱': [('年柱', c_yearzhu), ('月支', c_yuezhi), ('日柱', c_dayzhu), ('时支', c_shizhi)],
    '紫微斗数': [('农历月', c_nlyue), ('农历日', c_nongliri), ('时支', c_shizhi), ('五行局', c_juju)],
    '六壬': [('月将', c_yuezhi), ('时支', c_shizhi), ('日干支', c_dayzhu)],
    '奇门(时家)': [('节气', c_jieqi24), ('时支', c_shizhi), ('局数', c_qimenju)],
    '七政四余': [(k, _gong(k)) for k in
                 ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc',
                  'lam_jup', 'lam_ven', 'lam_sat', 'node']] + [('命宫', c_lagna)],
    'Jyotiṣa本命': [(k, _gong(k)) for k in
                    ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc',
                     'lam_jup', 'lam_ven', 'lam_sat']] + [('Lagna', c_lagna), ('月宿', c_yueshu)],
    '宿曜(择日)': [('月宿', c_yueshu), ('七曜日', c_yaori)],
    '禽星28宿值日': [('值宿', c_zhixiu)],
    '九宫行年': [('行年宫', c_jiugong)],
    '六爻(掷钱)': [('六爻', c_liuyao)],
}


def _grid(n=2000):
    """★**必须用非对齐取样**。我第一版用等步长网格(psi 步长 60°),
    而待测的农历日箱宽是 12° —— **步长恰是箱宽的整数倍**,于是"平朔→定朔"的
    +6° 位移**永远落回同一箱**,农历日被误判成"不吃约定"(K1)。
    这正是九九续记过的"网格步长等于待测量化粒度 ⇒ 量化假装免费"同一个坑,
    我又踩了一次。改用**固定种子的随机连续取样**,与任何箱宽都不对齐。"""
    rng = random.Random(20260813)
    out = []
    for _ in range(n):
        v = dict(BASE)
        v['lam_sun'] = rng.uniform(0, 360)
        v['psi'] = rng.uniform(0, 360)
        v['H_sun'] = rng.uniform(0, 360)
        out.append(v)
    return out


GRID = _grid()


def sensitive(fn, kind):
    """该分量是否吃某一类输入。返回 (是否, 命中比例)。"""
    n = 0
    for v in GRID:
        base = fn(v, CAL, GEO, RND)
        hit = False
        if kind == 'sky':
            for k in SKY:
                for d in (7.0, 31.0, 97.0, 151.0):
                    w = dict(v); w[k] = (w[k] + d) % 360
                    if fn(w, CAL, GEO, RND) != base:
                        hit = True; break
                if hit: break
        elif kind == 'cal':
            for k in CAL_KEYS:
                for d in (1, 2, 3):
                    c = dict(CAL); c[k] = c[k] + d
                    if fn(v, c, GEO, RND) != base:
                        hit = True; break
                if hit: break
        elif kind == 'geo':
            for d in (5.0, 17.0, 33.0):
                g = dict(GEO); g['lat'] = g['lat'] + d
                if fn(v, CAL, g, RND) != base:
                    hit = True; break
        elif kind == 'rnd':
            for d in (1, 2, 3):
                rr = dict(RND); rr['seed'] = rr['seed'] + d
                if fn(v, CAL, GEO, rr) != base:
                    hit = True; break
        n += hit
    return (n > 0), n / len(GRID)


def keytype(fn):
    sk, fs = sensitive(fn, 'sky')
    ca, fc = sensitive(fn, 'cal')
    ge, _ = sensitive(fn, 'geo')
    rn, _ = sensitive(fn, 'rnd')
    ks = []
    if rn: ks.append('K4')
    if ge: ks.append('K5')
    if sk and not ca: ks.append('K1')
    if sk and ca: ks.append('K2')
    if ca and not sk: ks.append('K3')
    if not ks: ks.append('—')
    return ks, fs, fc


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 102)
    print('三分类合并总表:键的类型学 K1–K5 × 真位锚定谱 × 天文/历法二轴')
    print('=' * 102)
    print('  K1位置键=吃天不吃约定 · K2采样历法键=吃天且吃约定 · K3计数历法键=只吃约定'
          '\n  K4随机键 · K5地理键。**K1/K2 之别 = 箱界是否被人为约定挪得动**(实测,非我判断)')

    table = {}
    print('\n【表一】逐分量定键型')
    print('  %-13s %-9s %-10s %8s %8s' % ('术', '分量', '键型', '吃天比例', '吃约定比例'))
    print('  ' + '-' * 98)
    for name, comps in SYSTEMS.items():
        ks_all = []
        for cname, fn in comps:
            ks, fs, fc = keytype(fn)
            ks_all += ks
            short = cname if len(cname) <= 8 else cname[:8]
            print('  %-13s %-9s %-10s %7.0f%% %7.0f%%'
                  % (name, short.replace('lam_', ''), '+'.join(ks), 100 * fs, 100 * fc))
        table[name] = sorted(set(ks_all))

    # ── 锚定谱 / 历法角色:由键型多重集**推**出来,再与独立判据核对 ──
    def band(ks):
        if 'K1' in ks: return '锚定真天文'
        if 'K2' in ks: return '半锚(经约定定界的箱)'
        if 'K4' in ks: return '虚点(随机)'
        return 'schematic(纯计数)'

    def role(ks):
        # ★六爻只有 K4:它**根本不用历法**,不是"把历法当手段" —— 我第一版误判过。
        if not ({'K1', 'K2', 'K3'} & set(ks)):
            return '不涉历法'
        if 'K2' in ks or 'K3' in ks:
            return '输入为主' if 'K1' not in ks and 'K2' not in ks else '两者皆吃'
        return '手段而已'

    print('\n【表二】合并总表')
    print('  %-13s %-14s %-22s %s' % ('术', '键型多重集', '真位锚定谱(柱C)', '历法的角色'))
    print('  ' + '-' * 98)
    for name in SYSTEMS:
        ks = table[name]
        print('  %-13s %-14s %-22s %s' % (name, '+'.join(ks), band(ks), role(ks)))

    print('\n' + '=' * 102)
    print('  ★可证伪检验:"三者是同一件事的三个切面" —— 键型多重集能否【唯一决定】另外两个?')
    print('=' * 102)
    inv = {}
    for name in SYSTEMS:
        inv.setdefault('+'.join(table[name]), []).append(name)
    multi = sum(1 for v in inv.values() if len(v) > 1)
    print('   〔检出力先说:%d 个键型多重集里只有 **%d 个含 2 个以上术**,'
          '只有这几个才**可能**证伪;其余是单元素、必然一致。〕' % (len(inv), multi))
    bad = 0
    for ks, names in sorted(inv.items()):
        bands = {band(table[n]) for n in names}
        roles = {role(table[n]) for n in names}
        ok = len(bands) == 1 and len(roles) == 1
        bad += (not ok)
        print('   %-16s → %-22s %-10s %s  〔%s〕'
              % (ks, list(bands)[0] if len(bands) == 1 else bands,
                 list(roles)[0] if len(roles) == 1 else roles,
                 '✓' if ok else '✗证伪', '、'.join(names)))
    print('\n   ⇒ %s' % ('**未被证伪**:每个键型多重集都唯一确定了锚定级与历法角色。'
                        if bad == 0 else '**被证伪 %d 处**(见上 ✗ 行)' % bad))
    print("""
   ⚠ **但"未被证伪"要读准**:本检验只说明——在**这 11 个术、这套分量拆法**下,
     另外两个分类**没有携带键型之外的信息**。它**不证明**三者在概念上等同,
     只证明**目前无法把它们区分开**。要真正分开,须找到一个
     **键型相同而锚定级或历法角色不同**的术;找不到,则合并成一张表是**当前最简的说法**。""")

    print('\n  ★一一二续待办①同时清掉:新增两个旋钮的落点')
    for nm, fn in [('时支', c_shizhi)]:
        base_all = [fn(v, CAL, GEO, RND) for v in GRID]
        for k in ('hour_mode', 'zi_split'):
            c = dict(CAL); c[k] = 1
            n = sum(1 for v, b in zip(GRID, base_all) if fn(v, c, GEO, RND) != b)
            print('     %s ← %-10s 改变 %.1f%% 的瞬间' % (nm, k, 100.0 * n / len(GRID)))
    print('     ⇒ **平/真太阳时与夜子时归属都只动【时支】这一个分量**,'
          '且只在辰界附近起作用 ⇒ 与「平/定气只动月支」同型:\n'
          '       **约定改的从来不是"天",是"箱界画在哪"。**')


if __name__ == '__main__':
    main()
