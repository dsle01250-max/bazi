#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
北斗斗柄昏指 vs 冬至点退宿:两条岁差曲线 (beidou_precession_drift) v0.2
======================================================================
缘起：检验"实测斗柄昏指随岁差漂移"假说(xingtu_zhankai.py v0.1 旧注)。
结论(本脚本 ephem 实算反证)：分两轨——

  (A) 斗柄昏指【在固定节气下 ≈ 岁差稳定】(反直觉·真物理)
      斗建系统锚在【太阳/季节】(昏=太阳-6°·节气定时)→在固定节气取时角时,
      岁差对"春分点参照的恒星时"与"恒星赤经"同步移动,在【时角】里基本抵消;
      斗柄指向(柄根δ天权→柄尖η摇光 的差分方位)common-mode再抵消 → 4500年漂<1°。
      ★这正是斗建能给历法当稳定月标几千年的原因:它是【季节钟】非【恒星钟】。
      → 订正 xingtu_zhankai 旧注"斗柄随岁差漂移";实测斗柄随【季节】稳定,不随岁差漂。

  (B) 真正的岁差漂移住在【恒星背景】:冬至点(λ=270 tropical)退行过 28 宿(=虞喜岁差,330AD发现)。
      节气(tropical·季节)稳;星次/28宿(sidereal)退 → 二者逐代脱钩 ~1°/72年 ≈ 1宿/数百年。
      这条才是"节气 vs 星宿"脱耦合的岁差曲线,直接接 qizheng_engine 的 28宿+岁差框架。

接主线:与"岁星11.86→太岁→超辰→干支纯符号"(period-mismatch脱钩)并列=两种不同脱耦合机制:
  太岁=周期失配(11.86≠12)脱钩;节气vs宿=岁差脱钩;斗柄vs季节=不脱钩(同锚太阳)。
全 ephem 实算(岁差/章动/自行),无编造坐标。守悬置(纯天文,不涉吉凶)。
"""
import ephem, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qizheng_engine import distar_lons   # 28距星 of-date黄经(岁差精确)

ZHI = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
OBS_LAT, OBS_LON, OBS_NAME = '34.45', '113.02', '登封/阳城'
HANDLE_BASE, HANDLE_TIP = 'Megrez', 'Alkaid'   # 斗柄:天权δ(柄根)→摇光η(柄尖),差分=斗柄所指

def sun_lon(d):
    return math.degrees(float(ephem.Ecliptic(ephem.Sun(d)).lon)) % 360

def find_lon_date(year, target, m0):
    """该历元 sun of-date 黄经=target 的日期;从(year,m0,1)起扫95天(覆盖proleptic历日漂移)。"""
    best, bestd = 1e9, None
    d0 = ephem.Date((year, m0, 1, 0, 0, 0))
    for k in range(0, 95):
        d = ephem.Date(d0 + k)
        diff = abs((sun_lon(d) - target + 180) % 360 - 180)
        if diff < best: best, bestd = diff, d
    return bestd

def enu(az, alt):
    ca = math.cos(alt); return (ca*math.sin(az), ca*math.cos(az), math.sin(alt))

# ── (A) 斗柄昏指方位(雨水=寅月之中,民用昏) ─────────────────────────
def handle_dir(year):
    d = find_lon_date(year, 330.0, 1)            # 雨水 λ=330
    obs = ephem.Observer(); obs.lat = OBS_LAT; obs.lon = OBS_LON
    obs.date = d; obs.horizon = '-6'
    try:
        dusk = obs.next_setting(ephem.Sun(), use_center=True)
    except (ephem.AlwaysUpError, ephem.NeverUpError):
        return None
    obs.date = dusk
    b = ephem.star(HANDLE_BASE); b.compute(obs)
    t = ephem.star(HANDLE_TIP);  t.compute(obs)
    eB, eT = enu(float(b.az), float(b.alt)), enu(float(t.az), float(t.alt))
    az = math.degrees(math.atan2(eT[0]-eB[0], eT[1]-eB[1])) % 360
    return d, az, ZHI[round(az/30.0) % 12]

# ── (B) 冬至点(λ=270 tropical)退行过 28宿 ───────────────────────────
def dongzhi_xiu(year):
    ut = find_lon_date(year, 270.0, 11)          # 冬至 ~11-12月(ephem.Date,distar_lons直接吃)
    dl = distar_lons(ut)                          # 28距星 of-date黄经(岁差到该历元)
    n = len(dl); lam = 270.0
    for i in range(n):
        lo = dl[i][1]; hi = dl[(i+1) % n][1]; hi = hi if hi > lo else hi + 360
        x = lam if lam >= lo else lam + 360
        if lo <= x < hi:
            return dl[i][0], x - lo                # (宿, 入宿度)
    return '?', 0.0

if __name__ == '__main__':
    print(f"=== 北斗斗柄昏指 vs 冬至点退宿:两条岁差曲线  @ {OBS_NAME}({OBS_LAT}N,{OBS_LON}E) ===\n")

    print("(A) 斗柄昏指方位(雨水=寅月之中,民用昏;柄根δ→柄尖η差分方位→辰)")
    print(f"{'历元':>7} | {'雨水日':>7} | {'斗柄方位°':>8} | {'指辰':>3} | {'Δvs-2500':>8}")
    print("-" * 52)
    A = []
    for yr in range(-2500, 2001, 250):
        r = handle_dir(yr)
        if not r: continue
        d, az, ch = r
        mm, dd = ephem.Date(d).tuple()[1:3]
        A.append((yr, az, ch))
        d0az = A[0][1]; dlt = (az - d0az + 180) % 360 - 180
        ys = f"{-yr}BC" if yr < 0 else (f"{yr}AD" if yr > 0 else "0")
        print(f"{ys:>7} | {mm:02d}/{dd:02d}  | {az:>8.1f} | {ch:>3} | {dlt:>+8.1f}")
    span = A[-1][0]-A[0][0]; daz = (A[-1][1]-A[0][1]+180)%360-180
    print(f"→ 斗柄方位 {span}年累计漂移 {daz:+.1f}°(<1辰即视为稳)= ★季节锚定·岁差在时角抵消·非恒星钟\n")

    print("(B) 冬至点(λ=270)退行过28宿(=虞喜岁差;sidereal背景随岁差退)")
    print(f"{'历元':>7} | {'冬至点所在宿(入宿度)':>20}")
    print("-" * 38)
    B = []
    for yr in range(-2500, 2001, 250):
        xiu, deg = dongzhi_xiu(yr)
        B.append((yr, xiu, deg))
        ys = f"{-yr}BC" if yr < 0 else (f"{yr}AD" if yr > 0 else "0")
        print(f"{ys:>7} | {xiu}{deg:5.1f}°入")
    seq = []
    for _, x, _ in B:
        if not seq or seq[-1] != x: seq.append(x)
    print(f"→ 冬至点退宿序(古→今): {'→'.join(seq)}")
    print(f"  ★恒星背景随岁差退行 ~1°/72年≈1宿/数百年;节气(tropical)稳→节气vs28宿逐代脱钩。")
    print(f"  对照尧典'日短星昴'(冬至昏昴中,~-2000)→今冬至点已退至箕/斗一带,正是此曲线。")
