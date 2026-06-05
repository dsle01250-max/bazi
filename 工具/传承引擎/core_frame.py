#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 共享架构层 core_frame (v0.1, 2026-06-03)
====================================================
"借来的横盘占星架构" —— 七政四余化/八字化/紫微化 三生成器共用的底座。
对应 设计规范_传承引擎v0.1.md 的 T1(命宫=上升) + T2(12宫→地支) + T4(profection行限)。

研究定位（守 CLAUDE.md §1/§2）：本模块只产出**架构层结构**（上升点/宫位/行年），
是历史传承重建的几何骨架，**非命运解读**。庙旺/真行星/虚星/干支等"填充"在各生成器里，不在此。

证据级：
  - 命宫=真实地平上升点：A（凭证·命宫=上升；与 qizheng_engine v0.2 同式，1990样例 asc=171.67 室女巳 已验）
  - 12宫=借来横盘 whole-sign：A(框架外来)/B(逐宫义)；house→sign 采希腊化-吠陀整宫制(命宫整宿为第一宫，黄道顺行)
  - profection 行年：B+（1宫1年；大运/大限=10年/步；渊海子平ch056 / 聿斯经"一岁一宫移"）

依赖：pip install ephem
"""
import ephem, math, datetime

SIGNS = ['白羊','金牛','双子','巨蟹','狮子','室女','天秤','天蝎','人马','摩羯','宝瓶','双鱼']
ZHI   = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']

# 12宫名（house 1..12）。两系统宫名序不同 —— 本身是"借来12宫架构"的本土分化事实。
# 七政四余：张果星宗 ch014 逐宫标题序。
HOUSE_NAMES_QIZHENG = ['命宫','财帛','兄弟','田宅','男女','奴仆',
                       '妻妾','疾厄','迁移','官禄','福德','相貌']
# 紫微：紫微全书通行十二宫序（命起，序固定）。
HOUSE_NAMES_ZIWEI   = ['命宫','兄弟','夫妻','子女','财帛','疾厄',
                       '迁移','奴仆','官禄','田宅','福德','父母']

def sign_of(lon):           # 黄经° → 星座序(0白羊..11双鱼)
    return int(lon % 360 // 30)

def zhi_of(sign):           # 星座序 → 地支(太阳过宫：白羊=戌)。与 qizheng_engine 同式。
    return ZHI[(10 - sign) % 12]

def ascendant(Y, Mo, D, h, mi, lat, lon, tz):
    """T1 命宫=真实地平上升点。返回 (asc_lon°, asc_sign)。与 qizheng_engine v0.2 同算法。"""
    ut = datetime.datetime(Y, Mo, D, h, mi) - datetime.timedelta(hours=tz)
    obs = ephem.Observer(); obs.lat = str(lat); obs.lon = str(lon); obs.date = ut
    lst = float(obs.sidereal_time()); eps = math.radians(23.4373); phi = math.radians(lat)
    asc = math.degrees(math.atan2(math.cos(lst),
            -(math.sin(lst) * math.cos(eps) + math.tan(phi) * math.sin(eps)))) % 360
    return asc, sign_of(asc)

def houses(asc_sign, system='qizheng'):
    """T2 借来整宫制(whole-sign)：第1宫=命宫所在整星座，黄道顺行排12宫。
    返回 [{宫,宫名,星座,星座序,地支}]。system='qizheng'|'ziwei' 决定宫名序。"""
    names = HOUSE_NAMES_ZIWEI if system == 'ziwei' else HOUSE_NAMES_QIZHENG
    out = []
    for i in range(12):
        s = (asc_sign + i) % 12        # whole-sign: 命宫=asc星座, 顺行
        out.append({'宫': i + 1, '宫名': names[i], '星座': SIGNS[s],
                    '星座序': s, '地支': zhi_of(s)})
    return out

def profection(asc_sign, age):
    """T4 行年 profection：虚岁 age(1起)。小运/小限=1宫1年；大运/大限=10年/步。
    返回 {小限宫位, 小限星座/地支, 大限步(0起), 大限宫位}。"""
    age = max(1, int(age))
    n_small = (age - 1) % 12                 # 小限走过的宫数
    n_big   = ((age - 1) // 10) % 12         # 大限步(10年/步)
    s_small = (asc_sign + n_small) % 12
    s_big   = (asc_sign + n_big) % 12
    return {'虚岁': age,
            '小限宫位': n_small + 1, '小限星座': SIGNS[s_small], '小限地支': zhi_of(s_small),
            '大限步': n_big, '大限宫位': n_big + 1, '大限星座': SIGNS[s_big], '大限地支': zhi_of(s_big)}

if __name__ == '__main__':
    # 自检：1990-06-15 12:00 北京，命宫应=171.67 室女(巳)（同 qizheng_engine v0.2）
    asc, s = ascendant(1990, 6, 15, 12, 0, 39.9, 116.4, 8)
    print(f"命宫(真实上升)= {asc:.2f}° {SIGNS[s]} {zhi_of(s)}")
    print("十二宫(七政四余序):")
    for hcell in houses(s, 'qizheng'):
        print(f"  {hcell['宫']:>2} {hcell['宫名']} : {hcell['星座']}({hcell['地支']})")
    print("行年示例 虚岁10:", profection(s, 10))
