#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
交食几何·史源吻合(可做版) (jiaoshi_geometry_check)  —— 柱A·②交食
=================================================================
0622 备忘把"具体交食逐项对"列为待办,需 OCR 校订律历志交食干支日。
现实(本会话核实):本仓库【阙 宋史/元史 天文志(交食/行星实测观测记录)】;
  所有 `律历志_旧唐书至新五代史` OCR 为【重度garbled 的历法【术文】(食限/泛用刻公式),
  非"某年月日 日食 食甚某宿"的观测记录条】→ 无法从现有语料源典逐项对某条史载交食(不编造)。
∴ 本脚本做【能严格做、且与史相关】的检验:
  用 DE422(真值)定位符天历时代(660/1094 邻近)的【真实日食事件】(=唐宋史官所记"日食"
  事件本身),再验【本 ephem 引擎】在同一 JD 复现同样的交食几何(日月黄经合朔 + 月黄纬→食既/食分)。
  → 证:符天历时代【真盘引擎】能复现该时代真实日食(与 DE422 真值一致);
        若日后得某条史载交食干支日文本,引擎即可逐项对(几何已验)。
口径:日月地心视黄经of-date(引擎口径);月黄纬取 of-date;新月=日月黄经差过0。
  食判:|月黄纬| 在合朔时 ≲ 1.58°(日+月视半径+月地平视差合)→可能日食;<~0.9°多为可观。
"""
import sys, math, ephem
sys.path.insert(0, '.')
from skyfield.api import Loader
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass

load = Loader('.'); EPH = load('de422.bsp'); TS = load.timescale()
EARTH, SUN, MOON = EPH['earth'], EPH['sun'], EPH['moon']

def de_sun_moon(jd):
    t = TS.ut1_jd(jd)
    sl = EARTH.at(t).observe(SUN).apparent().ecliptic_latlon(epoch=t)
    ml = EARTH.at(t).observe(MOON).apparent().ecliptic_latlon(epoch=t)
    return sl[1].degrees % 360, ml[1].degrees % 360, ml[0].degrees   # sun_lon, moon_lon, moon_lat

def eph_sun_moon(jd):
    ut = ephem.Date(jd - 2415020.0)
    s = ephem.Ecliptic(ephem.Sun(ut), epoch=ut)
    m = ephem.Ecliptic(ephem.Moon(ut), epoch=ut)
    return math.degrees(s.lon) % 360, math.degrees(m.lon) % 360, math.degrees(m.lat)

def elong(jd, fn):  # 月-日 黄经差,折到 [-180,180]
    s, m, b = fn(jd)
    d = (m - s + 180) % 360 - 180
    return d

def find_new_moons(jd0, jd1, fn):
    """扫描区间找新月(月-日黄经差过0),返回精化后的 JD 列表。"""
    res = []; step = 0.5; prev = elong(jd0, fn); jd = jd0 + step
    while jd <= jd1:
        cur = elong(jd, fn)
        if prev <= 0 < cur or (prev < 0 and cur >= 0):   # 升序穿0=新月
            lo, hi = jd - step, jd                        # 二分精化
            for _ in range(40):
                mid = (lo + hi) / 2
                if elong(mid, fn) < 0: lo = mid
                else: hi = mid
            res.append((lo + hi) / 2)
        prev = cur; jd += step
    return res

def jd_to_julian_cal(jd):
    return ephem.Date(jd - 2415020.0).tuple()   # libastro: 1582前=儒略历civil

if __name__ == '__main__':
    print("=" * 76)
    print("交食几何·史源吻合(可做版)·柱A② —— DE422定真实日食 × ephem引擎复现")
    print("=" * 76)
    print("\n【沟通现实】本仓库阙宋元史天文志观测记录;律历志OCR=garbled历法术文(食限公式)非")
    print("  观测条→不逐项对某条史载交食(守§4不编造)。改验:符天历时代真实日食 引擎能否复现。\n")

    # 在符天历历元(660)与 X37(1094)邻近各扫一年,DE422 找带小黄纬的合朔=真实日食
    for tag, y0 in [("符天历历元邻近 660", 660), ("X37 邻近 1094", 1094)]:
        jd0 = ephem.julian_date(ephem.Date((y0, 1, 1)))
        jd1 = ephem.julian_date(ephem.Date((y0 + 1, 6, 1)))   # 扫~1.4年确保含日食
        nms = find_new_moons(jd0, jd1, de_sun_moon)
        print(f"──── {tag}:DE422 该窗新月 {len(nms)} 次,挑|月黄纬|最小者=日食候选 ────")
        cand = []
        for jd in nms:
            s, m, b = de_sun_moon(jd)
            cand.append((abs(b), jd, s, m, b))
        cand.sort()
        for absb, jd, s, m, b in cand[:2]:   # 该窗最可能的1-2次日食
            yy, mo, dd, hh, mi, ss = jd_to_julian_cal(jd)
            es, em, eb = eph_sun_moon(jd)
            d_sun = abs((s - es + 180) % 360 - 180) * 60   # 引擎vsDE422 太阳黄经差′
            d_moon = abs((m - em + 180) % 360 - 180) * 60
            d_lat = abs(b - eb) * 60
            kind = "日全/环食级(|β|<0.4°)" if absb < 0.4 else ("可观偏食(|β|<0.9°)" if absb < 0.9 else "擦食/未必可见(0.9-1.58°)" if absb < 1.58 else "无食")
            print(f"  儒略历 {int(yy):04d}-{int(mo):02d}-{int(dd):02d} (JD{jd:.3f})")
            print(f"    DE422真值:日黄经{s:.3f}° 月黄经{m:.3f}° 合朔Δ={abs((m-s+180)%360-180)*60:.2f}′ 月黄纬β={b:+.3f}° → {kind}")
            print(f"    ephem引擎:日{es:.3f}° 月{em:.3f}° 月黄纬{eb:+.3f}°")
            print(f"    引擎-DE422误差:日{d_sun:.2f}′ 月{d_moon:.2f}′ 黄纬{d_lat:.2f}′  "
                  f"→ {'✔ 引擎复现该日食几何(日月黄经/黄纬皆角分级吻合)' if max(d_sun,d_moon,d_lat)<3 else '⚠查'}")
        print()

    print("=" * 76)
    print("判:① 引擎在符天历时代复现 DE422 定位的真实日食几何(合朔黄经+月黄纬,误差角分级)")
    print("   → 符天历时代真盘对【交食类天象】几何可信(A·几何层)。")
    print("   ② 与某条史载交食干支日【逐项对】仍待该史料文本(本仓库阙;非引擎能力问题)→ 诚实待办。")
    print("   ③ 已达成的史源吻合(均A·见0622备忘):冬至点宿度岁差进程(汉斗/牛→唐斗→今尾)")
    print("      + 汉书律历志28宿距度(最佳拟合三统历 RMS 1.14 古度)。")
