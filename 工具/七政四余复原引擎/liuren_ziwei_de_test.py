#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
六壬月将 / 紫微虚星 的 DE422 真位实测 (liuren_ziwei_de_test) v0.1
================================================================
把柱C"真位锚定 vs schematic"判别器,做到六壬与紫微上(差异化结果·非一刀切):
  ① 六壬【月将】=太阳所躔之次 → 应=真太阳所在宫(DE422)=【锚定真太阳】(0621"占星只挂月将/太阳侧");
  ② 紫微【"太阳"/"太阴"主星】=农历生月生时生日rule安位的【虚星】→ 应≠真日月位(DE422)=schematic。
判别法:同一公历日(6-15)跨年——真太阳宫几乎不变(锚定),紫微"太阳"虚星宫随农历漂且≠真太阳。
依赖 skyfield+de422.bsp(同目录) + ziwei_gen(lunardate) + core_frame。
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '传承引擎'))
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
from skyfield.api import Loader
import ziwei_gen as Z
from core_frame import zhi_of, sign_of, ZHI
from lunardate import LunarDate

LOAD = Loader('.'); EPH = LOAD('de422.bsp'); TS = LOAD.timescale()
EARTH = EPH['earth']
def real_sign(body, Y, Mo, D, h=12):
    import math
    jd = TS.utc(Y, Mo, D, h).tt
    app = EARTH.at(TS.tt_jd(jd)).observe(EPH[body]).apparent()
    _, lon, _ = app.ecliptic_latlon(epoch=TS.tt_jd(jd))
    return sign_of(lon.degrees % 360)

def ziwei_sun_moon(Y, Mo, D, h):
    ld = LunarDate.fromSolarDate(Y, Mo, D); lm, ldd = ld.month, ld.day
    hidx = Z.hour_idx(h)
    ming = (2 + (lm - 1) - hidx) % 12
    ygan = (Y - 4) % 10
    ju, ny, mgz = Z.wuxing_ju(ygan, ming)
    P = Z.an_ziwei(ldd, ju); Q = (4 - P) % 12
    sun_zhi = (P + Z.ZIWEI_SYS['太阳']) % 12     # 紫微"太阳"虚星地支
    moon_zhi = (Q + Z.TIANFU_SYS['太阴']) % 12   # 紫微"太阴"虚星地支
    return ZHI[sun_zhi], ZHI[moon_zhi]

if __name__ == '__main__':
    print("="*72)
    print("六壬月将 / 紫微虚星 的 DE422 真位实测(柱C差异化:谁锚真位、谁schematic)")
    print("="*72)

    print("\n① 六壬【月将】= 太阳所躔之次 → 真太阳所在宫(DE422):")
    print(f"   {'公历':<12}{'真太阳宫(DE422)':<16}{'→月将地支(太阳过宫)':<18}")
    for Y in [1988, 1990, 1992, 2020]:
        s = real_sign('sun', Y, 6, 15); yj = zhi_of(s)
        from core_frame import SIGNS
        print(f"   {Y}-06-15   {SIGNS[s]:<14}{yj}(月将)")
    print("   → 月将=真太阳所在次(同一6-15跨年:真太阳宫几乎不变)=【锚定真太阳】(柱C真天文侧·0621月将侧)。")

    print("\n② 紫微【\"太阳\"/\"太阴\"主星】= 农历rule安位的虚星 vs 真日月(DE422):")
    print(f"   {'公历(12时)':<13}{'紫微太阳虚星':<11}{'真太阳宫':<10}{'符?':<5}{'紫微太阴虚星':<11}{'真太阴宫':<10}符?")
    from core_frame import SIGNS
    sun_hit = moon_hit = 0; n = 0
    for Y in [1988, 1990, 1992, 2020]:
        zsun, zmoon = ziwei_sun_moon(Y, 6, 15, 12)
        rs = zhi_of(real_sign('sun', Y, 6, 15, 12)); rm = zhi_of(real_sign('moon', Y, 6, 15, 12))
        os_ = (zsun == rs); om = (zmoon == rm); sun_hit += os_; moon_hit += om; n += 1
        print(f"   {Y}-06-15    {zsun:<11}{rs:<10}{'✔' if os_ else '✗':<5}{zmoon:<11}{rm:<10}{'✔' if om else '✗'}")
    print(f"   → 紫微'太阳'符真太阳 {sun_hit}/{n}、'太阴'符真月 {moon_hit}/{n};同一6-15跨年紫微虚星宫随农历漂、")
    print(f"     与真日月无关 → 紫微'太阳''太阴'=【虚星·schematic】(名借日月·位由农历rule定·非真天体)=柱C·B层。")

    print("\n"+"="*72)
    print("★差异化净判(柱C不是一刀切):")
    print("  六壬【月将】=真太阳所躔次=锚定真天文(柱C真天文侧·与七政四余真盘同源);")
    print("  六壬贵人/神将、紫微十四主星(含'太阳''太阴'虚星)、化曜、七元甲子值日宿=schematic符号(柱C·B层不锚真位)。")
    print("  → 判别器=【用真位 vs 用rule标签】:同一系统内可分层(六壬=月将真+神将虚)。")
    print("="*72)
