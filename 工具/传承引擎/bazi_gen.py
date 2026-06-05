#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 八字化生成器 bazi_gen (v0.1, 2026-06-03)
====================================================
设计规范 §4 生成器2：八字化 = 借来架构(命宫/十二宫/profection) × 填充{节气真太阳(tropical)+
干支四柱+五行旺衰+(神煞略)} − 弃{真行星 + 行星daśā}。

研究定位（守 CLAUDE.md §1/§2）：本生成器产出**八字的结构**(四柱/旺衰/大运/命宫)，
用于回比源典验证"传承转换语法"(T4 profection / T5 tropical / T6 弃真行星 / T7 本土符号)；
**非命运解读**，不对个体断吉凶。

四柱算法与源典/可核验锚：
  - 年柱：立春(太阳黄经315°,ephem实算)分界；1984=甲子年(通行锚)。
  - 月柱：12节(太阳每30°,ephem)定月支；五虎遁(年干→寅月干)定月干。
  - 日柱：干支序=(JDN+49)%60，锚 2000-01-01(JDN2451545)=戊午(序54)；__main__双自检。
  - 时柱：地支按时辰；五鼠遁(日干→子时干)定时干。
  - 旺衰：日主五行按月令(当令五行)取 旺/相/休/囚/死。
依赖：pip install ephem ；同目录 core_frame.py
"""
import ephem, math, datetime
from core_frame import SIGNS, ZHI, ascendant, houses, profection, zhi_of, sign_of

GAN   = ['甲','乙','丙','丁','戊','己','庚','辛','壬','癸']
ZHI12 = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
WX_GAN = {'甲':'木','乙':'木','丙':'火','丁':'火','戊':'土','己':'土','庚':'金','辛':'金','壬':'水','癸':'水'}
SHENG = {'木':'火','火':'土','土':'金','金':'水','水':'木'}   # 生
KE    = {'木':'土','土':'水','水':'火','火':'金','金':'木'}   # 克

def jdn(Y, Mo, D):
    a = (14 - Mo)//12; y = Y + 4800 - a; m = Mo + 12*a - 3
    return D + (153*m+2)//5 + 365*y + y//4 - y//100 + y//400 - 32045

def sun_lon(ut):
    return math.degrees(ephem.Ecliptic(ephem.Sun(ut)).lon) % 360

def _ut(Y, Mo, D, h, mi, tz):
    return datetime.datetime(Y, Mo, D, h, mi) - datetime.timedelta(hours=tz)

def day_pillar(Y, Mo, D):
    idx = (jdn(Y, Mo, D) + 49) % 60
    return GAN[idx % 10] + ZHI12[idx % 12], idx

def year_pillar(Y, Mo, sl):
    # 立春(315°)分界：1月属上年；2月按太阳黄经≥315判；3-12月属本年。
    gz = Y
    if Mo == 1:                gz = Y - 1
    elif Mo == 2 and sl < 315: gz = Y - 1
    idx = (gz - 1984) % 60
    return GAN[idx % 10] + ZHI12[idx % 12], idx, gz

def month_pillar(sl, year_gan_idx):
    k = int(((sl - 315) % 360) // 30)          # 0=寅月,1=卯月,...
    br = (2 + k) % 12                           # 月支(寅=2)
    yin_gan = ((year_gan_idx % 5) * 2 + 2) % 10 # 五虎遁:年干→寅月干
    mg = (yin_gan + k) % 10
    return GAN[mg] + ZHI12[br], mg, br

def hour_pillar(h, day_gan_idx):
    hb = ((h + 1) // 2) % 12                    # 子=23-1
    zi_gan = ((day_gan_idx % 5) * 2) % 10       # 五鼠遁:日干→子时干
    hg = (zi_gan + hb) % 10
    return GAN[hg] + ZHI12[hb], hg, hb

def month_element(br):                          # 月令当令五行
    if br in (2,3): return '木'                  # 寅卯
    if br in (5,6): return '火'                  # 巳午
    if br in (8,9): return '金'                  # 申酉
    if br in (11,0): return '水'                 # 亥子
    return '土'                                  # 辰戌丑未(四季)

def wang_shuai(day_gan, br):                     # 日主旺衰(旺相休囚死)
    me = WX_GAN[day_gan]; ling = month_element(br)
    if me == ling:        return '旺'
    if SHENG[ling] == me: return '相'            # 令生我
    if SHENG[me] == ling: return '休'            # 我生令
    if KE[me] == ling:    return '囚'            # 我克令
    return '死'                                  # 令克我

def bazi(Y, Mo, D, h, mi, lat, lon, tz, gender='男'):
    ut = _ut(Y, Mo, D, h, mi, tz)
    sl = sun_lon(ut)
    yp, yi, gzY = year_pillar(Y, Mo, sl)
    mp, mgi, br = month_pillar(sl, yi % 10)
    dp, di = day_pillar(Y, Mo, D)
    hp, hgi, hb = hour_pillar(h, di % 10)
    day_gan = GAN[di % 10]
    asc, asc_s = ascendant(Y, Mo, D, h, mi, lat, lon, tz)
    # 大运:月柱起,阳年男/阴年女顺行,余逆;10年/步(profection族,本土干支实现);起运岁简标3*岁/此处略)
    yang = (yi % 10) % 2 == 0
    forward = (yang and gender == '男') or ((not yang) and gender == '女')
    seq = []
    m60 = next(x for x in range(60) if x % 10 == mgi and x % 12 == br)  # 月柱60序
    for step in range(1, 9):
        j = (m60 + step) % 60 if forward else (m60 - step) % 60
        seq.append(GAN[j % 10] + ZHI12[j % 12])
    out = []
    out.append(f"=== 八字化结构盘(架构层·非解读) {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d} {gender} lat{lat} lon{lon} tz{tz:+d} ===")
    out.append(f"四柱：年{yp}  月{mp}  日{dp}  时{hp}    (日主={day_gan}·{WX_GAN[day_gan]})")
    out.append(f"月令：{ZHI12[br]}月·当令{month_element(br)} → 日主旺衰={wang_shuai(day_gan, br)}  (太阳黄经{sl:.2f}°,节气定月)")
    out.append(f"命宫(=真实上升,架构外来 T1)：{asc:.2f}° {SIGNS[asc_s]}({zhi_of(asc_s)})")
    out.append(f"大运(profection族·10年/步·{'顺' if forward else '逆'}行,本土干支实现 T4)：{' '.join(seq)}")
    out.append("※ 弃真行星+行星dasha(T6/T4)；天文只在命宫(上升)与节气真太阳侧，干支/旺衰为本土符号层。")
    return "\n".join(out)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    # —— 自检1：日柱锚 2000-01-01 = 戊午；星期六(JDN校验) ——
    dp, di = day_pillar(2000, 1, 1)
    wk = jdn(2000,1,1) % 7   # 0=周一
    print(f"[自检] 2000-01-01 日柱={dp} (应戊午)  weekday={'一二三四五六日'[wk]} (应六)")
    # —— 自检2：完整八字 1990-06-15 12:00 北京(研究样例) ——
    print(bazi(1990, 6, 15, 12, 0, 39.9, 116.4, 8, '男'))
