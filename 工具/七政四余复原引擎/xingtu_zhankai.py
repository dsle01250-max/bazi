#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
星图展开 (xingtu_zhankai) v0.1  ——  把干支「年月日时」展开回真天空
===================================================================
用途：给定时刻+地点，用现代星历(ephem)实算并并排展示同一十二支载体环上的【两套反向系统】：
  ① 月建系统(北斗侧)：节气月建(节-based) + 实测北斗斗柄(摇光η UMa)昏指方位 ≈ anti-sun
  ② 月将系统(太阳侧)：太阳所躔之次/宫(中气-based 太阳过宫=真黄道实躔)
  并算 ③ 命宫(真实上升=月将加时) —— 外来 horoscopic 占星附加的接缝。

研究定位：纯【天文/历法复原】，守 CLAUDE.md §1/§2(悬置灵验)：只输出天空坐标，不涉吉凶。
  接 工具/七政四余复原引擎/qizheng_engine.py(同款上升几何、同 ZHI/SIGNS)。

要点(可对天验证)：
  - 月建(节)随年推进顺行 寅→卯→辰…(北斗=恒星天左旋)
  - 月将(中气)随年推进逆退 亥→戌→酉…(太阳=黄道右转)
  → 两者在同一支环上【反向】，镜像于子午轴；差约15°(节/中气前半月窗六合不成立)。
  - 北斗斗柄昏指 ≈ 太阳的对点(anti-sun)：北斗=anti-solar 绕极钟，给的是 circumpolar 指向，
    不在黄道上、给不出黄道宫位与上升 → 占星只能挂在太阳/月将侧(见备忘 20260621)。
  - ★实测斗柄昏指在【固定节气】下 ≈ 岁差稳定(4500年漂<1°,见 beidou_precession_drift.py 实算反证):
    斗建=季节钟(锚太阳),岁差在固定季节的时角里基本抵消 → 这正是斗建能给历法当稳定月标几千年的原因。
    (订正旧注"斗柄随岁差漂移"。)真正的岁差漂移住在【恒星背景】=冬至点退行过28宿(虚→女→牛→斗→箕→尾)。

