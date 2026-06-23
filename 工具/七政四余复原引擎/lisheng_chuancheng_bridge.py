#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
立成 → 传承引擎 桥接 (lisheng_chuancheng_bridge) v0.1
====================================================
把"立成真位(DE422·已对账≤1.4′)"接进传承引擎:同一【真实星空】喂进 T1-T8 架构,
并排出 西占/吠陀(源) + 七政四余/八字/紫微(中国化三)。
=演示"真实星空(立成A层)→ 借来架构 × 留-弃-填 → 各符号系统"全链,且可跨年代(符天历时代亦可)。
注:传承引擎天文层=qizheng_engine(ephem·已经 J2000 古代框架修复 epoch=ut),
   与 DE422 立成实测一致(≤1.4′)→ 传承引擎天文底=DE-validated。
用法:python lisheng_chuancheng_bridge.py [Y Mo D h mi lat lon tz]  缺省=符天历时代 660-03-21 长安
依赖:../传承引擎 + 同目录 qizheng_engine;de422.bsp(可选·仅立成真位行用)。
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '传承引擎'))
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
import run_all

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 8:
        Y,Mo,D,h,mi = map(int, a[:5]); lat,lon = float(a[5]),float(a[6]); tz=int(a[7])
    else:
        Y,Mo,D,h,mi,lat,lon,tz = 660,3,21,12,0, 34.27,108.95, 7   # 符天历时代·长安
    print("【立成→传承引擎 桥接】真实星空(DE422验·≤1.4′)→ 借来架构 × 留弃填 → 各系统")
    print(f"输入:{Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d} 长安(lat{lat} lon{lon} tz+{tz})  ←符天历时代,验古代历元三化可跑\n")
    run_all.run(Y, Mo, D, h, mi, lat, lon, tz, '男')
    print("\n→ 桥接义:立成(柱A·DE422真位)=此盘'真行星'层的真值底;传承引擎把同一真实星空")
    print("  按 T1-T8 留-弃-填,生成 七政四余(留真行星)/八字(弃换节气干支)/紫微(弃换农历虚星)。")
    print("  跨年代:换输入年份即出该年代真盘三化(岁差宿度自动随历元·见 lisheng_batch 多年代立成)。")
