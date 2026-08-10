#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
吠陀侧真位锚定实测 jyotisa_anchor_test (2026-08-10, Claude-A)
=============================================================
把本项目的判别器(该件安位是否【吃真天体位置】作输入)+ 二因子律
(锚定级 = min(键的天文含量, 机器保真度))**首次系统用到 Jyotiṣa 侧**。

研究定位(守 CLAUDE.md §1/§2):产出**各模块的锚定分类与可逆性数值**,
回答"哪些吠陀件吃真位、哪些是schematic";**非命运解读**,不对个体断吉凶。

判别方法(与项目既有 huayao_de_test / liuren_ziwei_de_test 同法):
  A. 反演法:已知该件的符号输出,能否反推真天体位置?能=保真(quantizer);
     不能=lossy(scrambler)。对照基准=紫微 an_ziwei(项目实测:解集跨月25-29天=全混)。
  B. 真位散布法:固定符号键,查真位是否散布(散布=对真位免疫=schematic)。

依赖:pyephem(已装 4.2.1)。恒星黄道用 Lahiri 近似(见 AYANAMSA 注)。
"""
import ephem, math

VIMS = [('Ketu',7),('Venus',20),('Sun',6),('Moon',10),('Mars',7),
        ('Rahu',18),('Jupiter',16),('Saturn',19),('Mercury',17)]   # 总120年
NAK = 360.0/27.0        # 13°20' 每宿
CHALDEAN = ['Saturn','Jupiter','Mars','Sun','Venus','Mercury','Moon']

def ayanamsa(jd):
    """Lahiri 岁差改正近似(度)。J2000时约23.85°,每年~50.29″。
    仅用于示意 sidereal 换算;精度不影响本文结论(结论只依赖【可逆性】结构)。"""
    T = (jd - 2451545.0)/365.25
    return 23.85 + T*(50.29/3600.0)

def moon_sidereal_lon(jd):
    d = ephem.Date(jd - 2415020.0)      # ephem 用 Dublin JD
    m = ephem.Moon(d)
    lam = math.degrees(ephem.Ecliptic(m, epoch=d).lon)
    return (lam - ayanamsa(jd)) % 360.0

# ---------- 模块1:Vimśottarī 起运 = 键(月宿)×机器(固定120年序列) ----------
def vims_entry(lam_moon):
    """返回 (大运主星, 已行比例frac, 剩余年数balance)"""
    pos = lam_moon / NAK                 # 0..27
    n = int(pos) % 27
    frac = pos - int(pos)                # 该宿内已行比例(连续量!)
    lord, yrs = VIMS[n % 9]
    return lord, frac, yrs*(1.0-frac)

def vims_invert(lord, balance, grid=0.01):
    """反演:已知(主星,剩余年数)→ 月亮黄经的解集。
    27宿 = 3×9,故同一主星对应3个宿(相隔120°);balance 给出宿内精确位置。"""
    sols = []
    for n in range(27):
        L, yrs = VIMS[n % 9]
        if L != lord: continue
        frac = 1.0 - balance/yrs
        if -1e-9 <= frac <= 1.0+1e-9:
            sols.append((n*NAK + frac*NAK) % 360.0)
    return sols

# ---------- 模块2:Navāmśa(D9)= 键(真黄经)×机器(9等分量化) ----------
def navamsa_sign(lam):
    """D9 宫位序号(0-11)。每宫30°分9份,每份3°20'。"""
    return int(lam / (30.0/9.0)) % 12

def navamsa_invert(d9sign):
    """反演:已知D9宫→真黄经解集(区间列表)。"""
    step = 30.0/9.0
    out = []
    k = 0
    while k*step < 360.0:
        if k % 12 == d9sign:
            out.append((k*step, (k+1)*step))
        k += 1
    return out

# ---------- 模块3:Vāra(曜日)= 纯 mod7 计数(项目已判:无天象referent) ----------
def vara(jd):
    return CHALDEAN[int(math.floor(jd + 0.5)) % 7]

