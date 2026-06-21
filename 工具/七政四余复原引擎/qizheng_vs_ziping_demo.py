#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
七政四余(HARD) vs 子平四柱(SOFT) 同一命主对盘 demo (v0.1)
==========================================================
同一出生时刻,两支命理各算什么:
  - 七政四余 = qizheng_engine.chart:实测【真行星位置/宫/庙旺/宿/真命宫上升】=HARD positional(可对天验证);
  - 子平四柱 = 本脚本:【年月日时干支 + 月令 + 日元 + 十神】=SOFT(干支token+五行生克·无真行星·跑循环群)。
演示本会话裁决:子平=horoscopic功能集最本土化终态(SOFT极·位置核剥离)/七政四余=保真位置(HARD极)。
守悬置§2(只输出天文/历法/符号事实,不judge命运)。依赖 ephem + 同目录 qizheng_engine.py。
"""
import ephem, math, os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qizheng_engine as qz

GAN = ['甲','乙','丙','丁','戊','己','庚','辛','壬','癸']
ZHI = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
GAN_WX = ['木','木','火','火','土','土','金','金','水','水']   # 干→五行
GAN_YY = ['阳','阴','阳','阴','阳','阴','阳','阴','阳','阴']   # 干→阴阳
SHENG = {'木':'火','火':'土','土':'金','金':'水','水':'木'}    # 我生
KE    = {'木':'土','土':'水','水':'火','火':'金','金':'木'}    # 我克

def jdn_local_noon(Y,Mo,D,tz):
    ut = ephem.Date((Y,Mo,D,12,0,0)) - tz/24.0      # 当地正午→UT
    return int(math.floor(qz_jd(ut)+0.5))
def qz_jd(d): return ephem.julian_date(d)
def sun_lon(Y,Mo,D,h,mi,tz):
    ut = ephem.Date((Y,Mo,D,h,mi,0)) - tz/24.0
    return math.degrees(float(ephem.Ecliptic(ephem.Sun(ut)).lon)) % 360

def shishen(rigan, x):
    """十神:日元rigan(干index) 对 干x(index)"""
    dwx, dyy = GAN_WX[rigan], GAN_YY[rigan]
    xwx, xyy = GAN_WX[x], GAN_YY[x]
    same = (dyy == xyy)
    if xwx == dwx:      return '比肩' if same else '劫财'
    if SHENG[dwx]==xwx: return '食神' if same else '伤官'   # 我生
    if KE[dwx]==xwx:    return '偏财' if same else '正财'   # 我克
    if KE[xwx]==dwx:    return '七杀' if same else '正官'   # 克我
    if SHENG[xwx]==dwx: return '偏印' if same else '正印'   # 生我
    return '?'

def bazi(Y,Mo,D,h,mi,tz):
    lam = sun_lon(Y,Mo,D,h,mi,tz)
    # 年柱(立春边界近似:此处用公历年·6月例无歧义)
    yg = (Y-4)%10; yz=(Y-4)%12
    # 月柱:月支=节-based月建(正月建寅 λ∈[315,345));月干=五虎遁
    mb = int(((lam-315)%360)//30); mz=(2+mb)%12
    yin_gan = (2 + 2*(yg%5))%10                       # 寅月干(五虎遁)
    mg = (yin_gan + mb)%10
    # 日柱:JDN→干支(校准 2000-01-07=甲子)
    jdn = jdn_local_noon(Y,Mo,D,tz); dgz=(jdn+49)%60
    dg = dgz%10; dz=dgz%12
    # 时柱:时支=2h段(23-1子);时干=五鼠遁(日干→子时干)
    hh=(h + (1 if mi>=60 else 0))%24
    hz = ((hh+1)//2)%12
    zi_gan = (2*(dg%5))%10
    tg = (zi_gan + hz)%10
    return lam,(yg,yz),(mg,mz),(dg,dz),(tg,hz)

def fmt(g,z): return GAN[g]+ZHI[z]

if __name__=='__main__':
    Y,Mo,D,h,mi,lat,lon,tz = 1990,6,15,12,0,39.9,116.4,8
    print("="*70)
    print(f"同一命主对盘 demo  {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d}  北京({lat},{lon}) tz{tz:+d}")
    print("="*70)

    print("\n【七政四余 = HARD(真天象采样·可对天验证)】")
    print(qz.chart(Y,Mo,D,h,mi,lat,lon,tz))

    print("\n【子平四柱 = SOFT(干支token+五行生克·无真行星)】")
    lam,(yg,yz),(mg,mz),(dg,dz),(tg,hz) = bazi(Y,Mo,D,h,mi,tz)
    pillars=[('年',yg,yz),('月',mg,mz),('日',dg,dz),('时',tg,hz)]
    print(f"太阳黄经λ={lam:.2f}°(只此一点·=月柱节气帧·子平全部天文输入)")
    print("  柱   干支   干五行阴阳   十神(对日元)")
    for nm,g,z in pillars:
        ss = '日元(我)' if nm=='日' else shishen(dg,g)
        print(f"  {nm}   {fmt(g,z)}   {GAN_WX[g]}{GAN_YY[g]}        {ss}")
    print(f"  日元 = {GAN[dg]}({GAN_WX[dg]}{GAN_YY[dg]}) = 命主/自我(∥horoscopic命主·re-key到日干)")
    print(f"  月令 = {ZHI[mz]}月(={['正','二','三','四','五','六','七','八','九','十','冬','腊'][(mz-2)%12]}月建)→司令分野定当令干(本气土=土王四季18日)")
    print("  说明:子平不算真行星/真黄道宫/真命宫度数;命宫公式≡Lagna但退化边缘;")
    print("       全部'天文'=月柱节气帧(λ一点)+日柱干支纪日(ℤ60计数·与太阳脱钩)。")

    print("\n【对比】")
    print("  七政四余:7真行星+四余 各有 黄经/宫/庙旺度/入宿度 + 真命宫上升 = HARD(本会话距度校~1古度)")
    print("  子平四柱:4组干支token + 十神(五行生克) + 月令司令(土王四季) = SOFT(位置核剥离·跑循环群)")
    print("  →同一birth:七政四余落在【真天球】,子平落在【干支/五行符号循环群】=HARD极 vs SOFT极。")
