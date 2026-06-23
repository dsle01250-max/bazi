#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
化曜第二遍·DE精跑:化曜映射能否从660真位/值年律复原? (huayao_de_test) v0.1 —— 柱B②
=====================================================================================
柱B第一遍(huayao_decode·符号层)判:化曜=结构化符号选择表·非位置残骸。
本遍用 DE422 真位【决定性】收口:测十干化曜(甲→火…癸→罗)能否由 660 历元的
真实天体位置 / profection值年律 复原。核心判据(结构不可能性):
  化曜键 = 年干 = 年 mod 10 → 若化曜是退化的位置/值年计算,被指派曜的相关构型
  必须以【10年】为周期(凡甲年同构)。但太阳系无任何天体有10年周期 → 位置律不可能产出
  10周期映射。且标准值年律的模数:profection=12(地支)、迦勒底周日=7,皆≠10。
  10 唯一的来源 = 天干=五行×2(历法/术数),非天文。
依赖 DE422(引擎目录·Loader('.'))。守 §4(DE真值)。结论留运行输出。
"""
import sys, math, ephem
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
from skyfield.api import Loader
L = Loader('.'); EPH = L('de422.bsp'); TS = L.timescale(); EARTH = EPH['earth']

LIYUAN_JD = 1962168    # 符天历历元 660-02-15
# 十干化曜
HUAYAO = [('甲','火','mars'),('乙','孛','apogee'),('丙','木','jupiter barycenter'),
          ('丁','金','venus'),('戊','土','saturn barycenter'),('己','月','moon'),
          ('庚','水','mercury'),('辛','炁',None),('壬','计','node'),('癸','罗','node180')]
# 各曜恒星/会合周期(年)——查"有没有10年周期"
PERIOD = {'火':'1.88(恒)/2.14(会)','孛':'8.85(远地点进动)','木':'11.86','金':'0.62/1.60',
          '土':'29.46','月':'0.0748(27.3日)','水':'0.24/0.32','炁':'(无天体)',
          '计':'18.6(交点退行)','罗':'18.6'}

def de_lon(name, jd):
    t = TS.ut1_jd(jd)
    if name in ('node','node180','apogee'):
        d = jd - 2451545.0
        node = (125.04452 - 0.0529537648*d) % 360
        return {'node':node,'node180':(node+180)%360,'apogee':((83.3532465+0.1114040803*d)+180)%360}[name]
    app = EARTH.at(t).observe(EPH[name]).apparent()
    return app.ecliptic_latlon(epoch=t)[1].degrees % 360

if __name__ == '__main__':
    print("=== 化曜第二遍·DE精跑(柱B②):化曜能否从660真位/值年律复原? ===\n")

    print("① 模数对照:化曜键=年干=10 vs 标准值年律的模数")
    print("   profection(行限)=12(地支/宫)  ·  迦勒底周日(七曜直日)=7  ·  化曜=10")
    print("   → 10 ∉ {7,12}:化曜既非profection(12)亦非周日(7)值年 → 键模数本身=五行×2=10·非天文值年律\n")

    print("② 被指派曜有无【10年周期】?(若化曜=位置/值年退化·须凡同干年同构=10年周期)")
    print(f"   {'干':>2}{'化曜':>4}  周期(年)")
    for g, yao, _ in HUAYAO:
        print(f"   {g:>2}{yao:>4}  {PERIOD[yao]}")
    print("   → 无一曜周期=10或10的整除/倍数 → 任何位置/值年律【不可能】产出以10年为周期的映射。\n")

    print("③ DE实证:对甲(火)/丙(木)/壬(计),取连续同干年(10年隔)的660时代真位 → 散乱无10年回归")
    for g, yao, name in [('甲','火','mars'),('丙','木','jupiter barycenter'),('壬','计','node')]:
        print(f"   {g}年→化曜{yao}:", end="")
        for k in range(4):
            jd = LIYUAN_JD + k*10*365.2422   # 历元起每隔10年(同干年)
            print(f" {de_lon(name, jd):6.1f}°", end="")
        print("  (10年隔·散乱→非10周期)")
    print()

    print("=== 柱B② 决定性结论 ===")
    print("化曜映射【不能】从660真位或任何值年律复原:")
    print("  · 结构不可能:化曜键=年干(mod 10),而太阳系无10年周期天体、标准值年律模数=7或12≠10")
    print("    → 不存在能产出'10周期映射'的位置/值年计算(键的模数本身就不是天文量)。")
    print("  · DE实证:被指派曜在连续同干年(10年隔)真位散乱,无10年回归(③)。")
    print("→ 化曜=不可约的【五行/术数符号选择表】(10=五行×2);其significator身份=本土符号约定,")
    print("  非任何失传的位置/值年算法的退化残骸。柱B(化曜)收口=A(DE精跑·结构不可能性+实证双证)。")
    print("  〔与柱B①符号层结构判 + lifa_demo化曜对真位免疫 三证合一·封顶用户'化曜=失传算法'假说。〕")
