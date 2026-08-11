#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
"昏"定义 对 斗柄指辰 的定量 (hun_definition_sweep) v0.1
=======================================================
问题:淮南子schematic「雨水→斗柄指寅(ENE 60°)」,但 beidou_precession_drift.py 在
     字面民用昏(太阳-6°)实算得斗柄指【戌】(NW~308°)。差从何来?
做法:固定历元(-100汉初)+地点(登封/阳城)+雨水日,扫"昏"的不同定义
     (太阳俯角0/-6/-12/-18° + 日没后固定钟点1..6h),看斗柄(δ→η差分方位)落哪个辰,
     找令其指寅(60°)的时刻。守悬置(纯天文)。

结论(运行即见):字面昏(太阳-6~-18°)斗柄指戌~亥(NW~N·柄尖低空~6-10°);
     斗柄须到【日没后约4小时(local~21-22h=亥/子时,柄尖升至~23°)】才指寅。
     → "正月昏斗柄指寅"非字面民用昏azimuth,系schematic理想化(斗柄日行一度代太阳·锚节气);
       字面读法落后schematic一个随季节(柄高)变化的时角量,须深夜才追上。
     (登封lon≈113°E,local solar time ≈ UTC+7.5h)

★源典证实(2026-06-21入库后):史记·天官书「用昏建者杓;夜半建者衡;平旦建者魁」=古人
  明知北斗整夜绕极旋转,故按时辰换读不同部位定"建"(昏→斗柄杓/夜半→玉衡/平旦→斗魁)。
  本脚本"昏指戌·须深夜柄才指寅"=正是此结构:昏建只用杓·"斗柄指X定季"是昏-杓这一支的schematic。
  详 备忘/增量备忘_20260621_斗建源典六书入库坐实_史记天官书三建…_Claude-A.md
"""
import ephem, math

ZHI = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
LON_H = 113.02 / 15.0   # 经度时差(h)→近似地方真太阳时

def enu(az, alt):
    ca = math.cos(alt); return (ca*math.sin(az), ca*math.cos(az), math.sin(alt))

def handle(obs):
    b = ephem.star('Megrez'); b.compute(obs)
    t = ephem.star('Alkaid'); t.compute(obs)
    eB, eT = enu(float(b.az), float(b.alt)), enu(float(t.az), float(t.alt))
    az = math.degrees(math.atan2(eT[0]-eB[0], eT[1]-eB[1])) % 360
    return az, ZHI[round(az/30) % 12], math.degrees(float(t.alt))

def yushui_date(year):
    d0 = ephem.Date((year,1,1,0,0,0)); best, bd = 1e9, None
    for k in range(95):
        d = ephem.Date(d0+k); s = math.degrees(float(ephem.Ecliptic(ephem.Sun(d)).lon)) % 360
        if abs((s-330+180)%360-180) < best: best, bd = abs((s-330+180)%360-180), d
    return bd

def lt(d):  # UTC ephem.Date → 近似地方时 HH:MM
    h = (ephem.Date(d).tuple()[3] + ephem.Date(d).tuple()[4]/60.0 + LON_H) % 24
    return f"{int(h):02d}:{int(round((h%1)*60)):02d}"

if __name__ == '__main__':
    YEAR = -100
    bd = yushui_date(YEAR)
    obs = ephem.Observer(); obs.lat = '34.45'; obs.lon = '113.02'
    sun = ephem.Sun()
    print(f"淮南子schematic:雨水→斗柄指【寅】(ENE 60°)。{-YEAR}BC汉初·登封阳城·雨水日:")
    print(f"{'昏定义':16s}{'地方时':>7} {'斗柄方位°':>9} {'辰':>3} {'柄尖高°':>7}")
    for dep in [0, 6, 12, 18]:
        obs.date = bd; obs.horizon = str(-dep)
        try: t = obs.next_setting(sun, use_center=True)
        except Exception: continue
        obs.date = t; az, ch, alt = handle(obs)
        tag = {0:'(地平没)',6:'(民用昏)',12:'(航海昏)',18:'(天文昏)'}[dep]
        print(f"{'太阳-'+str(dep)+'° '+tag:16s}{lt(t):>7} {az:9.1f}{ch:>4}{alt:7.1f}")
    obs.date = bd; obs.horizon = '0'; tset = obs.next_setting(sun, use_center=True)
    for hrs in [1,2,3,4,5,6]:
        obs.date = ephem.Date(tset + hrs*ephem.hour); az, ch, alt = handle(obs)
        star = '  ← 指寅✓' if ch == '寅' else ''
        print(f"{'日没后'+str(hrs)+'小时':16s}{lt(obs.date):>7} {az:9.1f}{ch:>4}{alt:7.1f}{star}")
    print("→ 字面昏指戌~亥(低空);须日没后~4h(亥/子时·柄升高)才指寅 ⇒ '昏建寅'=schematic理想化非字面昏azimuth")
