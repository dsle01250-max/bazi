#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
历法还原 三步联动 demo (lifa_huanyuan_demo) v0.1
================================================
执行新方向三柱的"下一步"(用户定 1+2+3),全用 ephem 真星历:
  步1 柱A桥接:符天历积日 → JD → 真实日期 → 七政真位(一条龙);并实拍"化曜对真星空免疫"。
  步2 柱B第二遍:化曜 甲→火 等映射,对真位做证伪——同年干跨年/同年跨月,真位散乱而化曜恒定。
  步3 七元甲子配宿/九宫行年 解码:真月所在宿 vs 28日schematic循环漂移;九宫=纯9循环无位置锚。
结论:真星空在"积日→星历"这条A层链里(柱A);化曜/七元甲子/九宫是其上的schematic符号层,
      对真位免疫——它们不编码真星空,符合柱C退化光谱。守§4(真星历)+研究stance。
"""
import sys, math, ephem
sys.path.insert(0, '.')
from fuchanli_jiri import fuchanli_jiri, jiri_to_jd, LIYUAN_JD
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass

ZHI12 = '子丑寅卯辰巳午未申酉戌亥'
XIU28 = '角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸'

def lon_at_jd(body, jd):
    """body=ephem类(如ephem.Mars);返回该JD的地心黄经(度)。"""
    d = ephem.Date(jd - 2415020.0)
    return math.degrees(ephem.Ecliptic(body(d)).lon) % 360

def sign(lon):  # 30°一宫,0°起白羊;返回宫序0-11
    return int(lon // 30)

def xiu_eq(lon):  # 粗略:28等分宿(纯演示schematic宿位,非真距星)
    return XIU28[int(lon // (360/28)) % 28]

def ganzhi_year(Y):  # 公元4=甲子
    g = '甲乙丙丁戊己庚辛壬癸'[(Y-4) % 10]
    z = ZHI12[(Y-4) % 12]
    return g+z

print("="*72)
print("步1 | 柱A桥接:符天历积日 → JD → 真实日期 → 七政真位(一条龙)")
print("="*72)
print(f"历元 积日=0 → JD={LIYUAN_JD} (660-02-15儒略)")
for name, year, k in [("X37绍圣元年", 1094, 2), ("日本天永三年", 1113, -2)]:
    r = fuchanli_jiri(year, k); jd = jiri_to_jd(r['积日'])
    print(f"\n{name}: 积日{r['积日']} → JD{jd}")
    for bn, b in [('太阳', ephem.Sun), ('太阴', ephem.Moon), ('火星', ephem.Mars),
                  ('木星', ephem.Jupiter), ('土星', ephem.Saturn)]:
        lo = lon_at_jd(b, jd)
        print(f"    {bn} 黄经 {lo:6.1f}° (第{sign(lo)}宫, {xiu_eq(lo)}宿)")
print("\n→ 符天历的【干支时间】已还原成【真实星空】(此即真星空之所在=A层链)。")

print("\n"+"="*72)
print("步2 | 柱B第二遍:化曜'甲→火星'对真位的证伪(同年干→真位散乱,化曜恒定)")
print("="*72)
print("化曜:凡甲年,significator=火星。检验各甲年火星真位是否有共性:")
print(f"{'甲年':>8}{'公元':>6}{'火星黄经':>10}{'宫':>4}{'化曜':>6}")
mars_signs = []
for Y in [1864, 1924, 1984, 2044]:        # 皆甲子年(60年隔),化曜皆=火
    jd = ephem.julian_date(ephem.Date((Y, 2, 5)))
    lo = lon_at_jd(ephem.Mars, jd); mars_signs.append(sign(lo))
    print(f"{ganzhi_year(Y):>8}{Y:>6}{lo:>9.1f}°{sign(lo):>4}{'火':>6}")
print(f"→ 四个甲子年火星落宫={mars_signs} (散乱,无共性) 而化曜一律给'火'。")
print("  同一甲子年内跨月再证:")
for mo in [2, 6, 10]:
    jd = ephem.julian_date(ephem.Date((1984, mo, 5)))
    lo = lon_at_jd(ephem.Mars, jd)
    print(f"    1984甲子 {mo:>2}月: 火星{lo:6.1f}° (第{sign(lo)}宫) — 化曜仍=火")
print("→ ★凡改变真星空者(隔60年/隔几月),化曜纹丝不动 → 化曜对真位免疫 → 它不编码真星空。")
print("  (确证柱B第一遍:化曜=符号选择表,非位置星历的可反编译残骸。)")

print("\n"+"="*72)
print("步3 | 七元甲子配宿 / 九宫行年 解码:皆schematic,不锚真位")
print("="*72)
print("3a 七元甲子配宿:配宿按28日一轮的循环推,真月却27.32日返回同一宿 → 必漂移:")
jd0 = ephem.julian_date(ephem.Date((2024, 1, 1)))
m0 = lon_at_jd(ephem.Moon, jd0)
m28 = lon_at_jd(ephem.Moon, jd0 + 28)
print(f"    真月 D日黄经{m0:.1f}°({xiu_eq(m0)}宿) ;  D+28日黄经{m28:.1f}°({xiu_eq(m28)}宿)")
print(f"    28日后真月已多走 {((m28-m0)%360):.1f}° (≈{((m28-m0)%360)/(360/28):.2f}宿) → 不归位")
print("    → schematic '每日进一宿、28日一轮' 与真月(27.32日周期)逐轮漂开 → 配宿不锚真月位。")
print("\n3b 九宫行年:值年曜=年mod9 的纯循环(LCM(60,9)=180年),与该曜真位无关:")
print("    火曜行年每9年复现一次;但火星真位无9年周期(会合2.14年/恒星1.88年):")
for Y in [1980, 1989, 1998]:   # 隔9年
    jd = ephem.julian_date(ephem.Date((Y, 6, 1)))
    lo = lon_at_jd(ephem.Mars, jd)
    print(f"    {Y}(隔9年) 火星真位 {lo:6.1f}°(第{sign(lo)}宫) — 九宫'火曜行年'却每9年同标签")
print("    → 九宫行年=纯9循环符号,不锚真位。")

print("\n"+"="*72)
print("总结:真星空在【积日→星历】这条A层链(柱A已通);化曜/七元甲子配宿/九宫行年")
print("      是其上的schematic符号层,对真位免疫=不编码真星空 → 印证柱C退化光谱。")
print("="*72)
