#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
开元占经「二十八宿古今同异」→ ①古今去极度=岁差实证 ②离群=距星认定异文实锤 (v0.1)
====================================================================================
源典(in-repo):《开元占经》卷六十「二十八宿星座古今同异」(唐·一行/瞿昙悉达实测)
  = 书籍/开元占经/ch1976-1979.txt。逐宿给【距星认定+去极度+旧→今变化注】。

(A) 古今去极度=文献记录的岁差:数处明记「旧去极X度…今测Y度」(旧=石氏古经~战国 / 今=唐麟德~665AD):
    牛 旧106→今110 / 奎 旧77→今70 / 星 旧97→今90 / 尾 旧120→今124(古度=周天365.25)。
    用 ephem 算各距星去极度(=90−dec)古(战国-300/汉-100)vs唐(665)→看是否复现文献旧→今差。
    =唐人实测到的岁差,被现代星历独立印证(且校 qizheng 距星赤纬框架)。

(B) hanshu全表离群(参-4.1/心-2.4)= 距星认定异文实锤:开元占经明记
    心「距前第一星」=心宿一σSco(非qizheng用的αSco/Antares心宿二) /
    参「距中央西星」=参宿一δOri(非qizheng用的ζOri参宿七一带)。
    换石氏距星重算 房/心/觜/参 距度(元始1)→对汉书(房5心5觜2参9)看离群是否收敛。
守悬置§2(纯天文坐标·不涉占辞)。
"""
import ephem, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qizheng_engine import DISTAR
GU = 365.25 / 360.0   # 古度 = 现代° × GU

def npd_gu(ra, dec, epoch):
    b = ephem.FixedBody(); b._ra = math.radians(ra); b._dec = math.radians(dec)
    b._epoch = ephem.J2000; b.compute(ephem.Date(epoch))
    return (90 - math.degrees(float(b.dec))) * GU        # 去极度(古度)
def ra_of(ra, dec, epoch):
    b = ephem.FixedBody(); b._ra = math.radians(ra); b._dec = math.radians(dec)
    b._epoch = ephem.J2000; b.compute(ephem.Date(epoch))
    return math.degrees(float(b.ra)) % 360

D = {n:(ra,dec) for n,_,ra,dec in DISTAR}   # qizheng距星 J2000

# ── (A) 古今去极度=岁差 ───────────────────────────────────────────
# (宿, qizheng距星名, 开元占经旧去极古度, 今去极古度)
GUJIN = [('牛','牛',106,110),('奎','奎',77,70),('星','星',97,90),('尾','尾',120,124)]
print("(A) 开元占经古今去极度 vs ephem岁差  (去极度·古度;旧=石氏古经/今=唐麟德665AD)")
print(f"{'宿':>3} | {'开元旧':>6}{'开元今':>6} | {'ephem古-300':>10}{'ephem汉-100':>10}{'ephem唐665':>10} | 旧→今差(开元/ephem-300→665)")
for xiu, star, jiu, jin in GUJIN:
    ra, dec = D[star]
    e300 = npd_gu(ra, dec, '-300/4/1'); e100 = npd_gu(ra, dec, '-100/4/1'); e665 = npd_gu(ra, dec, '665/4/1')
    print(f"{xiu:>3} | {jiu:>6}{jin:>6} | {e300:>10.1f}{e100:>10.1f}{e665:>10.1f} | 开元{jin-jiu:+d} / ephem{e665-e300:+.1f}")
print("→ 文献'旧→今'去极度变化方向/量级 vs ephem(-300→665)岁差:符则=唐人实测岁差被现代星历印证+校qizheng距星赤纬。\n")

# ── (B) 离群=距星认定异文:换石氏距星重算距度(元始1) ─────────────────
# 石氏(开元占经)距星 J2000:  心宿一σSco / 参宿一δOri(Mintaka)
SIGMA_SCO = (245.297, -25.593)   # 心「距前第一星」=心宿一
DELTA_ORI = (83.002,  -0.299)    # 参「距中央西星」=参宿一(Mintaka)
EP = '0001/4/1'
def judu(a_star, b_star):    # b宿距度 = RA(下一宿距星a) - RA(本宿距星b),元始1
    return ((ra_of(*a_star, EP) - ra_of(*b_star, EP)) % 360) * GU
print("(B) 离群宿换石氏距星重算距度(元始1古度) vs 汉书")
print(f"{'宿':>3} | {'汉书':>4} | {'qizheng距星版':>14} | {'石氏距星版(开元名)':>18}")
rows = [
 ('房', 5, ('房', D['房'], D['心']),     ('房', D['房'], SIGMA_SCO)),   # 房距度=RA(心距星)-RA(房距星);心距星 α→σ
 ('心', 5, ('心', D['心'], D['尾']),     ('心', SIGMA_SCO, D['尾'])),   # 心距度=RA(尾距星)-RA(心距星);心距星 α→σ
 ('觜', 2, ('觜', D['觜'], D['参']),     ('觜', D['觜'], DELTA_ORI)),   # 觜距度=RA(参距星)-RA(觜距星);参距星 ζ→δ
 ('参', 9, ('参', D['参'], D['井']),     ('参', DELTA_ORI, D['井'])),   # 参距度=RA(井距星)-RA(参距星);参距星 ζ→δ
]
for xiu, han, q, s in rows:
    qd = judu(q[2], q[1]); sd = judu(s[2], s[1])
    print(f"{xiu:>3} | {han:>4} | {qd:>14.1f} | {sd:>18.1f}  (Δ汉书 q={qd-han:+.1f} → 石={sd-han:+.1f})")
print("→ 若换石氏距星(心宿一σSco/参宿一δOri)后 距度更近汉书=离群确系距星认定异文(qizheng用今距星·石氏用古距星)。")
