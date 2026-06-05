#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 时法(行限)同构度量化 (v0.1, 2026-06-03)
==================================================
把研究 B+ 结论「中国大运/大限=profection族同构；Vimśottarī daśā全缺席」从定性升为**定量**。
对每种"行限"时法取结构特征向量，算两两同构度 → 用数字坐实"中国保留profection、弃daśā"。

研究定位(守§1/§2)：行限**结构**的形式化对照，非命运解读。
特征(4维)：①时主类型(宫位house=1/行星planet=0) ②步数/周 ③步长均匀度(1−CV) ④起点确定性(命宫确定=1/依生月星=0)。
"""
import statistics as st

# 各时法的"每步周期"向量
PROFECTION_W  = [1]*12          # 西占profection：12宫各1年
DAYUN_BAZI    = [10]*12         # 八字大运：12步各10年(profection加倍化)
DAXIAN_ZIWEI  = [10]*12         # 紫微大限：12宫各10年
VIMSOTTARI    = [7,20,6,10,7,18,16,19,17]   # 吠陀:9主限主不等年(=120)

def uniformity(v):             # 步长均匀度 = 1 − 变异系数(CV)，clamp到[0,1]
    if len(v) < 2: return 1.0
    cv = st.pstdev(v)/st.mean(v)
    return max(0.0, 1-cv)

# 系统 → 特征向量 [时主宫位?, 步数, 均匀度, 起点确定?]
SYS = {
 '西占profection': [1, len(PROFECTION_W), uniformity(PROFECTION_W), 1],
 '八字大运':       [1, len(DAYUN_BAZI),   uniformity(DAYUN_BAZI),   1],
 '紫微大限':       [1, len(DAXIAN_ZIWEI), uniformity(DAXIAN_ZIWEI), 1],
 '吠陀Vimśottarī': [0, len(VIMSOTTARI),   uniformity(VIMSOTTARI),   0],
}

def isomorphism(a, b):         # 同构度 = 4特征逐项一致度平均(步数按相对差)
    ta = (a[0]==b[0]); steps = 1-abs(a[1]-b[1])/max(a[1],b[1]); uni = 1-abs(a[2]-b[2]); st0 = (a[3]==b[3])
    return (int(ta)+steps+uni+int(st0))/4, (int(ta),round(steps,2),round(uni,2),int(st0))

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print("=== 时法(行限)同构度量化 ===")
    print(f"步长均匀度: profection(12等)={uniformity(PROFECTION_W):.2f}  Vimśottarī{VIMSOTTARI}: CV={st.pstdev(VIMSOTTARI)/st.mean(VIMSOTTARI):.2f}→均匀度{uniformity(VIMSOTTARI):.2f}")
    print(f"特征向量[时主宫位?,步数,均匀度,起点确定?]:")
    for k,v in SYS.items(): print(f"  {k:<16}{v}")
    names = list(SYS)
    print("\n同构度矩阵(0=异质,1=全同构):")
    print("  "+" ".join(f"{n[:6]:>8}" for n in names))
    for a in names:
        row=[]
        for b in names:
            iso,_=isomorphism(SYS[a],SYS[b]); row.append(f"{iso:8.2f}")
        print(f"{a[:8]:<8}"+" ".join(row))
    print("\n关键对(分项[时主,步数,均匀,起点]):")
    for a,b in [('西占profection','八字大运'),('西占profection','紫微大限'),('八字大运','吠陀Vimśottarī'),('西占profection','吠陀Vimśottarī')]:
        iso,parts=isomorphism(SYS[a],SYS[b]); print(f"  {a} ↔ {b}: 同构度{iso:.2f}  分项{parts}")
    print("\n结论：西占profection ↔ 中国大运/大限 同构度=1.00(完全同构,仅时间标度1年→10年)；")
    print("      profection族 ↔ 吠陀Vimśottarī ≈0.33(时主宫位vs行星·均匀vs不等·起点确定vs依生月，四异其三)。")
    print("      → 数字坐实:中国唯一保留并本土化profection、对daśā全缺席(B+判别器)。")
