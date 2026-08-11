#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
六壬神将 / 紫微余星 全测 (liuren_ziwei_full_test) v0.1  —— 柱C真位锚定 全层分类
==============================================================================
把柱C判别器(用真位 vs 用rule标签)做到【全部曜/星/神将】:
  ① 紫微全14主星:全=农历(月日时)+五行局 rule安位·无真天体输入 → 14/14 虚星(含名借的太阳/太阴·已DE验0/4);
  ② 六壬:月将=真太阳(锚定·真位输入) vs 贵人(日干rule)+12神将(从贵人rotate)·无真位输入 → schematic。
判别核心=【该件的安位是否吃"真天体位置"作输入】:吃=锚定·不吃(吃干支/农历rule)=schematic。
依赖 skyfield+de422.bsp + ziwei_gen(lunardate) + core_frame。
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '传承引擎'))
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
from skyfield.api import Loader
import ziwei_gen as Z
from core_frame import zhi_of, sign_of, ZHI, SIGNS
from lunardate import LunarDate
LOAD = Loader('.'); EPH = LOAD('de422.bsp'); TS = LOAD.timescale(); EARTH = EPH['earth']

def real_sign(body, Y, Mo, D, h=12):
    jd = TS.utc(Y, Mo, D, h).tt
    app = EARTH.at(TS.tt_jd(jd)).observe(EPH[body]).apparent()
    _, lon, _ = app.ecliptic_latlon(epoch=TS.tt_jd(jd)); return sign_of(lon.degrees % 360)

def ziwei_14(Y, Mo, D, h):
    ld = LunarDate.fromSolarDate(Y, Mo, D); lm, ldd = ld.month, ld.day
    hidx = Z.hour_idx(h); ming = (2 + (lm - 1) - hidx) % 12
    ju, ny, mgz = Z.wuxing_ju((Y - 4) % 10, ming)
    P = Z.an_ziwei(ldd, ju); Q = (4 - P) % 12
    stars = {}
    for nm, off in Z.ZIWEI_SYS.items(): stars[nm] = ZHI[(P + off) % 12]
    for nm, off in Z.TIANFU_SYS.items(): stars[nm] = ZHI[(Q + off) % 12]
    return stars, ZHI[ming], f"{ny}局"

# 六壬 昼天乙贵人(日干→地支·歌诀'甲戊庚牛羊…')+ 12神将顺序(从贵人起)
GUIREN_DAY = {'甲':'丑','戊':'丑','庚':'丑','乙':'子','己':'子','丙':'亥','丁':'酉','壬':'卯','癸':'巳','辛':'午'}
SHEN12 = ['贵人','螣蛇','朱雀','六合','勾陈','青龙','天空','白虎','太常','玄武','太阴','天后']
GAN='甲乙丙丁戊己庚辛壬癸'
def ganzhi_day(Y,M,D):
    import ephem; n=(int(ephem.julian_date(ephem.Date((Y,M,D,12,0))))+49)%60
    return GAN[n%10]

if __name__ == '__main__':
    print("="*74); print("六壬神将 / 紫微余星 全测(柱C真位锚定·全层分类)"); print("="*74)
    Y,Mo,D,h = 1990,6,15,12

    print(f"\n① 紫微全14主星(生 {Y}-{Mo}-{D} {h}时):")
    stars, ming, ju = ziwei_14(Y,Mo,D,h)
    print(f"   命宫={ming} {ju}。十四主星地支(全由农历月日时+五行局rule定·无真天体输入):")
    order = ['紫微','天机','太阳','武曲','天同','廉贞','天府','太阴','贪狼','巨门','天相','天梁','七杀','破军']
    print("   " + " ".join(f"{nm}{stars[nm]}" for nm in order))
    rs, rm = zhi_of(real_sign('sun',Y,Mo,D,h)), zhi_of(real_sign('moon',Y,Mo,D,h))
    print(f"   真太阳={rs} 真月={rm};紫微'太阳'={stars['太阳']}('{'✔' if stars['太阳']==rs else '✗'}') 紫微'太阴'={stars['太阴']}('{'✔' if stars['太阴']==rm else '✗'}')")
    print(f"   → 14主星无一吃真天体位置(仅2个名借日月·DE验0/4)→ 紫微=14/14虚星(柱C·B层schematic)。")

    print(f"\n② 六壬(日干={ganzhi_day(Y,Mo,D)}·{Y}-{Mo}-{D}):")
    gd = ganzhi_day(Y,Mo,D); gr = GUIREN_DAY[gd]
    ss = real_sign('sun',Y,Mo,D,h)
    print(f"   月将 = 太阳所躔之次 = 真太阳所在宫({SIGNS[ss]}/{zhi_of(ss)}) → 【吃真太阳位置=锚定真天文·A】")
    print(f"   昼天乙贵人 = 日干({gd})→{gr} → 【吃日干rule·无真位输入=schematic】")
    print(f"   12神将(从贵人{gr}起顺布12支):" )
    gi = ZHI.index(gr)
    print("     " + " ".join(f"{ZHI[(gi+i)%12]}{SHEN12[i]}" for i in range(12)))
    print(f"   → 神将全由贵人(日干)rotate·无真天体输入=schematic;六壬=【月将真(1层)+贵人神将虚】分层。")

    print("\n"+"="*74)
    print("★全测净判(判别核心=安位是否吃'真天体位置'作输入):")
    print("  锚定真天文(吃真位):七政四余/西占/吠陀真行星·六壬月将(真太阳)·八字节气太阳;")
    print("  schematic(吃干支/农历rule·不吃真位):紫微14主星(虚星·含名借太阳太阴0/4)·化曜·七元甲子值日宿·")
    print("    九宫行年·六壬贵人+12神将。→ 柱C真位锚定谱·全层确证。")
    print("="*74)
