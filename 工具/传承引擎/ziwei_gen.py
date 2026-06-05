#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 紫微化生成器 ziwei_gen (v0.1, 2026-06-03)
====================================================
设计规范 §4 生成器3：紫微化 = 借来架构(命宫/十二宫) × 填充{农历朔望(T8) +
拱极北斗南斗虚星安位(T6) + 干支} − 弃{真行星(T6)}。

研究定位（守 CLAUDE.md §1/§2）：产出**紫微盘的结构**(命宫/五行局/十四主星虚星安位/大限)，
回比源典 紫微全书 验证传承转换语法；**非命运解读**，不对个体断吉凶。

全部安星算法=紫微全书一手（章节标注）：
  - 定命宫/身宫：ch060「寅起正月顺数生月，生月宫起子时逆数生时安命、顺安身」。
  - 五虎遁(命宫干)：ch062「甲己丙寅…戊癸甲寅」。 纳音→五行局：ch063 六十甲子纳音歌。
  - 起紫微：由 5 局初一锚(水二丑/木三辰/金四亥/土五午/火六酉，研究已验)反推、与 ch060「火局初一在酉」一致；__main__自检5局全中。
  - 十四主星：ch064「紫微天机逆行旁，隔一阳武天同当，又隔二位廉贞地…天府太阴与贪狼…七杀空三破军位」。
  - 十二宫逆布：ch061「男女俱从逆转…一命宫二兄弟三妻妾…」。
依赖：pip install ephem lunardate ；同目录 core_frame.py + bazi_gen.py
"""
from lunardate import LunarDate
from core_frame import SIGNS, ZHI, ascendant, zhi_of, sign_of
from bazi_gen import GAN, ZHI12

# 十二宫逆布名序（ch061，用全书原名"妻妾"）
GONG12 = ['命宫','兄弟','妻妾','子女','财帛','疾厄','迁移','奴仆','官禄','田宅','福德','父母']
# 十四主星相对偏移（ch064）。紫微系=相对紫微(逆/负)；天府系=相对天府(顺/正)。
ZIWEI_SYS  = {'紫微':0,'天机':-1,'太阳':-3,'武曲':-4,'天同':-5,'廉贞':-8}
TIANFU_SYS = {'天府':0,'太阴':1,'贪狼':2,'巨门':3,'天相':4,'天梁':5,'七杀':6,'破军':10}
# 六十甲子纳音 五行（ch063，30对，按60序//2 取）
NAYIN5 = ['金','火','木','土','金','火','水','土','金','木','水','土','火','木','水',
          '金','火','木','土','金','火','水','土','金','木','水','土','火','木','水']
JU_OF = {'水':2,'木':3,'金':4,'土':5,'火':6}    # 纳音五行 → 五行局数

def hour_idx(h):                      # 时辰地支序(子=0；23、0→子)
    return ((h + 1) // 2) % 12

def wuhu_yin_gan(year_gan_idx):       # 五虎遁:年干→寅月干(ch062)
    return ((year_gan_idx % 5) * 2 + 2) % 10

def palace_gan(year_gan_idx, zhi_idx):# 命宫地支配干(五虎遁,寅起;(zhi-2)%12=从寅前进步数)
    return (wuhu_yin_gan(year_gan_idx) + (zhi_idx - 2) % 12) % 10

def wuxing_ju(year_gan_idx, ming_zhi):# 五行局：命宫干支纳音→局数
    g = palace_gan(year_gan_idx, ming_zhi)
    idx60 = next(x for x in range(60) if x % 10 == g and x % 12 == ming_zhi)
    ny = NAYIN5[idx60 // 2]
    return JU_OF[ny], ny, GAN[g] + ZHI12[ming_zhi]

def an_ziwei(day, ju):                # 起紫微(局+农历日→地支序)；自检见__main__
    r = day % ju
    if r == 0:
        jie, shang = 0, day // ju
    else:
        jie, shang = ju - r, day // ju + 1
    base = (2 + shang - 1) % 12        # 寅 + (商-1) 顺数
    if jie == 0:        return base
    if jie % 2 == 0:    return (base + jie) % 12   # 借偶→顺
    return (base - jie) % 12                       # 借奇→逆

def chart(Y, Mo, D, h, mi, lat, lon, tz, gender='男'):
    ld = LunarDate.fromSolarDate(Y, Mo, D)
    lm, ldd = ld.month, ld.day
    if getattr(ld, 'isLeapMonth', False): lm += 1     # 闰月→下月(ch060)
    yi = (ld.year - 1984) % 60                         # 农历年干支
    ygan = yi % 10
    hidx = hour_idx(h)
    ming = (2 + (lm - 1) - hidx) % 12                  # 命宫(ch060)
    shen = (2 + (lm - 1) + hidx) % 12                  # 身宫
    ju, ny, mgz = wuxing_ju(ygan, ming)
    P = an_ziwei(ldd, ju)                              # 紫微地支
    Q = (4 - P) % 12                                   # 天府=(4-紫微)
    # 安十四主星 → 地支:星列表
    board = {i: [] for i in range(12)}
    for s, off in ZIWEI_SYS.items():  board[(P + off) % 12].append(s)
    for s, off in TIANFU_SYS.items(): board[(Q + off) % 12].append(s)
    # 大限:命宫起,阳年男/阴年女顺(地支+),余逆;每宫10年,起运岁=局数
    yang = ygan % 2 == 0
    fwd = (yang and gender == '男') or ((not yang) and gender == '女')
    out = []
    out.append(f"=== 紫微化结构盘(架构层·非解读) {Y}-{Mo:02d}-{D:02d} {h:02d}:{mi:02d} {gender} (农历{ld.year}年{lm}月{ldd}日) ===")
    out.append(f"年干支={GAN[ygan]+ZHI12[yi%12]}  命宫={ZHI12[ming]}  身宫={ZHI12[shen]}  五行局={ny}{['','','二','三','四','五','六'][ju]}局(命宫{mgz}·{ny})")
    out.append(f"紫微={ZHI12[P]}  天府={ZHI12[Q]}  (十四主星=拱极北斗南斗虚星,T6弃真行星)")
    out.append("十二宫(逆布 ch061)：")
    for k in range(12):
        z = (ming - k) % 12
        stars = ' '.join(board[z]) or '—'
        dx = ''
        if fwd: a0 = ju + ((z - ming) % 12) * 10
        else:   a0 = ju + ((ming - z) % 12) * 10
        out.append(f"  {GONG12[k]:<3}{ZHI12[z]}  大限{a0:>3}-{a0+9:<3}  {stars}")
    asc, asc_s = ascendant(Y, Mo, D, h, mi, lat, lon, tz)
    out.append(f"[参考] 真实上升={asc:.2f}° {SIGNS[asc_s]}({zhi_of(asc_s)})  —— 命宫公式(农历月退/时退)与上升周日运动同律(T1,B级,非逐例等值)")
    out.append("※ 弃真行星(T6)；天文只在命宫(上升同律)与农历朔望(T8)侧，北斗十四星=虚星、干支为本土符号层。")
    return "\n".join(out)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print("[自检] 起紫微·初一·五局(应 水二丑/木三辰/金四亥/土五午/火六酉):")
    for ju, exp in [(2,'丑'),(3,'辰'),(4,'亥'),(5,'午'),(6,'酉')]:
        print(f"    {ju}局 → {ZHI12[an_ziwei(1, ju)]} (应{exp})")
    print(chart(1990, 6, 15, 12, 0, 39.9, 116.4, 8, '男'))