依赖：pip install ephem
"""
import ephem, math, datetime

ZHI   = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
SIGNS = ['白羊','金牛','双子','巨蟹','狮子','室女','天秤','天蝎','人马','摩羯','宝瓶','双鱼']
# 十二次(月将系统刻度) + 六壬十二将名，按 sign bin b=floor(λ/30) 排：b0=白羊段
CI    = ['降娄','大梁','实沈','鹑首','鹑火','鹑尾','寿星','大火','析木','星纪','玄枵','娵訾']
JIANG = ['河魁','从魁','传送','小吉','胜光','太乙','天罡','太冲','功曹','大吉','神后','登明']

def sgn(x):  return int(x % 360 // 30)
def zhi(s):  return ZHI[(10 - s) % 12]          # sign→地支(同 qizheng_engine)

def yuejiang(lam):
    """月将(太阳侧, 中气-based 太阳过宫)：太阳黄经λ → (次, 月将名, 宫, 地支)"""
    b = sgn(lam)
    return CI[b], JIANG[b], SIGNS[b], zhi(b)

def yuejian(lam):
    """月建(北斗侧, 节-based 斗建)：太阳黄经λ → 月建地支(正月建寅 λ∈[315,345))"""
    b2 = int(((lam - 315) % 360) // 30)         # 立春315°→寅
    return ZHI[(2 + b2) % 12]

LIUHE = {'子':'丑','丑':'子','寅':'亥','亥':'寅','卯':'戌','戌':'卯',
         '辰':'酉','酉':'辰','巳':'申','申':'巳','午':'未','未':'午'}

def ascendant(ut, lat, lon):
    """命宫(真实上升)=月将加时，几何同 qizheng_engine.chart"""
    obs = ephem.Observer(); obs.lat = str(lat); obs.lon = str(lon); obs.date = ut
    lst = float(obs.sidereal_time()); eps = math.radians(23.4373); phi = math.radians(lat)
    asc = math.degrees(math.atan2(math.cos(lst),
            -(math.sin(lst)*math.cos(eps) + math.tan(phi)*math.sin(eps)))) % 360
    return asc

def beidou_handle(ut, lat, lon):
    """实测北斗斗柄昏指：取当晚民用昏(太阳-6°)时 摇光(η UMa, Alkaid=斗柄尖)方位 + 太阳方位。
       返回 (昏时刻, 斗柄方位°, 斗柄所指辰, 太阳方位°, anti-sun辰)；夜不没/极区异常返 None。"""
    obs = ephem.Observer(); obs.lat = str(lat); obs.lon = str(lon)
    obs.date = ut; obs.horizon = '-6'
    sun = ephem.Sun()
    try:
        dusk = obs.next_setting(sun, use_center=True)   # 该日正午后的民用昏
    except (ephem.AlwaysUpError, ephem.NeverUpError):
        return None
    obs.date = dusk
    sun.compute(obs); az_sun = math.degrees(float(sun.az))
    alk = ephem.star('Alkaid'); alk.compute(obs); az_h = math.degrees(float(alk.az))
    chen = lambda az: ZHI[round(az / 30.0) % 12]        # 方位→辰(子=北0°,卯=东90°,午=南180°,酉=西270°)
    return dusk, az_h, chen(az_h), az_sun, chen((az_sun + 180) % 360)

def zhankai(Y, Mo, D, h, mi, lat, lon, tz):
    ut  = datetime.datetime(Y, Mo, D, h, mi) - datetime.timedelta(hours=tz)
    lam = math.degrees(ephem.Ecliptic(ephem.Sun(ut)).lon) % 360
    jian = yuejian(lam)
    ci, jiang, gong, jiang_zhi = yuejiang(lam)
    asc = ascendant(ut, lat, lon)
    bd  = beidou_handle(ut, lat, lon)

    L = []
    L.append(f"=== 星图展开  {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d}  lat{lat} lon{lon} tz{tz:+d} ===")
    L.append(f"太阳黄经 λ = {lam:.2f}°")
    L.append("")
    L.append(f"① 月建系统(北斗侧, 恒星天左旋, 节-based)")
    L.append(f"   节气月建 = {jian}  (正月建寅顺行 寅→卯→辰)")
    if bd:
        dusk, azh, ch_h, azs, ch_anti = bd
        L.append(f"   实测斗柄(摇光η UMa)昏指 = 方位{azh:6.1f}° → 辰[{ch_h}]   "
                 f"(昏 {ephem.localtime(dusk).strftime('%H:%M')})")
        L.append(f"   太阳方位{azs:6.1f}° → 其对点 anti-sun → 辰[{ch_anti}]   "
                 f"※北斗≈anti-solar绕极钟; 斗柄昏指在固定节气下≈季节稳定(非随岁差漂,见 beidou_precession_drift.py)")
    else:
        L.append(f"   实测斗柄: 该纬该夜北斗不没/无昏 → 略")
    L.append("")
    L.append(f"② 月将系统(太阳侧, 黄道右转, 中气-based 太阳过宫)")
    L.append(f"   太阳所躔次 = {ci}  月将名[{jiang}]  宫={gong}  地支 = {jiang_zhi}  "
             f"(逆退 亥→戌→酉, =太阳真黄道实躔)")
    L.append("")
    he = (LIUHE.get(jian) == jiang_zhi)
    off = (ZHI.index(jiang_zhi) - ZHI.index(jian)) % 12
    L.append(f"★反向校验(同一支环两读)")
    L.append(f"   月建[{jian}](北斗/节, 顺)  vs  月将[{jiang_zhi}](太阳/中气, 逆)  "
             f"→ 六合? {'是 ✓(中气后稳态)' if he else '否 ✗(节→中气前半月错位窗)'}")
    L.append("")
    s = sgn(asc)
    L.append(f"③ 命宫(真实上升 = 月将加时 = 占星附加缝)")
    L.append(f"   上升 asc = {asc:.2f}° → 宫={SIGNS[s]}  地支={zhi(s)}   "
             f"(外来 horoscopic 命宫/十二宫沿此太阳侧管接入; 北斗侧给不出上升)")
    return "\n".join(L)

if __name__ == '__main__':
    # 演示时刻(北京 tz+8)：今日(错位窗) / 谷雨后(六合稳态) / 立春后(错位窗) / 引擎样例盘(交叉验证)
    print(zhankai(2026, 6, 21, 12, 0, 39.9, 116.4, 8)); print()   # 芒种后~夏至前=前半错位窗
    print(zhankai(2026, 4, 25, 12, 0, 39.9, 116.4, 8)); print()   # 谷雨(4/20中气)后=六合稳态(辰酉合)
    print(zhankai(2026, 2, 10, 12, 0, 39.9, 116.4, 8)); print()   # 立春(2/4)后~雨水(2/18)前=前半窗
    print(zhankai(1990, 6, 15, 12, 0, 39.9, 116.4, 8))            # =qizheng_engine样例,上升交叉验证
