#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 源系统对照生成器②：西占(希腊化) western_gen (v0.1, 2026-06-03)
========================================================================
设计规范 Layer0 对照：希腊化(Hellenistic)源系统结构盘 —— 判别器可运行化：
  ★ lots（希腊 klēroi / 阿拉伯点：福点 Fortune、精神点 Spirit）= 中国四系统**全弃**项。
  ★ 庙度**波希支**(日19°/木15°/土21°) vs 印度支(日10/木5/土20) = 族属基因标记（凭证10§4b；聿斯经走此支）。
  ★ profection 行年(1宫1年) = 中国**唯一保留并本土化**的时法（→八字大运/紫微大限10年步）；此处作对照。
  ★ sect 昼夜 = 希腊化体系核心、中国未承（另一弃项）。

天文（全 ephem 实测，tropical 回归，无编造）。研究定位（守§1/§2）：输出源系统**结构**作对照判别器，非命运解读。
依赖：pip install ephem ；同目录 core_frame.py
"""
import ephem, math, datetime
from core_frame import SIGNS, ZHI, ascendant, houses, profection, zhi_of, sign_of

DOM = {'日':[4],'月':[3],'水':[2,5],'金':[1,6],'火':[0,7],'木':[8,11],'土':[9,10]}
EXA_SIGN = {'日':0,'月':1,'水':5,'金':11,'火':9,'木':3,'土':6}
EXA_DEG_PO = {'日':19,'月':3,'水':15,'金':27,'火':28,'木':15,'土':21}   # 波斯/希腊支度数

def chart(Y, Mo, D, h, mi, lat, lon, tz, demo_age=30):
    ut = datetime.datetime(Y, Mo, D, h, mi) - datetime.timedelta(hours=tz)
    def L(b): return math.degrees(ephem.Ecliptic(b(ut)).lon) % 360
    pos = {p: L(b) for p, b in [('日',ephem.Sun),('月',ephem.Moon),('水',ephem.Mercury),
            ('金',ephem.Venus),('火',ephem.Mars),('木',ephem.Jupiter),('土',ephem.Saturn)]}
    asc, asc_s = ascendant(Y, Mo, D, h, mi, lat, lon, tz)
    # sect 昼夜：太阳地平高度 >0 = 昼
    obs = ephem.Observer(); obs.lat = str(lat); obs.lon = str(lon); obs.date = ut
    sun = ephem.Sun(obs); day = math.degrees(float(sun.alt)) > 0
    out = [f"=== 西占(希腊化)对照盘[源系统·结构] {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d} lat{lat} lon{lon} tz{tz:+d} ===",
           f"sect 昼夜盘 = {'昼(diurnal)' if day else '夜(nocturnal)'}  (太阳高度{math.degrees(float(sun.alt)):+.1f}°)  tropical回归黄道"]
    out.append(f"{'星':<3}{'黄经°':>8} {'星座':<6}庙旺(波希支)")
    for p in ['日','月','水','金','火','木','土']:
        x = pos[p]; s = sign_of(x)
        dg = '庙' if s in DOM[p] else ('旺%d°'%EXA_DEG_PO[p] if s == EXA_SIGN[p] else '')
        out.append(f"{p:<3}{x:>8.2f} {SIGNS[s]:<7}{dg}")
    out.append(f"上升ASC {asc:.2f}° {SIGNS[asc_s]}  (第一宫起点)")
    # 12 houses (whole-sign) —— 借来横盘架构(中国保留)
    hs = houses(asc_s, 'qizheng')
    out.append("十二宫(whole-sign,借来横盘=中国保留架构)： " +
               " ".join(f"{c['宫']}{c['星座']}" for c in hs[:6]) + " …")
    # ★ lots（中国全弃）
    if day:
        fort = (asc + pos['月'] - pos['日']) % 360; spir = (asc + pos['日'] - pos['月']) % 360
    else:
        fort = (asc + pos['日'] - pos['月']) % 360; spir = (asc + pos['月'] - pos['日']) % 360
    out.append(f"★Lot of Fortune 福点 = {fort:.2f}° {SIGNS[sign_of(fort)]}   (昼:ASC+月−日 / 夜:ASC+日−月)")
    out.append(f"★Lot of Spirit 精神点 = {spir:.2f}° {SIGNS[sign_of(spir)]}   (与福点昼夜互换公式)")
    out.append("  ※ lots=由 ASC±行星弧 推算的虚点群，希腊化/阿拉伯核心技法；中国四系统全弃(判别器)。")
    # profection —— 中国唯一保留并本土化(→大运/大限10年步)
    pr = profection(asc_s, demo_age)
    out.append(f"profection 行年(1宫1年)：{demo_age}岁→小限第{pr['小限宫位']}宫({pr['小限星座']})；"
               f"大限步{pr['大限步']}(10年制)  ←中国保留此项,本土化为八字大运/紫微大限")
    return "\n".join(out)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    # 自检：庙度波希支 vs 印度支 关键差(日19/木15/土21 vs 10/5/20)
    print("[自检] 庙度波希支 日/木/土 =", EXA_DEG_PO['日'], EXA_DEG_PO['木'], EXA_DEG_PO['土'], "(应19/15/21)")
    print(chart(1990, 6, 15, 12, 0, 39.9, 116.4, 8))
