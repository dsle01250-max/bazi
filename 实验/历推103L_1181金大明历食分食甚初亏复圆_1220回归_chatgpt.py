#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推103L：1181月食《金史》传世赵知微版算法留出复算。
保留97-99L的原生常数及朓朒、交会、食甚算式，不用现代事件调参。
目标：1181-12-22儒略历，历史记录十一月望；数字时钟只是假设参考地LMT的条件映射。
源：http://skqs.dazhishi.com/show_bzdaoxlpdg.html 金史卷21
源：http://skqs.dazhishi.com/show_gryomnvmya.html 金史卷22
外参 NASA #07676 (TT) 和 Swiss Ephemeris (UT)；
注意四库系电子表未由原影印逐字核定，古历时钟零点未有独立史证。
作者：ChatGPT-Web；2026-11-08。
104L使用通行本30；106L发现四库本原文为35，故不能宣布35为虚构或30为定本。现在并列计算H30/H35，原影印字形未校。
食分/食甚与前一版本相同。旧错误值留Git历史可追溯，禁止再引用旧接触时刻。
"""
from fractions import Fraction as F

D=F(5230)
Y=F(1910224)
L=F(154445)
BASE=F(88639656)
P_TURN=F(1441106066,10000)
P_NODE=F(1423199368,10000)
HALF_NODE=P_NODE/2
SOL0=F(194864,10000)  # 冬至/夏至 朓朒初率19.4864
SOL_DECAY=F(19,100)    # 日差0.19
Z_OLD=F(116*60+20,60)*240
B_OLD=F(114*60+21,60)*240

def old_clock(v):
    s=float(v*86400/D)
    return f"{int(s//3600):02d}:{int(s%3600//60):02d}:{s%60:06.3f}"

def hhmmss(h,m,s=0):
    return F(h*3600+m*60+s)

def event(year, lunar_period):
    # 冬至积年；t in uninterrupted ancient small-day units; do not use eclipse date to fit.
    t=(BASE+year-1180)*Y
    m0=t-t%L
    mean=m0+lunar_period*L+L/2
    qi=Y/24
    season=int((mean-t)//qi)%24
    season_delta=(mean-t)%qi
    solar_n=int(season_delta//D)
    solar_rem=season_delta%D
    assert season in (0,12), "other solar seasons require different table rows"
    sun=sum((SOL0-i*SOL_DECAY for i in range(solar_n)),F(0))
    sun+=(SOL0-solar_n*SOL_DECAY)*solar_rem/D
    turn=mean%P_TURN
    lunar_n=int(turn//D)     # 0-based; lunar_n=13 is 第十四日
    lunar_rem=turn%D
    if lunar_n==13:
        # 金史22「十四日初數4065/末數1165」:
        # moon 朓403 -> 0 in first part, then moon 朒117.
        assert lunar_rem < 4065
        moon=F(403)*(1-lunar_rem/F(4065))
        speed=F(1204)
        assert season==0
        correction=sun-moon       # 冬至太阳朒、月第14日朓，异名相消 → 朒
        ingress=mean%P_NODE+sun-F(10,127)*moon
    elif lunar_n==17:
        # Old 1220 positive regression: 第18日朒1479, 益309, v1258
        moon=F(1479)+F(309)*lunar_rem/D
        speed=F(1258)
        assert season==12
        correction=moon-sun       # 夏至太阳朓、月第18日朒，异名相消 → 朒
        ingress=mean%P_NODE-sun+F(10,127)*moon
    else:
        raise NotImplementedError("unfrozen lunar-day table row")

    mean_rem=mean%D
    phase_fixed=(mean+correction)%D
    fan_total=mean_rem+F(1337)*correction/speed
    carry=int(fan_total//D)
    fan=fan_total%D
    assert 0<fan<D/4, "卯前分支; if false implement source branch, not force."
    fixed=fan+4*fan**2/F(100000)
    # 距最近交点：日接近两交点之一；不能把接近交中当成不食
    near=min(ingress,abs(ingress-HALF_NODE),P_NODE-ingress)
    assert F(1700)<near<F(5100), "partial eclipse"
    magnitude=(F(5100)-near)/340
    # Partial eclipse contact intervals, source Jin Shi 22 月食定用分
    half_duration=magnitude*(30-magnitude)*2100/speed # 通行本 H30
    half_duration_35=magnitude*(35-magnitude)*2100/speed # 四库电子本 H35
    first=fixed-half_duration
    last=fixed+half_duration
    first_35=fixed-half_duration_35
    last_35=fixed+half_duration_35
    return locals()

def test():
    old=event(1220,6)
    assert old['lunar_n']==17 and old['season']==12
    assert abs(old['magnitude']-F('2.015598793140369'))<F(1,10**12)
    assert abs(old['fixed']-F('378.9578649617471'))<F(1,10**10)
    assert old['carry']==1
    x=event(1181,13)
    assert x['season']==0 and x['solar_n']==8
    assert x['lunar_n']==13 and x['lunar_rem']==F(4381257,1250)
    assert x['mean_rem']==F(2045,2)
    assert x['carry']==0
    assert abs(x['moon']-F('55.51728'))<F(1,10**8)
    assert abs(x['magnitude']-F('5.931060024347367'))<F(1,10**11)
    # Independent modern Swiss (UT) at 1181-12-22:
    swiss_ut=hhmmss(21,28,56)
    u1_ut=hhmmss(20,13,49)
    u4_ut=hhmmss(22,44,3)
    true_z=(swiss_ut+Z_OLD)%86400
    true_b=(swiss_ut+B_OLD)%86400
    assert true_z==hhmmss(5,14,16) and true_b==hhmmss(5,6,20)
    assert Z_OLD-B_OLD==hhmmss(0,7,56)
    old_pred_z=x['fixed']*86400/D
    residual_z=old_pred_z-true_z
    residual_b=old_pred_z-true_b
    assert 640<residual_z<644 and 1115<residual_b<1120
    # Note: magnitude in ancient '分' compared only nominally with 10*modern umbral magnitude
    mag_swiss=F('0.4158')*10
    mag_nasa=F('0.4161')*10
    assert F(17,10)<x['magnitude']-mag_swiss<F(18,10)
    assert F(17,10)<x['magnitude']-mag_nasa<F(18,10)
    first_s=float(x['first']*86400/D)
    last_s=float(x['last']*86400/D)
    assert 1035<float(first_s-float((u1_ut+Z_OLD)%86400))<1036
    assert 248<float(last_s-float((u4_ut+Z_OLD)%86400))<249
    assert x['first_35'] < x['first'] and x['last_35'] > x['last']
    print("106L TEXT_VARIANT: lunar duration H30 (通行) versus H35 (四库), NOT definitive correction")
    print("1220 regression PASS: 食分",float(old["magnitude"]), "食甚定余",float(old["fixed"]))
    print("1181 inputs PASS: 经望小余",float(x["mean_rem"]),"入转第",x['lunar_n']+1,
          "日 / 月朓",float(x['moon']),"冬至朒",float(x['sun']))
    for k in ["correction","ingress","near","magnitude","fan","fixed","half_duration"]:
        print("1181",k, f"{float(x[k]):.9f}")
    print("H35 first/last",old_clock(x["first_35"]),old_clock(x["last_35"]))
    print("1181 mean",old_clock(x['mean_rem']),
          "定望",old_clock(x['phase_fixed']),
          "初亏",old_clock(x['first']),
          "食甚",old_clock(x['fixed']),"复圆",old_clock(x['last']))
    print("Swiss Zhongdu conditional 05:14:16 vs old",old_clock(x['fixed']),
          "residual +",f"{float(residual_z):.3f} s")
    print("Swiss Bianjing conditional 05:06:20; old residual +",
          f"{float(residual_b):.3f} s")
    print("Swiss magnitude x10",float(mag_swiss),
          "vs Jin",float(x["magnitude"]))
    print("CAVEAT: reference longitude, time-zero, transfer of historical 1181 form, leaf glyphs UNKNOWN.")
    print("CAVEAT: U1/U4 and 食分 share model parameters; not 3 independent evidence streams.")

if __name__=="__main__":
    test()
