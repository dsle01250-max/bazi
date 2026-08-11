#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 统一 CLI run_all (v0.1, 2026-06-03)
==============================================
设计规范 §7.6：一次输入(年月日时+经纬+时区+性别) → 七政四余化 / 八字化 / 紫微化
三化结构并排 + 源典校验报告。**同一架构三填充**的并排演示。

守 §1/§2：输出结构/架构事实，非命运解读。
用法：python run_all.py [Y Mo D h mi lat lon tz 性别]   缺省=1990-06-15 12:00 北京 男
依赖：同目录 bazi_gen/ziwei_gen/core_frame/validator + ../七政四余复原引擎/qizheng_engine.py
"""
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '七政四余复原引擎'))

import qizheng_engine as qz
import bazi_gen as bz
import ziwei_gen as zw
import vedic_gen as vd
import western_gen as ws

def run(Y, Mo, D, h, mi, lat, lon, tz, gender='男'):
    bar = "═" * 72
    print(bar)
    print(f"传承引擎 五系统对照  {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d}  lat{lat} lon{lon} tz{tz:+d}  {gender}")
    print("（源系统2 + 中国化3；皆输出结构，非解读）")
    print(bar)
    print("\n────── 源系统（对照·被中国化的输入）──────")
    print("\n〖源A · 西占(希腊化)〗tropical + 12宫 + 庙度波希支 + lots + profection + sect")
    print(ws.chart(Y, Mo, D, h, mi, lat, lon, tz))
    print("\n〖源B · 吠陀(Jyotiṣa)〗sidereal/Nakṣatra + 庙度印度支 + ★Vimśottarī daśā")
    print(vd.chart(Y, Mo, D, h, mi, lat, lon, tz))
    print("\n────── 中国化（同一借来架构 × 三种留-弃-填）──────")
    print("\n〖化1 · 七政四余化〗留真行星+dignity+宿度（最浅）")
    print(qz.chart(Y, Mo, D, h, mi, lat, lon, tz))
    print("\n〖化2 · 八字化〗弃真行星+dasha，节气真太阳+干支四柱（太阳盘）")
    print(bz.bazi(Y, Mo, D, h, mi, lat, lon, tz, gender))
    print("\n〖化3 · 紫微化〗弃真行星，农历朔望+北斗虚星（月亮盘）")
    print(zw.chart(Y, Mo, D, h, mi, lat, lon, tz, gender))
    print("\n" + bar + "\n判别器对照（基因标记：留√/弃✗/改⊙）")
    print(bar)
    rows = [
        ("维度",          "西占",   "吠陀",   "七政四余", "八字",   "紫微"),
        ("真行星",        "√",      "√",      "√留",     "✗弃",    "✗弃"),
        ("真位锚定(柱C·DE验)","√真位","√真位", "√真位+宿","⊙真太阳/节气","✗虚星(农历0/4)"),
        ("命宫=上升(T1)", "√",      "√Lagna", "√",       "√边缘",  "√农历式"),
        ("12宫houses(T2)","√",      "√",      "√",       "✗四柱",  "√"),
        ("profection行限","√行年",  "✗",      "⊙限度",   "⊙大运10y","⊙大限10y"),
        ("daśā行星周期",  "✗",      "★√",     "✗",       "✗",      "✗"),
        ("lots阿拉伯点",  "★√",     "(parts)","✗",       "✗",      "✗"),
        ("庙度支",        "波希19", "印度10", "庙宫(波希)","五行旺衰","虚星"),
        ("黄道框架",      "tropical","sid",   "宿度+节气","节气trop","农历朔望"),
    ]
    import unicodedata
    def wl(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in str(s))
    def wpad(s, w): return str(s) + ' ' * max(0, w - wl(s))
    nc = len(rows[0]); colw = [max(wl(r[i]) for r in rows) + 2 for i in range(nc)]
    for r in rows:
        print("  " + "".join(wpad(c, colw[i]) for i, c in enumerate(r)))
    print(bar)
    print("读法：★=源系统独有且中国全弃的判别器(daśā/lots)；profection是中国唯一保留(⊙本土化10年步)；")
    print("      庙度波希19 vs 印度10 = 传承族属指纹；真行星'留(七四)→弃(八字紫微)'=中国化深浅轴。")
    print("      ★真位锚定(柱C·DE422实测)：西占/吠陀/七政四余=真行星黄经(≤1.4′);八字=真太阳(节气)·干支=schematic;")
    print("        紫微'太阳/太阴'=虚星(农历rule安位·DE验0/4符真日月);判别法=【用真位 vs 用rule标签】(详 liuren_ziwei_de_test.py)。")
    print(bar)

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 8:
        Y,Mo,D,h,mi = map(int, a[:5]); lat,lon = float(a[5]),float(a[6]); tz=int(a[7])
        gender = a[8] if len(a) > 8 else '男'
        run(Y,Mo,D,h,mi,lat,lon,tz,gender)
    else:
        run(1990, 6, 15, 12, 0, 39.9, 116.4, 8, '男')
