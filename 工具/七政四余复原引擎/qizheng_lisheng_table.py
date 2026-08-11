#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
七政四余 现代立成表生成器 (qizheng_lisheng_table) v0.1  —— "查表还原真实星空"成品
=================================================================================
用 JPL DE422(真值·已对账≤1.4′)生成任意年代的【七政四余 立成表】:逐旬/逐日列
七政(日月五星)+四余(罗计孛)的 of-date 黄经 + 度级宿位。=现代版、精确到角分的"立成历"
——把"积日→精确时间→确定性查表→真实星空"做成一张可直接翻的表。
紫炁=无对应天体(A级)→ 缺。罗计孛=平根线性(任意历元准)。七政=DE422真值。
依赖:skyfield + de422.bsp(同目录) + ephem(距星宿度) + qizheng_engine(distar/xiu/dignity)。
用法:python qizheng_lisheng_table.py [起始JD] [天数] [步长日]  (默认:符天历历元/一年/逐旬)
"""
import sys, math, ephem, csv
sys.path.insert(0, '.')
import qizheng_engine as Q
from fuchanli_jiri import LIYUAN_JD
from skyfield.api import Loader
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass

LOAD = Loader('.')
EPH = LOAD('de422.bsp')
TS = LOAD.timescale()
EARTH = EPH['earth']
BODIES = [('日','sun'),('月','moon'),('水','mercury'),('金','venus'),
          ('火','mars'),('木','jupiter barycenter'),('土','saturn barycenter')]

def de_lon(name, jd):
    try: t = TS.ut1_jd(jd)
    except Exception: t = TS.tt_jd(jd)
    app = EARTH.at(t).observe(EPH[name]).apparent()
    lat, lon, dist = app.ecliptic_latlon(epoch=t)
    return lon.degrees % 360

# 命宫=真实地平上升点(需地点+时刻);默认唐都长安,of-date黄赤交角(古代正确)
CHANGAN = (34.27, 108.95)   # 长安 lat,lon
def asc_lon(jd, lat=CHANGAN[0], lon=CHANGAN[1]):
    obs = ephem.Observer(); obs.lat = str(lat); obs.lon = str(lon)
    obs.date = ephem.Date(jd - 2415020.0)
    lst = float(obs.sidereal_time())                       # of-date 视恒星时(rad)
    T = (jd - 2451545.0) / 36525.0
    eps = math.radians(23.439291 - 0.0130042 * T)          # of-date 黄赤交角(660≈23.61°)
    phi = math.radians(lat)
    return math.degrees(math.atan2(math.cos(lst),
            -(math.sin(lst)*math.cos(eps) + math.tan(phi)*math.sin(eps)))) % 360

def siyu(jd):  # 罗(降交)计(升交)孛(远地) 平根, of-date
    d = jd - 2451545.0
    node = (125.04452 - 0.0529537648*d) % 360
    return [('计', node), ('罗', (node+180)%360), ('孛', ((83.3532465+0.1114040803*d)+180)%360)]

def gen(start_jd, days, step):
    rows = []
    jd = start_jd
    while jd <= start_jd + days:
        ut = ephem.Date(jd - 2415020.0)
        dl = Q.distar_lons(ut)
        c = TS.tt_jd(jd).utc                          # 手动格式化(支持公元前·strftime不支持负年)
        greg = f"{int(c[0]):+05d}-{int(c[1]):02d}-{int(c[2]):02d}"  # proleptic Gregorian
        cells = []
        for p, dn in BODIES:
            x = de_lon(dn, jd); cells.append((p, x, Q.xiu(x, dl)))
        for p, v in siyu(jd):
            cells.append((p, v, Q.xiu(v, dl)))
        a = asc_lon(jd); cells.append(('命', a, Q.xiu(a, dl)))   # 命宫(上升)·长安·该日同一时刻
        rows.append((jd, greg, cells))
        jd += step
    return rows

if __name__ == '__main__':
    start = float(sys.argv[1]) if len(sys.argv) > 1 else float(LIYUAN_JD)
    days  = int(sys.argv[2]) if len(sys.argv) > 2 else 365
    step  = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    rows = gen(start, days, step)

    out_csv = f'立成_七政四余_DE422_起JD{int(start)}_逐{step}日_{len(rows)}行.csv'
    with open(out_csv, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        hdr = ['JD', '公历(proleptic)']
        for p, _ in BODIES: hdr += [f'{p}黄经', f'{p}宿']
        for p in ('计','罗','孛'): hdr += [f'{p}黄经', f'{p}宿']
        hdr += ['命宫黄经', '命宫宿']
        w.writerow(hdr)
        for jd, greg, cells in rows:
            r = [f'{jd:.0f}', greg]
            for p, x, xu in cells: r += [f'{x:.2f}', xu]
            w.writerow(r)

    print(f"=== 七政四余 现代立成表(DE422·of-date·宿度)  起JD{start:.0f} {rows[0][1]} 逐{step}日×{len(rows)}行 ===")
    print(f"(紫炁=无天体缺;罗计孛=平根;七政=DE422真值≤1.4′;命宫=上升·长安·该日同一时刻·of-dateε·随时辰变。CSV全精度→ {out_csv})\n")
    print(f"{'公历':<12}" + "".join(f"{p:>8}" for p,_ in BODIES) + "  四余+命宫(宿)")
    for jd, greg, cells in rows[:8]:   # 预览前8行
        line = f"{greg:<12}" + "".join(f"{c[2]:>8}" for c in cells[:7])
        tail = " ".join(f"{c[0]}{c[2]}" for c in cells[7:])
        print(line + "  " + tail)
    print(f"... 共{len(rows)}行(余见CSV)")