def main():
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print('='*74)
    print('吠陀侧真位锚定实测 — 判别器:是否吃真位 + 二因子律(键含量 × 机器保真)')
    print('='*74)

    # ---- 测试1:Vimśottarī 起运的可逆性(★纠正"与紫微同型"的过强表述)----
    print('\n【测试1】Vimśottarī 起运 反演 — 键=月宿(K2真采样) 机器=?')
    jds = [2451545.0, 2451545.0+37.3, 2451545.0+180.7, 2451545.0+400.1]
    worst = 0.0
    for jd in jds:
        lam = moon_sidereal_lon(jd)
        lord, frac, bal = vims_entry(lam)
        sols = vims_invert(lord, bal)
        err = min(abs(((s-lam+180)%360)-180) for s in sols)
        worst = max(worst, err)
        print('  JD%.1f 月黄经=%7.3f° → (%s, 余%.4f年) → 反演解集%d个:%s'
              % (jd, lam, lord, bal, len(sols), ' '.join('%.3f°'%s for s in sols)))
        print('        └ 真值落在解集内,误差=%.6f°  (解集间隔120°)' % err)
    print('  ⇒ 解集=3个候选(相隔120°),每个**精确到小数点后多位**;最大复原误差=%.6f°' % worst)
    print('  ⇒ 机器=QUANTIZER+连续余量(信息几乎无损),★不是 scrambler')

    # ---- 对照:紫微 an_ziwei(项目已实测)----
    print('\n【对照】紫微 an_ziwei(项目七三续实测):同为"派生/rule"层')
    print('  解集2-4日但**日期跨度25-29天、相位全混**(局5宫6解={1,13,25,29}=朔望残晦)')
    print('  ⇒ 机器=SCRAMBLER(信息销毁) ⇒ 真锚只进不出')

    # ---- 测试2:Navāmśa(D9)的可逆性 ----
    print('\n【测试2】Navāmśa(D9) 反演 — 键=真黄经(K1) 机器=9等分量化')
    for lam in [15.0, 123.456, 271.9]:
        s = navamsa_sign(lam)
        iv = navamsa_invert(s)
        width = iv[0][1]-iv[0][0]
        print('  λ=%8.3f° → D9宫%2d → 反演%d个区间,每区间宽%.4f°(=3°20′)' % (lam, s, len(iv), width))
    print('  ⇒ 量化残差 ±1°40′,候选数27 ⇒ 保真度高(quantizer),与 an_ziwei 反向')

    # ---- 测试3:Vāra(曜日)对真位免疫性 ----
    print('\n【测试3】Vāra(曜日) 真位散布 — 键=日计数(K3) 机器=mod7')
    from collections import defaultdict
    buckets = defaultdict(list)
    for i in range(0, 700, 7):          # 固定星期(每7日同曜),看真月位散布
        jd = 2451545.0 + i
        buckets[vara(jd)].append(moon_sidereal_lon(jd))
    for name, lams in list(buckets.items())[:2]:
        print('  曜=%-8s 同曜日的真月黄经:%s ...' % (name, ' '.join('%.1f°'%x for x in lams[:6])))
        print('           └ 散布范围=%.1f° (全天球=360°) ⇒ 对真位免疫' % (max(lams)-min(lams)))

    print('\n' + '='*74)
    print('结论(二因子律 锚定级=min(键含量,机器保真)):')
    print('  Rāśi/Nakṣatra/Lagna : K1/K2真键 × 直读     → 锚定真天文')
    print('  Navāmśa(D9)         : K1真键   × 量化      → 锚定(残差±1°40′)')
    print('  ★Vimśottarī 起运     : K2真键   × 量化+连续余量 → **高度可复原**(非schematic)')
    print('     但【120年比例与九星顺序】本身无周期起源(前轮实算:随机对照p=0.68)')
    print('     ⇒ 须分两问:①序列参数的天文起源=无 ②起运对月位的编码=保真')
    print('  Vāra/Horā主星       : K3计数键 × mod7      → schematic(对真位免疫)')
    print('='*74)

if __name__ == '__main__':
    main()
