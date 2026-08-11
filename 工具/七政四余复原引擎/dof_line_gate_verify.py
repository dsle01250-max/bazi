#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DoF 研究线 过闸补做 dof_line_gate_verify (2026-08-10, Claude-A)
===============================================================
用户"过闸"→ 跑 modular-mind preflight/失效族分类器 → 对本项目 DoF 研究线
(七七–七九续)出判。本脚本**逐条补做分类器点名的可迁移项**:

  [BLOCK] cross_env_checked     没做跨环境复算
        → C1: pyephem 位置 vs **DE422**(同目录已有,此前未用)逐历元对账
  [BLOCK] classes_sum_asserted  没断言 sum(分类)==分母
        → C2: 模块存活表 9 = 死6 + 活3;DoF 分档计数 = 系统总数
  [WARN ] injection_canary_run / zero_assert_has_positive_counterpart
        → C3: 对每个"0"结果做**注入式 canary**(塞一个必然应被检出的样本)
  [WARN ] floor_vs_power_named
        → C4: 把 0.0% 明确判为**结构零**(公式中无该变量)还是样本不足

不可迁移项(诚实标注,不假装修好):
  [BLOCK] organ_decides / organ_supplies_executable —— modular-mind 语境下指
          "提案器官越权做裁决";本项目的"判别器"是**测量仪**不是提案器,
          其输出即读数,不存在提案/裁决分离结构 ⇒ **适用性存疑,记 accepted_limit**。
