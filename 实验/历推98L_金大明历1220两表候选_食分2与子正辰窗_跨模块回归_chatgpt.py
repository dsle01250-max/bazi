#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推98L：金《大明历》1220经望→两表候选修正→正式食分、食甚定余与辰档。
依赖仅Python标准库Fraction。禁止现代NASA食甚作为算法输入。
所有表值来自 skqs.dazhishi.com 的完整电子排印，尚未核高清文渊阁原叶，
故输出为 ELECTRONIC_TABLE_CONDITIONAL，而非影印逐字已证的原古表终值。
作者 ChatGPT-Web | 2026-11-08 | dsle01250-max/bazi
源：
《金史》21： https://skqs.dazhishi.com/show_bzdaoxlpdg.html
《金史》22： https://skqs.dazhishi.com/show_gryomnvmya.html
详细出处：备忘/增量备忘_20261108_历推98L_1220旧金大明历两表候选二分与子正辰档_chatgpt.md
"""
from fractions import Fraction as F

D=F(5230)
Y=F(1910224)
L=F(154445)
YEAR=F(88639656+40)
QTIME=Y/24
P_TURN=F(144110)+F(6066,10000)
P_NODE=F(142319)+F(9368,10000)
RATE_CHEN6=F(2615)
RATE_KE6=F(3138,10)

# E2-ELECTRONIC-only candidate values, NOT verified original-leaf glyphs.
MOON_DAY_17_ACCUM=F(1084)
MOON_DAY_17_GAIN=F(395)
MOON_DAY_18_ACCUM=F(1479)
MOON_DAY_18_GAIN=F(309)
MOON_DAY_19_ACCUM=F(1788)
MOON_DAY_18_SPEED=F(1258)  # 逐日转定分，亦为积度增量12度58分
MOON_DAY_18_ACCUM_DEG=F(22351,100)
MOON_DAY_19_ACCUM_DEG=F(23609,100)

SOLSTICE_INITIAL_RATE=F(194864,10000)  # 「夏至 初十九四十八六十四」
SOLSTICE_DAILY_RATE_DECREASE=F(19,100) # 「日差一十九空」以0.19古分解释
SOLSTICE_INCREASE=F(276)               # 夏至→小暑「益二百七十六」
SOLSTICE_ACCUM=F(0)                    # 夏至「朓空」

def astronomical_lunar_fraction(m0,n=6):
    return m0+n*L+L/2

def clock(v):
    """古小余换24小时均匀日；非任何具体经度的UT或LMT。"""
    seconds=float(v*86400/D)
    h=int(seconds//3600);m=int(seconds%3600//60)
    return f"{h:02d}:{m:02d}:{seconds%60:06.3f}"

def make_case():
    winter=YEAR*Y
    m0=winter-winter%L
    mean=astronomical_lunar_fraction(m0)
    assert int(mean//D)%60==40 # 甲辰日 index40
    assert mean%D==F(7925,2)   # 3962.5

    turn=mean%P_TURN
    lunar_day=int(turn//D)        # day 0-index=17 -> 第18日
    lunar_rest=turn%D
    assert lunar_day==17 and lunar_rest==F(4989099,2500) # 1995.6396
    # Adjacent-day controls: prevents accidental OCR digit/column substitution.
    assert MOON_DAY_17_ACCUM+MOON_DAY_17_GAIN==MOON_DAY_18_ACCUM
    assert MOON_DAY_18_ACCUM+MOON_DAY_18_GAIN==MOON_DAY_19_ACCUM
    assert MOON_DAY_18_ACCUM_DEG+MOON_DAY_18_SPEED/100==MOON_DAY_19_ACCUM_DEG
    moon_corr=MOON_DAY_18_ACCUM+MOON_DAY_18_GAIN*lunar_rest/D # 朒

    season_delta=(mean-winter)%(QTIME)
    season_index=int((mean-winter)//QTIME)
    solar_n=int(season_delta//D)
    solar_frac=season_delta%D
    assert season_index==12 and solar_n==2 # 夏至后第3日
    solar_corr=(
        sum((SOLSTICE_INITIAL_RATE-i*SOLSTICE_DAILY_RATE_DECREASE)
            for i in range(solar_n))
        +(SOLSTICE_INITIAL_RATE-solar_n*SOLSTICE_DAILY_RATE_DECREASE)*solar_frac/D
        +SOLSTICE_ACCUM
    ) # 朓

    # Solar-table internal cross-check: 夏至→小暑 under reconstructed day-rate
    # must match historical "益276" with small finite precision remainder.
    q_days=QTIME/D
    q_int=int(q_days)
    solar_15=(
        sum(SOLSTICE_INITIAL_RATE-i*SOLSTICE_DAILY_RATE_DECREASE
            for i in range(q_int))
        +(SOLSTICE_INITIAL_RATE-q_int*SOLSTICE_DAILY_RATE_DECREASE)
          *(q_days-q_int)
    )
    assert abs(solar_15-SOLSTICE_INCREASE)<F(1,50) # <.02古分

    raw_ingress=mean%P_NODE
    assert raw_ingress==F(43419368,10000)
    common_ingress=raw_ingress-solar_corr             # 朓减
    fixed_ingress=common_ingress+moon_corr*10/127     # 朒加
    assert 1700<fixed_ingress<5100  # partial eclipse according to Jin formula
    jin_eclipse_dafen=(F(5100)-fixed_ingress)/340
    assert F(2) < jin_eclipse_dafen < F(203,100)

    # 经望小余 + 异名相消月朒−日朓，1337/入转日转定分
    # 这里先求汎余，再按月食卯酉差校正，不能跳过这个古原文步骤。
    signed_moon_sun=moon_corr-solar_corr
    max_fan_absolute=(mean%D)+F(1337)*signed_moon_sun/MOON_DAY_18_SPEED
    day_carry=int(max_fan_absolute//D)
    max_fan=max_fan_absolute%D
    assert day_carry==1
    # 晨界：夜半之后、日出之前；由卷21同季日出约1047古分，
    # 仅以此宽范围确定卯前分支，未使用撒马尔罕观测日出。
    assert F(0)<max_fan<D/4  # 卯前
    moon_eclipse_correction=max_fan**2*4/(10*10000) # 四因退位万约
    max_fixed=max_fan+moon_eclipse_correction

    # 卷21 求发敛：小余六因，辰法2615求辰数，命子正算外。
    sixfold=6*max_fixed
    chen_index=int(sixfold//RATE_CHEN6)
    rem=sixfold%RATE_CHEN6
    ke_index=int(rem//RATE_KE6)
    ke_rest=rem%RATE_KE6
    assert chen_index==0 and ke_index==7
    assert 0<max_fixed<D/12  # 子正起命的首辰档，不等于零时整

    return locals()

def main():
    o=make_case()
    for label,k in [
        ("1220 mean lunar residual", "mean"),
        ("moon turn residual", "lunar_rest"),
        ("moon late correction 朒", "moon_corr"),
        ("summer solstice correction 朓", "solar_corr"),
        ("uncorrected ingress", "raw_ingress"),
        ("corrected ingress", "fixed_ingress"),
        ("eclipse magnitude 古大分", "jin_eclipse_dafen"),
        ("maximum 泛余 (next ancient day)", "max_fan"),
        ("maximum 卯前 correction", "moon_eclipse_correction"),
        ("maximum 定余 (next ancient day)", "max_fixed")
    ]:
        v=o[k]
        if k=="mean":v=v%D
        print(f"{label}: {float(v):.9f} (Fraction: {v})")
    print("Solar summer-to-next solar term closure:",
          float(o["solar_15"]),"vs table",SOLSTICE_INCREASE,
          "residual",float(o["solar_15"]-SOLSTICE_INCREASE))
    print("Conditional 定望 clock next day:",
          clock(((o["mean"]%D)+o["signed_moon_sun"])%D))
    print("Conditional 食甚汎余 clock next day:",clock(o["max_fan"]))
    print("Conditional 食甚定余 clock next day:",clock(o["max_fixed"]))
    print("六倍命辰:",o["chen_index"],"= 子正起算首辰档; 刻:",o["ke_index"],
          "余:",float(o["ke_rest"]))
    print("DO NOT infer precise midnight from 子正辰商=0.")
    print("DO NOT infer historical geographic LMT/UTC from uniform ancient clock.")
    print("ELECTRONIC_TABLE_CONDITIONAL PASS. Historical imprint collation NOT_RUN.")

if __name__=="__main__":
    main()
