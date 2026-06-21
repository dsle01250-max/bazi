#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
汉书律历志 28宿距度 → qizheng 28距星 全表校验 (hanshu_judu_fulltable_check) v0.1
==============================================================================
源典(in-repo·canonical):《汉书·律历志下》= 书籍/汉书/ch028.txt:289-303
  东方:角12 亢9 氐15 房5 心5 尾18 箕11 =75 | 北方:斗26 牛8 女12 虚10 危17 室16 壁9 =98
  西方:奎16 娄12 胃14 昴11 毕16 觜2 参9 =80 | 南方:井33 鬼4 柳15 星7 张18 翼18 轸17 =112
  合365古度(周天)。三统历(刘歆)用石氏距度=赤道宿度(汉用赤道度)。
做法:取 qizheng_engine.DISTAR 各距星J2000赤经/赤纬→ephem precess到目标历元→
  相邻距星【赤经差ΔRA】=该宿赤道距度(modern°)→换古度(×365.25/360)→对汉书值;扫历元看哪个最合。
  (汉书=赤道距度故比ΔRA不比黄经;qizheng黄经版另作月将/节气用。)
结论(运行即见):看RMS最小的历元=石氏距度最佳拟合期,且远胜现代→qizheng距星表与汉书距度互校。
守悬置(纯天文坐标·不涉占辞)。
"""
import ephem, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qizheng_engine import DISTAR   # [(宿名, 距星, J2000_RA°, J2000_Dec°), ...] 28宿顺序

GU = 365.25 / 360.0   # 古度/现代度 比;  古度 = modern° × GU  (360现代°=365.25古度)

# 汉书律历志距度(古度), 与 DISTAR 同序(角…轸)
HANSHU = [12,9,15,5,5,18,11, 26,8,12,10,17,16,9, 16,12,14,11,16,2,9, 33,4,15,7,18,18,17]

def ra_of_date(ra_j2000, dec_j2000, epoch):
    b = ephem.FixedBody(); b._ra = math.radians(ra_j2000); b._dec = math.radians(dec_j2000)
    b._epoch = ephem.J2000; b.compute(ephem.Date(epoch))
    return math.degrees(float(b.ra)) % 360   # of-date 赤经

def judu_at(epoch):
    ras = [ra_of_date(ra, dec, epoch) for _, _, ra, dec in DISTAR]
    n = len(ras); out = []
    for i in range(n):
        d = (ras[(i+1) % n] - ras[i]) % 360    # 该宿赤道距度(modern°)=到下一距星赤经差
        out.append(d)
    return out

if __name__ == '__main__':
    names = [d[0] for d in DISTAR]
    print("汉书律历志28宿距度 → qizheng距星赤道距度(ΔRA) 全表校验  (距度单位:古度=周天365.25)")
    for epoch, tag in [('-300/4/1','战国-300'), ('-100/4/1','汉初-100'), ('0001/4/1','元始1'), ('2000/1/1','现代2000')]:
        comp = judu_at(epoch)
        comp_gu = [c * GU for c in comp]                 # modern°→古度(×GU)
        diffs = [comp_gu[i] - HANSHU[i] for i in range(28)]
        rms = math.sqrt(sum(d*d for d in diffs) / 28)
        mae = sum(abs(d) for d in diffs) / 28
        print(f"\n=== 历元 {tag} === RMS={rms:.2f}古度  MAE={mae:.2f}古度  Σ算={sum(comp_gu):.1f}(汉书Σ=365)")
        if tag in ('战国-300','现代2000'):
            print("  宿 | 汉书 | qizheng算(古度) | Δ")
            for i in range(28):
                mark = '  ⚠' if abs(diffs[i]) >= 4 else ''
                print(f"  {names[i]} | {HANSHU[i]:>3} | {comp_gu[i]:6.1f} | {diffs[i]:+5.1f}{mark}")
    print("\n→ 取RMS最小历元=石氏距度最佳拟合期;若远胜现代=汉书距度与qizheng距星表(ephem岁差)互校成立。")
    print("  注:大距度宿(井33/斗26)Δ偏大常因距星认定异文(石氏vs今);整体趋势+总和365=系统级互校。")
