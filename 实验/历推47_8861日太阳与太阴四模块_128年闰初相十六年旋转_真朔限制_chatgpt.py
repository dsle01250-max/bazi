#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推47：明《七政推步》→朝鲜《七政算外篇》8861日换元，
太阳+月亮三个独立行度+罗计交点的原文初相、原文日行度，
及128年31闰初相、30年11闰置位的强反证。

E1: 本文件锁定历史条文中的显示精度，以Fraction精确运算。
E2: 古书网上文字、《数学史研究》225电子文本。
E3: 完整逐项明/朝立成原数字、独立食日期留出、岁差21年在
    明/朝继承的实证均未完成。
NOTE: WANG京/南京经度修正、日界取午正、原始立成表精度
      皆可能包含在初相里；输出“相容”不等于整套原算式严格同源。

原文：
  明书：https://zh.wikisource.org/zh/七政推步_(四庫全書本)/全覽
  韩书：https://zh.wikisource.org/zh-hant/朝鮮王朝實錄/世宗實錄/七政算內外篇
  竹迫忍：https://www.kotenmon.com/dld/papers/225.pdf (web PDF截图因11.7MB HTTP400)
"""
from fractions import Fraction

JUMP=8861
CIRCLE=360*3600

# name, mean arcsec / civil day, Ming c (arcsec), Korean c (arcsec),
# public daily-rate resolution, lower-order c resolution, interpretation.
MODULES={
  "sun_mean":(
      Fraction(59*60+8)+Fraction(1983,6000),
      -64, 8*30*3600+26*3600+9*60+39,
      Fraction(1,6000), Fraction(1),
      "太阳日中中心行度; 19.83微(步进0.01微), 1秒=60微"
  ),
  "moon_mean":(
      Fraction(13*3600+10*60+35),
      -14*60,8*30*3600+3*3600+44*60,
      Fraction(1),Fraction(60),
      "太阴中心行度：宫内平均黄经"
  ),
  "moon_double_elongation":(
      Fraction(24*3600+22*60+53)+Fraction(22,60),
      -26*60,10*30*3600+15*3600+9*60,
      Fraction(1,60),Fraction(60),
      "太阴加倍相离度：月日平均角距两倍（有近似）"
  ),
  "moon_epicycle":(
      Fraction(13*3600+3*60+54),
      -14*60,5*30*3600+1*3600,
      Fraction(1),Fraction(60),
      "太阴本轮行度：月球近点/小轮相位"
  ),
  "node_center":(
      Fraction(3*60+11),
      0,8*30*3600+10*3600+45*60,
      Fraction(1),Fraction(60),
      "罗计中心行度，韩书日速3′11″，明书无额外减分记载"
  )
}

def wrap_symmetric(angle):
    # Returns exact Fraction in (-180deg,+180deg], deterministic for positives
    t=angle%CIRCLE
    return t if t<=Fraction(CIRCLE,2) else t-CIRCLE

def residual_of_module(rate,cm,ck):
    return wrap_symmetric(JUMP*rate+ck-cm)

def implied_rate(rate,cm,ck):
    # Choose nearest whole revolutions based on printed daily speed.
    num=JUMP*rate+ck-cm
    revolutions=(num+Fraction(CIRCLE,2))//CIRCLE
    result=Fraction(int(revolutions)*CIRCLE+cm-ck,JUMP)
    return int(revolutions),result

def source_leap_solar(y):
    # Published Chinese 《七政推步》 year-index test, not yet mapped to
    # identical absolute historical labels as Korean accumulated-year index.
    return ((y-1)*159+15)%128>=97

def korean_leap_cumulative(n):
    # 《世宗实录·七政算外篇》: "置积年加一，以宫闰准乘之，如128而一"
    return ((n+1)*31)//128

def korean_leap_year(y):
    return korean_leap_cumulative(y)-korean_leap_cumulative(y-1)==1

def published_lunar_leap_year(y):
    # 竹迫忍注式 mod((积年−1)*131+194,30)>=19,
    # 数列下标y=1..30，属于回历三十年十一闰这一支。
    return ((y-1)*131+194)%30>=19

def main():
    expect={
        "sun_mean":Fraction(-879,2000),
        "moon_mean":Fraction(-185),
        "moon_double_elongation":Fraction(-2939,30),
        "moon_epicycle":Fraction(714),
        "node_center":Fraction(3151)
    }
    expected_revolutions={
        "sun_mean":25,"moon_mean":325,"moon_double_elongation":601,
        "moon_epicycle":322,"node_center":2}
    for name,(speed,cm,ck,speed_precision,phase_precision,context) in MODULES.items():
        resid=residual_of_module(speed,cm,ck)
        assert resid==expect[name],(name,resid,expect[name])
        turns,needed_speed=implied_rate(speed,cm,ck)
        assert turns==expected_revolutions[name]
        assert Fraction(needed_speed-speed)==-resid/JUMP
        # Available resolution permits at least half-step of each published
        # phase constant on EACH side; use total 1 phase quantum.
        # For Sun(-64″, +8 signs/seconds), 1″ bound.
        # For Moon both phases in whole arcminutes, total 60″ bound.
        uncertainty=JUMP*speed_precision/2+phase_precision
        assert abs(resid) <= uncertainty, (name,resid,uncertainty)
        # Reparametrizing by an implied rate yields exact equivalence,
        # but because rate was SOLVED from both phases, that is NOT E3!
        for d in [0,1,19,365,301387,310248,890000]:
            old=(d*needed_speed+cm)%CIRCLE
            new=((d+JUMP)*needed_speed+ck)%CIRCLE
            assert wrap_symmetric(new-old)==0,(name,d)
        print(f"{name}: turns={turns}; raw_residual={float(resid):.6f} arcsec;"
              f" implied_rate_diff={float(needed_speed-speed):.9f} arcsec/day;"
              f" display_precision_bound={float(uncertainty):.2f} arcsec; {context}")

    # Physical relation: twice the mean Moon–Sun elongation is consistent
    # with the source's separate daily rate to <0.028 arcsec/day.
    sun=MODULES["sun_mean"][0]
    moon=MODULES["moon_mean"][0]
    twice=MODULES["moon_double_elongation"][0]
    assert abs(twice-2*(moon-sun))<Fraction(3,100)
    # Initial phases are close but not identical; book writes minute precision.
    # K: double-elongation c315°09′ vs 2*(moon c243°44′−sun c266°09′39″)
    k0=MODULES["moon_double_elongation"][2]
    k_derived=2*(MODULES["moon_mean"][2]-MODULES["sun_mean"][2])
    assert wrap_symmetric(k0-k_derived)==18  # +18 arcsec.
    m0=MODULES["moon_double_elongation"][1]
    m_derived=2*(MODULES["moon_mean"][1]-MODULES["sun_mean"][1])
    assert wrap_symmetric(m0-m_derived)==-8  # -8 arcsec.

    # 128y solar leap: same 31/128 rate, different position if y is forced
    # to be the SAME index; cyclic phase shift16y yields same 128y pattern.
    source=[y for y in range(1,129) if source_leap_solar(y)]
    korea=[y for y in range(1,129) if korean_leap_year(y)]
    assert len(source)==len(korea)==31
    assert len(set(source)^set(korea))==32
    shift=[j for j in range(128) if all(
        source_leap_solar(y)==korean_leap_year(((y+j-1)%128)+1)
        for y in range(1,129)
    )]
    assert shift==[16]
    # Same annual accumulated value at y848 CANNOT by itself identify
    # the phase; published 848y working case falls on common integer total.
    assert (848*31+15)//128 == korean_leap_cumulative(848)==205

    # Lunar 30y leap rule in 2023 author's paper matches its stated
    # tabular distribution (al-Fazari-type leap year16).
    lunar=[y for y in range(1,31) if published_lunar_leap_year(y)]
    assert lunar == [2,5,7,10,13,16,18,21,24,26,29]

    # Status: source astronomical year 21 anomalous 1′ step has NOT been
    # observed in Korean/Chinese year20 and21 consecutive primary rows.
    assert 1069-960==109
    print("PASS 128y both have31 leap days, nominal-index mismatch32, phase rotation16y")
    print("PASS historic 848y case205 leap days does not distinguish 128y phases")
    print("PASS lunar 30y11 leap list has year16 not year15")
    print("PASS four lunar-linked modules retain independent phases: moon,dbl elongation,"
          " epicycle,node; full nonlinear true Moon not independently validated")
    print("HOLD no independent year20/21 Chinese/Korean precession table; no E3 step-transfer")
    print("HOLD no lunar/planetary SAME-DAY entries from both source table facsimiles"
          " beyond displayed phase constants; do not report whole-system exact equivalence")

if __name__=="__main__":
    main()
