#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
河图生成数 × 十月太阳历 配阴阳 工程化表 (hetu_shiyueli) v0.1
==============================================================
把"河图天地生成数 + 阴阳(天奇=阳/地偶=阴) + 五行两序 + 十月历10月(5行×公母×36天)
+ 管子五行历(72天×5) + 司令土18日残值"摆成一张可核算的结构表。
纯符号/数值核算(无天文计算),逐项标源典分级。守 §4(源诚实)+ §5(intra-China符号层)。

★源典分级(每项 tag):
  [A]  天地生成数+阴阳奇偶 = 《系辞》"天一地二…天五地十,天数五地数五" + 《汉书·律历志》;
       河图配五行 = 《尚书·洪范》五行次"水火木金土"(=生成序);
       十月历10月×36天=360+过年日 = 陈久金《彝族天文学史》(田野+考据);
       管子五行历 木火土金水×72天=360 = 《管子·五行》(战国,全文在 书籍/先秦汉原典/);
       十月历每月36天=3个十二兽周(3×12) = 陈久金。
  [B+] "生成序(水火木金土)=十月历【原始】月名序,相生序(木火土金水)=套四季后重排"
       = 孔庆典博论ch8 假说(系辞天数地数 + 孔疏旁证);注意:最早成文的五行历(管子)
         【已是相生序】→ 生成序-原始 是比管子更早一阶的【重建】,非直接文献,标 B+。
  [A-] 司令土18日 = 90(四季框架/季)−72(五行节/季)=18 残值归土(数学残值政治化为土王四季);
       接 0621 中央土=N不整除overflow + 余数政治化律。
"""
import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# ── 河图天地生成数 [A] ───────────────────────────────────────────────
# (元素, 生数, 成数, 洪范次序idx)。天数(奇)=阳, 地数(偶)=阴。
HETU = [
    # 元素  生数 成数
    ('水', 1, 6),
    ('火', 2, 7),
    ('木', 3, 8),
    ('金', 4, 9),
    ('土', 5, 10),
]
def yinyang(n):                       # 奇=天=阳, 偶=地=阴
    return '阳(天)' if n % 2 == 1 else '阴(地)'

SHENGCHENG = [e for e, _, _ in HETU]          # 生成序/洪范序: 水火木金土 [A 洪范]
XIANGSHENG = ['木', '火', '土', '金', '水']     # 相生序: 木火土金水 [A 管子/天干五行]

# ── 十月太阳历:10月 = 5行 × 公母(阳/阴) × 36天 ──────────────────────
# 月序采【相生序】(管子五行历的实证次序);每行2月,公月=阳,母月=阴。[A 结构, 序见说明]
DAYS_PER_MONTH = 36
SEASON_SOLAR   = 72          # 一行(一季)=2月=72天 [A 管子]
SEASON_LUNI    = 90          # 阴阳合历四季框架 一季=90天(360/4)
EPAGOMENAL     = (5, 6)      # 过年日 平年5/闰年6

def shiyueli_months(order):
    """10 个月:每行 公(阳)/母(阴) 两月,各 36 天。"""
    rows = []
    m = 1
    for elem in order:
        for sex, yy in (('公', '阳'), ('母', '阴')):
            rows.append((m, elem, sex, yy, DAYS_PER_MONTH))
            m += 1
    return rows


def table():
    print("=== ① 河图天地生成数 × 五行 × 阴阳 [A:系辞/汉书律历志/洪范] ===")
    print(f"{'元素':<4}{'生数':<6}{'阴阳':<8}{'成数':<6}{'阴阳':<8}")
    for e, sheng, cheng in HETU:
        print(f"{e:<4}{sheng:<6}{yinyang(sheng):<8}{cheng:<6}{yinyang(cheng):<8}")
    print("  生成数阴阳律: 生数1-5 阳阴阳阴阳(水木土=阳/火金=阴); 成数6-10 阴阳阴阳阴(同行反号)")
    print("  → 每行自带一阳一阴(生/成)=五行各具阴阳=十干甲乙…两两同行(甲乙木丙丁火…)的数理根。")

    print("\n=== ② 五行两序与源典 ===")
    print(f"  生成序(洪范/河图生数) {' '.join(SHENGCHENG)}  [A 洪范] —孔ch8假说=十月历【原始】月名序 [B+]")
    print(f"  相生序(管子/天干五行) {' '.join(XIANGSHENG)}  [A 管子五行历·战国已用此序]")
    print("  ★注:最早成文五行历(管子)已是相生序→'生成序=原始'是更早一阶的重建[B+],非直接文献。")

    print("\n=== ③ 十月太阳历:10月=5行×公母×36天 [A 陈久金;月序采管子相生序] ===")
    print(f"{'月':<4}{'五行':<5}{'公母':<5}{'阴阳':<5}{'天数':<5}")
    months = shiyueli_months(XIANGSHENG)
    for m, elem, sex, yy, d in months:
        print(f"{m:<4}{elem:<5}{sex+'月':<5}{yy:<5}{d:<5}")
    total = sum(d for *_, d in months)
    print(f"  合计 10×36 = {total} 天 + 过年日{EPAGOMENAL[0]}/{EPAGOMENAL[1]} = "
          f"{total+EPAGOMENAL[0]}/{total+EPAGOMENAL[1]} 天 (平年/闰年) [A]")
    print(f"  每月36天 = 3×12 = 3个十二兽周;一年30个属相周 [A 陈久金]")

    print("\n=== ④ 5×72 模型 ↔ 4×90 模型: 土恒=72, 18=每季让给土的残值 [A-] ===")
    resid = SEASON_LUNI - SEASON_SOLAR        # 90 - 72 = 18
    earth_total_A = SEASON_SOLAR              # 模型A: 土自有一季 = 72
    earth_total_B = 4 * resid                 # 模型B: 土王四季 = 4×18 = 72
    print(f"  模型A 十月历/管子(5行各一季): 5×{SEASON_SOLAR} = {5*SEASON_SOLAR} 天; "
          f"土 = 自有一季 = {earth_total_A} 天 [A 管子相生序 木火土金水]")
    print(f"  模型B 阴阳合历(4方位季×{SEASON_LUNI}天)+土无季: 4×{SEASON_LUNI} = {4*SEASON_LUNI} 天;")
    print(f"        土王四季→每季末让出 {SEASON_LUNI}−{SEASON_SOLAR} = {resid} 天给土;")
    print(f"        方向行(木火金水)各 = {SEASON_LUNI}−{resid} = {SEASON_LUNI-resid} 天; "
          f"土 = 4×{resid} = {earth_total_B} 天 [A- 季月十八日]")
    print(f"  ★不变量: 土在两模型恒 = {earth_total_A} 天 (A=连续一季 / B=4×{resid}分散季末);")
    print(f"           核算 4×{SEASON_LUNI-resid} + 4×{resid} = {4*(SEASON_LUNI-resid)+4*resid} = 360 ✔")
    print(f"  → 司令土18日 = 5元素塞进4方位季的【数学残值 {resid}=90−72】政治化为'土王四季·不名时·居中央'")
    print("    (接 0621 中央土=N不整除overflow admission + 余数政治化律;戊己土=生数5/成数10 居中)")

    print("\n=== 判级 ===")
    print("  ①河图生成数×阴阳=A;②生成序(洪范)=A·生成序=十月历原始月名=B+(比管子更早一阶重建);")
    print("  ③十月历10月×36/公母/3兽周=A;④72塞90→土18残值=A-(残值政治化读法)。守§4源分级。")


if __name__ == '__main__':
    table()
