#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推139L：冻结138L观天太阳缩末/盈初候选，1092–1102年冬至邻月45例留出反证。
仅测试普通月转日行；文献原刻和寄存器未唯一复原，不能写历史宋官历实际执行。
Source: https://zh.wikisource.org/wiki/宋史/卷077
Chronology (modern compiled, not independent original officials):
https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html
Historical eclipse crosscheck: https://mail.eclipsewise.com/solar/SEprime/1001-1100/SE1097Jan16Aprime.html
"""
from fractions import Fraction as Q

D, Y, LUN = 12030, 4393880, 355253
TURN = Q(3314820389, 10000)
L = Q(88) + Q(10958, D)
THRESH = Q(3*D, 4)
STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"

# Lunar turn from 《宋史》77, ordinary rows only:
# each triplet: original accumulated correction, per-day loss/gain, +朒 or -朏.
# 7/14/21/28 and row27 are deliberately excluded, not guessed.
MOON = {
    1:(0,1187,1), 2:(1187,1089,1), 3:(2276,945,1),
    4:(3221,765,1), 5:(3986,560,1), 6:(4546,322,1),
    8:(4959,-154,1), 9:(4805,-369,1), 10:(4436,-594,1),
    11:(3842,-810,1), 12:(3032,-979,1), 13:(2053,-1099,1),
    15:(270,1161,-1),16:(1431,1052,-1),17:(2483,900,-1),
    18:(3383,711,-1),19:(4094,512,-1),20:(4606,279,-1),
    22:(4922,-198,-1),23:(4724,-423,-1),24:(4301,-657,-1),
    25:(3644,-846,-1),26:(2798,-1008,-1),
}
# Ordered (year, mean-lunation-offset) : published civil lunar-new-year chronology
# All 1092–1102 comparisons: READ BEFORE this round's calculation; pseudo-holdout,
# not a strict pre-registered blind archival test.
REF = {
    1092:{-2:"辛巳",-1:"庚戌",0:"庚辰",1:"己酉",2:"己卯"},
    1093:{-1:"乙巳",0:"乙亥",1:"甲辰",2:"癸酉"},
    1094:{-2:"己亥",0:"己亥",1:"戊辰",2:"戊戌"},
    1095:{-2:"癸巳",-1:"癸亥",0:"癸巳",2:"壬辰"},
    1096:{-2:"丁亥",0:"丁亥",1:"丁巳",2:"丙戌"},
    1097:{-2:"辛亥",-1:"辛巳",1:"辛巳",2:"庚戌"},
    1098:{-2:"丙午",0:"乙巳",1:"乙亥"},
    1099:{-2:"庚午",-1:"己亥",1:"戊戌",2:"戊辰"},
    1100:{-2:"甲子",-1:"甲午",0:"癸亥",1:"癸巳"},
    1101:{-2:"己未",-1:"戊子",0:"戊午",1:"丁亥",2:"丁巳"},
    1102:{-2:"癸未",-1:"壬子",0:"壬午",2:"辛巳"},
}

def ganzhi(n):
    n %= 60
    return STEMS[n%10]+BRANCHES[n%12]

def calc(year, k, solar=True, lunar=True, scale=Q(100), daily_interpolation=True):
    # Condition inherited and externally winter-solstice checked in 137L.
    winter = (5944808+(year-1092)+1)*Y
    m = winter-winter%LUN+k*LUN
    turn = Q(m)%TURN
    turn_day = int(turn//D)+1
    if turn_day not in MOON:
        raise ValueError("Unlisted special lunar-turn row; do not invent it")
    initial, rate, moon_sign = MOON[turn_day]
    moon = moon_sign*(Q(initial)+Q(rate)*(turn%D)/D) if lunar else Q(0)
    x = abs(Q(winter-m,D))
    assert x<=L, "Only test frozen winter-side first/last limit"
    sign = -1 if winter>=m else +1
    sfun = lambda u: sign*scale*u*(2*L-u)/366
    if solar:
        if daily_interpolation:
            n=int(x)
            u=x-n
            sun=sfun(n)+u*(sfun(n+1)-sfun(n))
        else:
            sun=sfun(x)
    else:
        sun=Q(0)
    full = Q(m%D)+moon+sun
    carry = full//D
    small = full%D
    advance = small>=THRESH
    return {
        "ganzhi":ganzhi(m//D+carry+int(advance)),
        "mean":ganzhi(m//D), "moon":moon, "solar":sun,
        "small":small, "margin":small-THRESH,
        "advance":advance, "turn_day":turn_day,
    }

def score(**kwargs):
    failed=[]
    n=0
    for y,month in REF.items():
        for k,target in month.items():
            n+=1
            got=calc(y,k,**kwargs)["ganzhi"]
            if got!=target: failed.append((y,k,target,got))
    return n,len(failed),failed

if __name__=="__main__":
    results={
        "H1_solar_and_moon":score(),
        "moon_only":score(solar=False),
        "sun_only":score(lunar=False),
        "mean_only":score(solar=False,lunar=False),
        "same_register_retreat_by_100":score(scale=Q(1,100)),
    }
    expected_wrong={"H1_solar_and_moon":1,"moon_only":9,"sun_only":10,
                    "mean_only":11,"same_register_retreat_by_100":9}
    for name,(n,nfail,failed) in results.items():
        assert n==45 and nfail==expected_wrong[name],(name,nfail,failed)
        print(name,"PASS",n-nfail,"/",n,"fails:",failed)
    ex=calc(1096,2)
    assert (ex["mean"],ex["ganzhi"])==("丙戌","丁亥")
    # 140L erratum: 14.622199 is CONTINUOUS solar f(x), not daily interpolation.
    # Frozen daily-linear interpolation yields 14.592583907659275 ancient fractions.
    assert abs(float(ex["margin"])-14.592583907659275)<1e-9
    ex_cont=calc(1096,2,daily_interpolation=False)
    assert abs(float(ex_cont["margin"])-14.622199034906636)<1e-9
    print("1097-01-16 JULIAN eclipse-sensitive mismatch:",
          "expected 丙戌, candidate 丁亥, margin古分",float(ex["margin"]),
          "minutes",float(ex["margin"]*1440/D))
    mid=calc(1103,0,daily_interpolation=False)
    lin=calc(1103,0,daily_interpolation=True)
    assert abs(float(mid["solar"])+656.31388345361)<1e-9
    assert abs(float(lin["solar"]-mid["solar"])-0.0540492418029)<1e-8
    assert abs(float(lin["small"])-8926.50515696026)<1e-6
    assert lin["ganzhi"]=="丙子" and lin["small"]<THRESH
    # Quadratic interpolation absolute error |linear(f)-f| <= scale/366*1/4.
    assert abs(lin["solar"]-mid["solar"])<=Q(100,366*4)
    print("1103 DINGCHOU boundary: unchanged 丙子",
          "linear continuous small",float(lin["small"]),
          "max daily interpolation deviation",float(Q(100,366*4)))
    print("SOURCE WARNING: electron-text variant 进二位 vs 退二位",
          "and actual ancient integer rounding are UNRESOLVED.")