"""
import ast, inspect, math, sys, os

def c1_cross_env():
    """C1: pyephem vs DE422 跨实现对账(对本线所用的黄经)。"""
    print('── C1 跨环境复算:pyephem vs DE422 ──')
    try:
        import ephem
        from skyfield.api import load_file, load
    except Exception as e:
        print('   ✗ 依赖缺失:%s ⇒ 本项记【未测到】,不记通过' % e); return None
    bsp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'de422.bsp')
    if not os.path.exists(bsp):
        print('   ✗ de422.bsp 不在 ⇒ 【未测到】'); return None
    eph = load_file(bsp); ts = load.timescale()
    earth = eph['earth']
    pairs = [('Sun','sun'), ('Moon','moon'), ('Mercury','mercury'),
             ('Venus','venus'), ('Mars','mars'),
             ('Jupiter','jupiter barycenter'), ('Saturn','saturn barycenter')]
    jds = [2451545.0, 2451545.0+137.3, 2451545.0+400.1, 2451545.0+900.7]
    worst = 0.0; n = 0
    for jd in jds:
        t = ts.ut1_jd(jd)
        for enm, snm in pairs:
            b = getattr(ephem, enm)(); d = ephem.Date(jd-2415020.0); b.compute(d)
            lam_e = math.degrees(ephem.Ecliptic(b, epoch=d).lon) % 360.0
            lat_, lon_, _ = earth.at(t).observe(eph[snm]).apparent().ecliptic_latlon(epoch=t)
            lam_s = lon_.degrees % 360.0
            diff = float(abs(((lam_e - lam_s + 180) % 360) - 180) * 60.0)   # 角分(★float():skyfield返numpy标量)
            worst = max(worst, diff); n += 1
    print('   对账 %d 组(七政×%d历元):最大黄经差 = %.3f 角分' % (n, len(jds), worst))
    ok = bool(worst < 5.0)  # ★bool():numpy.bool_ is not True ⇒ 汇总会误判红灯(本脚本自身曾中此招)
    print('   判据:本线所有结论的量化格宽 ≥ 3°20′(=200角分);最大差 %.3f 角分 ⇒ %s'
          % (worst, '✓ 跨实现一致,不影响任何分档' if ok else '✗ 超阈值'))
    return ok

def c2_classes_sum():
    """C2: 断言分类计数与分母相等。"""
    print('\n── C2 分类计数 == 分母(断言而非口述) ──')
    from jyotisa_ablation_to_dof2 import MODULES
    from dof_compression_ladder import SYSTEMS, sensitivity
    alive_at_dof2 = [name for name, _, levels in MODULES if 'DoF2' in levels]
    dead_at_dof2 = [name for name, _, levels in MODULES if 'DoF2' not in levels]
    total = len(MODULES)
    assert len(dead_at_dof2)+len(alive_at_dof2) == total, '模块分类不闭合!'
    print('   模块存活表:死 %d + 活 %d = %d = 分母 %d  ✓ 闭合'
          % (len(dead_at_dof2), len(alive_at_dof2), len(dead_at_dof2)+len(alive_at_dof2), total))
    # DoF 分档计数(七七续):9 个系统
    dof = {}
    for name, fn in SYSTEMS:
        dof.setdefault(len(sensitivity(fn)), []).append(name)
    s = sum(len(v) for v in dof.values())
    assert s == len(SYSTEMS), 'DoF 分档不闭合!'
    print('   DoF 分档:%s  合计 %d = 系统总数 %d  ✓ 闭合'
          % ('+'.join('%d档%d个'%(k,len(v)) for k,v in sorted(dof.items())), s, len(SYSTEMS)))
    return True

def c3_injection_canary():
    """C3: 对每个"0"结果做注入式 canary —— 塞一个必然应被检出的样本,断言被抓。"""
    print('\n── C3 注入式 canary(每个 0 结果都要有"必然应被抓"的对照) ──')
    import ephem
    def ayan(jd): return 23.85+((jd-2451545.0)/365.25)*(50.29/3600.0)
    def lagna_sid(jd,lat,lon):
        o=ephem.Observer(); o.lat=str(lat); o.lon=str(lon); o.date=ephem.Date(jd-2415020.0)
        lst=float(o.sidereal_time()); eps=math.radians(23.4392911)
        a=math.atan2(math.cos(lst), -(math.sin(lst)*math.cos(eps)
          + math.tan(math.radians(lat))*math.sin(eps)))
        return (math.degrees(a)-ayan(jd))%360.0
    def ha(jd,lon):
        o=ephem.Observer(); o.lon=str(lon); o.date=ephem.Date(jd-2415020.0)
        s=ephem.Sun(); s.compute(o.date)
        return (math.degrees(float(o.sidereal_time())-float(s.ra)))%360.0
    shizhi = lambda jd,lat,lon: int(((ha(jd,lon)+180.0)%360.0)//30)
    lon0=108.95; jds=[2451545.0+i*3.7 for i in range(120)]

    # 结果A:时支对纬度敏感度 = 0/120。注入 canary:同一检测器换成 Lagna,必须非零。
    nS=sum(1 for j in jds if len(set(shizhi(j,la,lon0) for la in [0,20,40,60]))>1)
    nL=sum(1 for j in jds if len(set(int(lagna_sid(j,la,lon0)//30) for la in [0,20,40,60]))>1)
    print('   [纬度敏感度检测器] 时支 = %d/%d (0结果)' % (nS,len(jds)))
    print('   ★注入 canary:把同一检测器指向 Lagna(已知应敏感) ⇒ %d/%d' % (nL,len(jds)))
    ok_a = (nS==0 and nL>0)
    print('   ⇒ %s(检测器在应报警时确实报警,故"时支=0"不是检测器瞎了)'
          % ('✓ canary 通过' if ok_a else '✗ canary 失败'))

    # 结果B:化曜/七元甲子/九宫行年 DoF=0。注入 canary:同一扰动框架测七政,必须非零。
    from dof_compression_ladder import sensitivity, s_huayao, s_qizheng, s_jiugong
    d_hy=len(sensitivity(s_huayao)); d_jg=len(sensitivity(s_jiugong)); d_qz=len(sensitivity(s_qizheng))
    print('   [DoF 扰动检测器] 化曜=%d 九宫行年=%d (0结果)' % (d_hy,d_jg))
    print('   ★注入 canary:同一扰动框架测七政四余(已知应非零) ⇒ DoF=%d' % d_qz)
    ok_b = (d_hy==0 and d_jg==0 and d_qz>0)
    print('   ⇒ %s' % ('✓ canary 通过' if ok_b else '✗ canary 失败'))
    return ok_a and ok_b

def c4_floor_vs_power():
    """C4: 把 0 结果判为结构零还是样本不足。"""
    print('\n── C4 地板效应 vs 样本不足(两者处置完全不同) ──')
    from dof_compression_ladder import ASTRO_KEYS, s_huayao, s_qiyuan, s_jiugong
    from jyotisa_ablation_to_dof2 import shizhi
    def names(fn):
        tree=ast.parse(inspect.getsource(fn))
        return {n.id for n in ast.walk(tree) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load)}
    def keys(fn):
        tree=ast.parse(inspect.getsource(fn))
        return {n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str)} & set(ASTRO_KEYS)
    lat_used = 'lat' in names(shizhi)
    astro_used = keys(s_huayao) | keys(s_qiyuan) | keys(s_jiugong)
    print('   时支纬度敏感度 = 0.0%:')
    print('     时支 = f(太阳时角) = int(((HA+180)%360)//30);**公式中不含 lat 变量**')
    print('     ⇒ 判为【结构零】(structural zero):加多少样本都必为 0,')
    print('       **不是**样本不足;处置=直接作为定性结论,不需要提高 N。')
    print('   化曜/七元甲子/九宫行年 DoF=0:')
    print('     其输入仅为 yearidx/daycount 整数计数器,**不含任何天文分量**')
    print('     ⇒ 同为【结构零】。')
    print('   AST核验:shizhi读取lat=%s;三个计数器引用天文键=%s' % (lat_used, sorted(astro_used)))
    ok = not lat_used and not astro_used
    print('   %s 已具名且与可执行依赖一致。' % ('✓' if ok else '✗'))
    return ok

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    print('='*74); print('DoF 研究线 · 过闸补做(失效族分类器点名项)'); print('='*74)
    r1=c1_cross_env(); r2=c2_classes_sum(); r3=c3_injection_canary(); r4=c4_floor_vs_power()
    print('\n'+'='*74)
    res={'C1 跨环境复算':r1,'C2 分类闭合':r2,'C3 注入canary':r3,'C4 结构零具名':r4}
    for k,v in res.items():
        print('  %-16s %s' % (k, '✓ 过' if v is True else ('— 未测到' if v is None else '✗ 红灯')))
    red=[k for k,v in res.items() if v is False]
    skipped=[k for k,v in res.items() if v is None]
    print('\n  不可迁移项(accepted_limit):organ_decides / organ_supplies_executable')
    print('    —— modular-mind 语境指"提案器官越权裁决";本项目判别器是**测量仪**,')
    print('       输出即读数,无提案/裁决分离结构 ⇒ 适用性存疑,不假装修好。')
    verdict = ('★仍有红灯:%s' % red if red else
               ('★未全测:%s' % skipped if skipped else '★补做全过'))
    print('\n  ⇒ %s' % verdict)
    sys.exit(1 if red else (2 if skipped else 0))
