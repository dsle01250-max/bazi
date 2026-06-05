#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 源系统对照生成器①：吠陀 vedic_gen (v0.1, 2026-06-03)
==============================================================
设计规范 Layer0 对照：吠陀(Jyotiṣa)源系统结构盘 —— 用来把"中国弃掉了什么"做成可运行判别器：
  ★ Vimśottarī daśā（行星周期制时法）= 中国四系统**全缺席**的那一项（接续凭证 B+ 判别器）。
  ★ 庙度**印度支**(日10°/木5°/土20°) vs 波希支(日19/木15/土21) = 传承族属基因标记（凭证10§4b）。
  ★ sidereal(Lahiri) + Nakṣatra = 与七政四余"宿度"近、与八字tropical远。

天文(全 ephem 实测 + Lahiri定义，无编造)：
  - ayanāṃśa = 室女角宿距星 Spica(αVir, J2000 RA201.298/Dec-11.161) 之回归黄经 − 180°（Chitrapakṣa/Lahiri定义：Chitra=恒星180°）。
  - sidereal黄经 = 回归黄经 − ayanāṃśa。 Lagna = sidereal上升。 Rāhu=升交点, Ketu=降交点。
研究定位（守 §1/§2）：输出源系统**结构**作中印对照判别器，非命运解读。
依赖：pip install ephem ；同目录 core_frame.py
"""
import ephem, math, datetime
from core_frame import SIGNS, ZHI, zhi_of, sign_of

# Vimśottarī：9主限主 + 年数（合120年），固定顺序
VIM_LORDS = ['Ketu计','Venus金','Sun日','Moon月','Mars火','Rahu罗(升交)','Jupiter木','Saturn土','Mercury水']
VIM_YEARS = [7, 20, 6, 10, 7, 18, 16, 19, 17]   # =120
# 27 Nakṣatra（标准名）。亮星锚处注确证之宿(同距星)；devata基因标记见备忘_28宿Nakshatra。
NAK = ['Ashwini','Bharani','Krittika(昴)','Rohini(毕)','Mrigashira(觜)','Ardra(参)','Punarvasu','Pushya','Ashlesha',
       'Magha(星)','P.Phalguni','U.Phalguni','Hasta','Chitra(角)','Swati','Vishakha','Anuradha','Jyeshtha(心)',
       'Mula','P.Ashadha','U.Ashadha','Shravana','Dhanishta','Shatabhisha(危)','P.Bhadra','U.Bhadra','Revati']
# 庙旺：庙宫7/7(同源,与希腊化同) + 旺exaltation 印度支度数(日10/木5/土20 为族属指纹)
DOM = {'日':[4],'月':[3],'水':[2,5],'金':[1,6],'火':[0,7],'木':[8,11],'土':[9,10]}  # 本宫(星座序)
EXA_SIGN = {'日':0,'月':1,'水':5,'金':11,'火':9,'木':3,'土':6}
EXA_DEG_IN = {'日':10,'月':3,'水':15,'金':27,'火':28,'木':5,'土':20}   # 印度支度数

_SPICA = None
def _spica_lon(ut):
    b = ephem.FixedBody(); b._ra = math.radians(201.298); b._dec = math.radians(-11.161); b._epoch = ephem.J2000
    b.compute(ut); return math.degrees(ephem.Ecliptic(b).lon) % 360
def ayanamsa(ut):
    return (_spica_lon(ut) - 180) % 360

def chart(Y, Mo, D, h, mi, lat, lon, tz):
    ut = datetime.datetime(Y, Mo, D, h, mi) - datetime.timedelta(hours=tz)
    ay = ayanamsa(ut)
    def sid(trop): return (trop - ay) % 360
    def L(b): return math.degrees(ephem.Ecliptic(b(ut)).lon) % 360
    out = [f"=== 吠陀(Jyotiṣa)对照盘[源系统·结构] {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d} lat{lat} lon{lon} tz{tz:+d} ===",
           f"ayanāṃśa(Lahiri/Chitra)= {ay:.2f}°  (sidereal=回归−ayanāṃśa)"]
    out.append(f"{'graha':<4}{'sid黄经°':>9} {'星座(sid)':<7}庙旺(印度支)")
    moon_sid = None
    for p, b in [('日',ephem.Sun),('月',ephem.Moon),('水',ephem.Mercury),('金',ephem.Venus),
                 ('火',ephem.Mars),('木',ephem.Jupiter),('土',ephem.Saturn)]:
        x = sid(L(b)); s = sign_of(x)
        dg = '庙' if s in DOM[p] else ('旺%d°'%EXA_DEG_IN[p] if s == EXA_SIGN[p] else '')
        out.append(f"{p:<4}{x:>9.2f} {SIGNS[s]:<8}{dg}")
        if p == '月': moon_sid = x
    jd = ephem.julian_date(ut); d = jd - 2451545.0
    node = (125.04452 - 0.0529537648 * d) % 360            # 升交点(回归)
    rahu = sid(node); ketu = sid((node + 180) % 360)
    out.append(f"{'Rahu罗':<4}{rahu:>9.2f} {SIGNS[sign_of(rahu)]:<8}(升交点=计Rahu)")
    out.append(f"{'Ketu计':<4}{ketu:>9.2f} {SIGNS[sign_of(ketu)]:<8}(降交点=罗Ketu)")
    # Lagna(sidereal上升)
    obs = ephem.Observer(); obs.lat = str(lat); obs.lon = str(lon); obs.date = ut
    lst = float(obs.sidereal_time()); eps = math.radians(23.4373); phi = math.radians(lat)
    asc_t = math.degrees(math.atan2(math.cos(lst), -(math.sin(lst)*math.cos(eps)+math.tan(phi)*math.sin(eps)))) % 360
    lag = sid(asc_t); out.append(f"Lagna(sid上升) {lag:.2f}° {SIGNS[sign_of(lag)]}")
    # ★ Vimśottarī daśā（中国全弃的行星周期时法）
    span = 360.0 / 27                       # 13°20'
    nak = int(moon_sid // span); frac = (moon_sid % span) / span
    lord0 = nak % 9
    bal = VIM_YEARS[lord0] * (1 - frac)     # 首限剩余年
    out.append(f"★Vimśottarī daśā：月在 Nakṣatra[{nak+1}]{NAK[nak]} → 起限主={VIM_LORDS[lord0]}，首限余 {bal:.1f}年")
    seq, age = [], bal
    for k in range(1, 6):
        li = (lord0 + k) % 9
        seq.append(f"{VIM_LORDS[li]}({VIM_YEARS[li]}y, 至{age:.0f}岁起)")
        age += VIM_YEARS[li]
    out.append("  续大限： " + " → ".join(seq))
    out.append("※ daśā=行星周期制时法，须真行星(月Nakṣatra)起算 → 真行星一弃即无从入；中国四系统全缺此项(判别器)。")
    out.append("★九执历(718)源锚：罗睺=月交点(九执周期6794日,今6798.4) / sidereal+正弦jyā表(R=3438,中国首份三角表) /"
               " 360度·60进 —— 此即本盘印度算法的唐代入华原型(开元占经卷104)；中国大衍历译而未纳=架构借核心本土。详 jiuzhi_九执历.py。")
    return "\n".join(out)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print("[自检] ayanāṃśa 2000-01-01 ≈23.85°(Lahiri):", f"{ayanamsa(datetime.datetime(2000,1,1)):.2f}")
    print("[自检] Vimśottarī 年数和 =", sum(VIM_YEARS), "(应120)")
    print(chart(1990, 6, 15, 12, 0, 39.9, 116.4, 8))
