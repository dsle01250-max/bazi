#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
八字四柱 真位锚定 细测 (bazi_zhenwei_test) v0.1  —— 柱C判别器做到八字逐柱/逐字
============================================================================
按"该字安位是否吃真天体位置作输入"拆八字四柱(DE422验):
  年柱:60年计数器(schematic)+ 立春界(吃真太阳·年界);
  月柱:月支=真太阳节气位置(吃真太阳·anchored) / 月干=五虎遁(年干rule);
  日柱:干支=纯60日计数器(完全schematic·无真天体输入·DE:同干支日隔60天真月位全异);
  时柱:时支=真太阳周日时辰(吃真太阳·anchored) / 时干=五鼠遁(日干rule)。
→ 净:八字吃的真天体【仅太阳】(年界/月支节气/时支时辰三处采样)·无月无行星·日柱=自由计数。
依赖 skyfield+de422.bsp + ephem。
"""
import sys, ephem, math
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
from skyfield.api import Loader
LOAD = Loader('.'); EPH = LOAD('de422.bsp'); TS = LOAD.timescale(); EARTH = EPH['earth']
GAN='甲乙丙丁戊己庚辛壬癸'; ZHI='子丑寅卯辰巳午未申酉戌亥'
ZHI_MONTH=['寅','卯','辰','巳','午','未','申','酉','戌','亥','子','丑']  # 节-月支:寅=太阳315°起
SU=['角','亢','氐','房','心','尾','箕','斗','牛','女','虚','危','室','壁','奎','娄','胃','昴','毕','觜','参','井','鬼','柳','星','张','翼','轸']

def sun_lon(jd):
    t=TS.tt_jd(jd); app=EARTH.at(t).observe(EPH['sun']).apparent()
    _,lon,_=app.ecliptic_latlon(epoch=t); return lon.degrees%360
def moon_lon(jd):
    t=TS.tt_jd(jd); app=EARTH.at(t).observe(EPH['moon']).apparent()
    _,lon,_=app.ecliptic_latlon(epoch=t); return lon.degrees%360
def yuezhi_real(jd):  # 真太阳节气位置→月支
    return ZHI_MONTH[int(((sun_lon(jd)-315)%360)//30)]
def ganzhi_day(jd):
    n=(int(jd)+49)%60; return GAN[n%10]+ZHI[n%12]

if __name__=='__main__':
    print("="*72); print("八字四柱 真位锚定细测(柱C·吃真位vs吃rule·DE422)"); print("="*72)

    print("\n① 月支=真太阳节气位置?(吃真太阳→anchored)")
    print(f"   {'公历':<12}{'真太阳黄经':<10}{'→月支(节)':<10}")
    for (Y,Mo,D) in [(1990,2,10),(1990,3,21),(1990,6,15),(1990,9,23),(1990,12,22)]:
        jd=ephem.julian_date(ephem.Date((Y,Mo,D,12,0))); sl=sun_lon(jd); yz=yuezhi_real(jd)
        print(f"   {Y}-{Mo:02d}-{D:02d}   {sl:6.1f}°    {yz}月")
    print("   → 月支=真太阳所在节气30°格(=太阳sign级位置)=【吃真太阳·anchored】(同月将/时支太阳采样)。")

    print("\n② 日柱干支=纯60日计数器?(不吃真位→schematic)")
    print("   找连续两个'甲子日'(隔60天)·看真月位是否同(若异=日柱不锚真天体):")
    jd0=ephem.julian_date(ephem.Date((1990,1,1,12,0)))
    jds=[]; jd=jd0
    while len(jds)<2:
        if ganzhi_day(jd)=='甲子': jds.append(jd)
        jd+=1
    for jd in jds:
        d=ephem.Date(jd-2415020.0); ml=moon_lon(jd); su=SU[int(ml//(360/28))%28]
        print(f"   {str(d).split()[0]:<12} 甲子日  真月黄经{ml:6.1f}°({su}宿)")
    print(f"   → 两甲子日隔{int(jds[1]-jds[0])}天·真月位{moon_lon(jds[0]):.0f}°→{moon_lon(jds[1]):.0f}°(全异)→日柱干支=自由60日计数·【不吃任何真天体】=纯schematic。")

    print("\n③ 四柱逐字判别(吃真位vs吃rule):")
    rows=[("年干支","60年计数器+立春界(吃真太阳·仅年界)","半:界吃太阳·值=计数"),
          ("月支","真太阳节气30°位置","√吃真太阳(anchored)"),
          ("月干","五虎遁(年干rule)","✗rule"),
          ("日干支","纯60日计数器(殷商连续累加)","✗完全schematic(不吃真位)"),
          ("时支","真太阳周日时辰(2hr)","√吃真太阳(anchored)"),
          ("时干","五鼠遁(日干rule)","✗rule")]
    for a,b,c in rows: print(f"   {a:<6}{b:<28}{c}")

    print("\n"+"="*72)
    print("★净判:八字吃的真天体=【仅太阳】(年界+月支节气+时支时辰=三处太阳采样·均锚定);")
    print("  无月、无五星、无四余;日柱=自由60日计数器·干=五虎/五鼠遁rule=schematic。")
    print("  →八字=【太阳采样(年/月/时三尺度)+ 干支schematic计数/遁rule】=run_all'太阳盘'的逐字坐实。")
    print("  接真位锚定谱(§四-quinquies附):八字=半锚(太阳侧真·干支侧虚)·细到字。")
    print("="*72)
