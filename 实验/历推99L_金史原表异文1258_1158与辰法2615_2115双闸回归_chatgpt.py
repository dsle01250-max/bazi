#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推99L：金旧大明历月转定分/辰法电子异文双重敏感度。
只执行98L冻结的历法算子：不是原印叶目读、不是现代NASA拟合。
来源：金史21/22四库电子排印与识典OCR；原叶编号详99L备忘。
ChatGPT-Web 2026-11-08
"""
from fractions import Fraction as Q
D=Q(5230)
YEAR=Q(88639696); Y=Q(1910224); L=Q(154445)
P_TURN=Q(144110)+Q(6066,10000)
P_NODE=Q(142319)+Q(9368,10000)
WINTER=YEAR*Y
M0=WINTER-WINTER%L
W=M0+6*L+L/2
REST=(W%P_TURN)%D
F=(W-WINTER)%(Y/24)%D
assert REST==Q(4989099,2500) and F==Q(7773,2)
SOL_R=Q(194864,10000); SOL_DECAY=Q(19,100)
SUN=SOL_R+(SOL_R-SOL_DECAY)+(SOL_R-2*SOL_DECAY)*F/D
MOON=Q(1479)+Q(309)*REST/D
INGRESS=(W%P_NODE)-SUN+10*MOON/127
MAG=(Q(5100)-INGRESS)/340
assert Q(2)<MAG<Q(203,100)

# 第18日月转定分：两个电子转录版本相差100古分；
# 但相邻积度所需：236.09-223.51=12.58度=>转定分1258。
ANGLE18=Q(22351,100); ANGLE19=Q(23609,100)
FORCED_SPEED=100*(ANGLE19-ANGLE18)
assert FORCED_SPEED==1258
assert ANGLE18+Q(1158,100)!=ANGLE19

# 两种辰法字形：四库逐叶电子2115 vs另一完整电子2615。
# 十二辰六倍寄存器及半辰均独立要求2615。
CORRECT_CHEN=6*D/12
HALF_CHEN=Q(2615,2)
KE=6*D/100
assert CORRECT_CHEN==2615==2*HALF_CHEN==8*KE+Q(1046,10)
assert Q(2115)!=CORRECT_CHEN

def max_eclipse(speed):
    # 食甚汎余 - 卯前修正；沿98L条件分支，未替换原始天文输入。
    fan_absolute=W%D + Q(1337)*(MOON-SUN)/Q(speed)
    fan=fan_absolute%D
    assert 0<fan<D/4
    fixed=fan+fan**2*4/Q(100000)
    assert 0<fixed<D
    return fixed

def clock(value):
    sec=float(value*86400/D)
    hh=int(sec//3600);mm=int(sec%3600//60)
    return f"{hh:02d}:{mm:02d}:{sec%60:05.2f}"

print("古食分(与速度/辰法无关，当前电子行条件):",float(MAG))
for speed in (1258,1158):
    fixed=max_eclipse(speed)
    q2615=int(6*fixed//2615)
    q2115=int(6*fixed//2115)
    print(f"转定分{speed}: 定余{float(fixed):.9f}古分, 古钟{clock(fixed)}, "
          f"辰法2615→辰商{q2615}, 辰法2115→辰商{q2115}")
    if speed==1258:
        assert (q2615,q2115)==(0,1)
    else:
        assert (q2615,q2115)==(1,1)

for acc in (1478,1479,1480):
    moon=Q(acc)+Q(309)*REST/D
    mag=(5100-(W%P_NODE-SUN+10*moon/127))/340
    print(f"月18朒积{acc}: 食分{float(mag):.9f}")
    assert 2<mag<Q(21,10)

print("PASS: 98L条件数值回归、2×2电子异文辰商反证、邻日积度/半辰独立约束")
print("SOURCE GATE: WYG0290-0280a/b 及 WYG0290-0289c/0290a 原图请求超时；未逐字目读。")
print("Do NOT treat matching 2古大分 as proof of 子正辰档 or actual eclipse observation.")
