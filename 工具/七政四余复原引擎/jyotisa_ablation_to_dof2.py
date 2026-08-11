#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jyotiṣa 消融到 DoF=2 jyotisa_ablation_to_dof2 (2026-08-10, Claude-A)
====================================================================
用户命题的直接实验:把 Jyotiṣa 按 DoF 压缩阶梯**逐级消融**,
看 (1) 哪些模块死掉 (2) 判别力掉多少 (3) 压到 DoF=2 时剩下的东西
**是否真的等于八字的 DoF=2 剩余物**——即"互证源头"的实测版。

★守 §5:同 DoF 下的**功能趋同=物理强制的平行预期,不报同源**;
   本实验的目标是找**同 DoF 下的【任意选择】差异**(=可定级的分歧/同源信号)。
★守 §2#1:只产结构/判别力统计,非命运解读;样本为**均匀历元网格**,非活人生辰。

依赖:pyephem 4.2.1。
"""
import ephem, math
from collections import Counter

BODIES = ['Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn']

def ayanamsa(jd):
    T=(jd-2451545.0)/365.25
    return 23.85 + T*(50.29/3600.0)

def sid_lon(name, jd):
    d = ephem.Date(jd-2415020.0); b=getattr(ephem,name)(); b.compute(d)
    return (math.degrees(ephem.Ecliptic(b, epoch=d).lon) - ayanamsa(jd)) % 360.0

def hour_angle_deg(jd, lon):
    """Geocentric solar hour angle; local longitude matters, latitude does not."""
    o=ephem.Observer(); o.lon=str(lon); o.date=ephem.Date(jd-2415020.0)
    s=ephem.Sun(); s.compute(o.date)
    lst=float(o.sidereal_time())
    return (math.degrees(lst - float(s.ra))) % 360.0

def lagna_sid(jd, lat, lon):
    o=ephem.Observer(); o.lat=str(lat); o.lon=str(lon); o.date=ephem.Date(jd-2415020.0)
    lst=float(o.sidereal_time()); eps=math.radians(23.4392911)
    asc=math.atan2(math.cos(lst), -(math.sin(lst)*math.cos(eps)
        + math.tan(math.radians(lat))*math.sin(eps)))
    return (math.degrees(asc) - ayanamsa(jd)) % 360.0

def shizhi(jd, lat, lon):
    """八字时支:由地方太阳时(时角)十二等分。★不依赖纬度。"""
    ha = hour_angle_deg(jd, lon)
    return int(((ha+180.0) % 360.0)//30)

# ---------------- 各消融档的签名 ----------------
def sig_dof8(jd, lat, lon):
    s = tuple(int(sid_lon(b,jd)//30) for b in BODIES)
    return s + (int(lagna_sid(jd,lat,lon)//30), int(sid_lon('Moon',jd)//(360/27)))

def sig_dof3(jd, lat, lon):
    """丢五星真位:剩 日 + 月(相位) + Lagna"""
    ls=sid_lon('Sun',jd); lm=sid_lon('Moon',jd)
    psi=(lm-ls)%360
    return (int(ls//30), int(psi//30), int(lagna_sid(jd,lat,lon)//30))

def sig_dof2_jyo(jd, lat, lon):
    """★Jyotiṣa 压到 DoF=2:只剩 太阳所在宫 + Lagna(=太阳时角的纬度依赖变换)"""
    return (int(sid_lon('Sun',jd)//30), int(lagna_sid(jd,lat,lon)//30))

def sig_dof2_bazi(jd, lat, lon):
    """★八字 DoF=2:月支(=太阳所在宫) + 时支(=时角十二分·不依赖纬度)"""
    return (int(sid_lon('Sun',jd)//30), shizhi(jd,lat,lon))

def sig_dof1(jd, lat, lon):
    return (int(sid_lon('Sun',jd)//30),)

MODULES = [('太阳Rāśi/月令','λ☉',  ['DoF8','DoF3','DoF2','DoF1']),
           ('Lagna/命宫','时角+纬度',['DoF8','DoF3','DoF2']),
           ('昼夜Natonnata','时角',  ['DoF8','DoF3','DoF2']),
           ('Pakṣa月相/农历日','ψ',  ['DoF8','DoF3']),
           ('Nakṣatra月宿','λ☾',    ['DoF8']),
           ('Vimśottarī起运','λ☾',  ['DoF8']),
           ('五星Rāśi/庙旺','五星λ',  ['DoF8']),
           ('Dispositor网络','五星λ', ['DoF8']),
           ('Drishti/Yoga','五星λ',  ['DoF8'])]

def main():
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    lat, lon = 34.27, 108.95           # 长安
    # 均匀历元网格:一年内每 3.7 天 × 一日内 5 个时刻(避开整点共振)
    jds=[2451545.0 + d*3.7 + h*0.19 for d in range(99) for h in range(5)]

    print('='*78)
    print('Jyotiṣa 消融到 DoF=2 —— 逐级压缩的模块存活 / 判别力 / 与八字剩余物比对')
    print('样本 %d 个历元(一年网格 × 日内5时刻),地点 lat%.2f lon%.2f' % (len(jds),lat,lon))
    print('='*78)

    # ---- 1. 判别力(可区分状态数) ----
    print('\n【1】判别力:各档在同一样本集上产生多少个互异签名')
    levels=[('DoF8 全盘',sig_dof8),('DoF3 丢五星',sig_dof3),
            ('DoF2 Jyotiṣa',sig_dof2_jyo),('DoF2 八字',sig_dof2_bazi),('DoF1 三柱式',sig_dof1)]
    counts={}
    for nm,fn in levels:
        c=len(set(fn(j,lat,lon) for j in jds)); counts[nm]=c
        print('   %-14s 互异签名 = %4d / %d 样本   (信息量 log2=%.1f bit)'
              % (nm, c, len(jds), math.log2(c)))
    print('   ⇒ 压缩代价:DoF8→DoF2 判别力 %d → %d(降至 %.1f%%)'
          % (counts['DoF8 全盘'],counts['DoF2 Jyotiṣa'],
             100.0*counts['DoF2 Jyotiṣa']/counts['DoF8 全盘']))

    # ---- 2. 模块存活表 ----
    print('\n【2】模块存活(× = 该档已无输入可算)')
    print('   %-18s %-10s %-6s %-6s %-6s %-6s' % ('模块','所需输入','DoF8','DoF3','DoF2','DoF1'))
    for nm,inp,alive in MODULES:
        row=''.join('  %-6s'%('✓' if L in alive else '×') for L in ['DoF8','DoF3','DoF2','DoF1'])
        print('   %-18s %-10s%s' % (nm,inp,row))

    # ---- 3. ★同 DoF=2:Jyotiṣa 剩余物 vs 八字剩余物 ----
    print('\n【3】★同为 DoF=2 时,两侧剩下的东西是否相同?')
    same=sum(1 for j in jds if sig_dof2_jyo(j,lat,lon)==sig_dof2_bazi(j,lat,lon))
    print('   第一分量(太阳所在宫 vs 月支):**同一个量**(都=λ☉的30°量化)')
    print('   第二分量(Lagna vs 时支):签名完全相同的样本 = %d/%d (%.1f%%)'
          % (same,len(jds),100.0*same/len(jds)))
    print('   状态空间大小:Jyotiṣa DoF2 = 12×12 = 144 ; 八字 DoF2 = 12×12 = 144  → **相同**')

    # ---- 4. ★关键分歧:纬度依赖性(★必须全网格统计,单历元欠功效) ----
    print('\n【4】★关键分歧(§5③ 任意选择对撞):第二分量对【纬度】是否敏感?')
    lats=[0,10,20,30,40,50,60]
    nL=nS=0; maxspread=0.0
    for jd in jds:
        Ls=[int(lagna_sid(jd,la,lon)//30) for la in lats]
        Ss=[shizhi(jd,la,lon) for la in lats]
        if len(set(Ls))>1: nL+=1
        if len(set(Ss))>1: nS+=1
        degs=[lagna_sid(jd,la,lon) for la in lats]
        sp=max(degs)-min(degs)
        if sp<180: maxspread=max(maxspread,sp)     # 排除跨0°回绕
    print('   全网格统计(%d 历元 × 纬度 0–60°N):' % len(jds))
    print('     Lagna宫 因纬度而改变的历元 = %d/%d (%.1f%%)' % (nL,len(jds),100.0*nL/len(jds)))
    print('     时支    因纬度而改变的历元 = %d/%d (%.1f%%)' % (nS,len(jds),100.0*nS/len(jds)))
    print('     Lagna 黄经因纬度的最大跨度 = %.2f°' % maxspread)
    print('   ★ Jyotiṣa 第二分量【强烈依赖纬度】;八字第二分量【完全不依赖纬度】。')
    print('   〔方法论注:此项必须全网格统计。单一历元会欠功效——上升点在某些时刻')
    print('    恰好远离宫界,纬度改变不越界,单点看会误得"不依赖纬度"的假阴性。〕')

    print('\n' + '='*78)
    print('★结论')
    print('='*78)
    print("""  (a) 消融可行:Jyotiṣa 能一路压到 DoF=2 仍然运转,但 9 个模块中 6 个死亡
      (Nakṣatra/Vimśottarī/五星Rāśi/Dispositor/Drishti-Yoga/Pakṣa 全部失去输入),
      仅剩"太阳所在宫 + Lagna + 昼夜"三件。
  (b) 判别力代价已量化(见【1】):DoF8→DoF2 互异签名大幅塌缩。
  (c) ★同 DoF=2 时两侧状态空间**同为 144**、第一分量**同为 λ☉ 的 30° 量化**
      —— 这是**物理强制的平行预期,不报同源**(§5①)。
  (d) ★★真正的信息在**分歧**处:第二分量的任意选择不同——
      Jyotiṣa 选 **Lagna(依赖纬度的地平几何)**,八字选 **时支(不依赖纬度的时角十二分)**。
      两者都从"日内相位"出发,却做了**不同的符号化选择**;若同源,没有理由在
      如此基本的一步上分道。⇒ 支持**独立发展**(与七七续"六壬做差/子平做并列"同向)。
  (e) 诚实补注:八字并非完全不用地平几何——它把**命宫**(=真上升,依赖纬度)
      保留为**辅助件**,而不是四柱之一。即两侧都知道地平上升,
      但**放在系统中的位置不同**(主干 vs 辅助)——这是比"有/无"更细的分歧刻画。""")

if __name__ == '__main__':
    main()
