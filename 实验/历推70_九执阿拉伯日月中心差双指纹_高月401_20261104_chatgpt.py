#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理70：卷104日/月迟疾表与阿拉伯Zij双参数指纹，及高月401/3600。
原典数列：《开元占经》卷104《推定日章》《推定月章》《叙三相已下藏例》《推高月章》。
外部保留集：Goldstein (1996), 'Lunar Velocity in the Middle Ages', p.184.
印度历算正控：Cidambi, Montelle, Plofker (2024), Table 1, three pakṣas.
全部计算仅限算术、表内插值和古代模型跨文本比对；不作独立现代月食E3。
"""
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import radians, sin

S_DELTA=(35,32,27,22,13,5)
M_DELTA=(77,71,61,47,30,10)
S_NODES=(0,*accumulate(S_DELTA))
M_NODES=(0,*accumulate(M_DELTA))
assert S_NODES==(0,35,67,94,116,129,134)
assert M_NODES==(0,77,148,209,256,286,296)
# Separate historical witness — these numbers were not inferred by fitting
# the Tang increments to the Arabic peaks.
AL_KHWARIZMI_MAX=(2*60+14,4*60+56)
PTOLEMY_MAX=(2*60+23,5*60+1)
assert (S_NODES[-1],M_NODES[-1])==AL_KHWARIZMI_MAX
assert AL_KHWARIZMI_MAX!=PTOLEMY_MAX
assert all(x>0 for x in (*S_DELTA,*M_DELTA))

# Comparison with a sine generated from each maximum. This is a control of
# SHAPE, not evidence that the original compilers used the modern math.sin.
sine_checks=[]
for i in range(7):
    a=15*i
    sm=round(S_NODES[-1]*sin(radians(a)))
    mm=round(M_NODES[-1]*sin(radians(a)))
    sine_checks.append((a,S_NODES[i]-sm,M_NODES[i]-mm))
assert sine_checks==[(0,0,0),(15,0,0),(30,0,0),(45,-1,0),
                     (60,0,0),(75,0,0),(90,0,0)]

# Parse high-moon (apogee) procedure, excluding both ambiguous additive
# epoch constants. The first quotient yields degrees and sexagesimal fraction,
# the second integer quotient yields arcminutes.
def high_moon_arcminutes(D):
    assert isinstance(D,int) and D>=0
    return 60*(D//9)+(60*(D%9))//9+D//60

RATE_DEG_PER_DAY=Fraction(401,3600)
RATE_ARCMIN_PER_DAY=Fraction(401,60)
CYCLE_DAYS=Fraction(1296000,401)
assert RATE_DEG_PER_DAY == Fraction(1,9)+Fraction(1,3600)
assert CYCLE_DAYS==360/RATE_DEG_PER_DAY
# 180-day full rounding phase cycle (lcm of 9 and 60).
def exact_floor_high_moon(D):
    return (401*D)//60

phase_errors=Counter(high_moon_arcminutes(D)-exact_floor_high_moon(D)
                     for D in range(180))
assert phase_errors == Counter({0:120,-1:60}),phase_errors
assert high_moon_arcminutes(180)-high_moon_arcminutes(0)==1203

# From Cidambi/Montelle/Plofker (2024) Table 1.
INDIAN_APOGEE={
 "Arya":Fraction(488219*360,1577917500),
 "Saura":Fraction(488203*360,1577917828),
 "Brahma":Fraction(488105858*360,1577916450000),
}
D=20819 # 657 to 714 model mean/civil day span
error_ary=(RATE_DEG_PER_DAY-INDIAN_APOGEE["Arya"])*D
error_saura=(RATE_DEG_PER_DAY-INDIAN_APOGEE["Saura"])*D
error_brahma=(RATE_DEG_PER_DAY-INDIAN_APOGEE["Brahma"])*D
assert 0<error_ary<error_saura<error_brahma
assert float(error_ary)<0.05 and float(error_saura)>0.12

if __name__=="__main__":
    print("15-degree cumulative table, sun/moon arcminutes")
    for i in range(7): print(f"{15*i:3d} deg: {S_NODES[i]:3d} / {M_NODES[i]:3d}")
    print("Al-Khwarizmi two max parameters (arcmin):",AL_KHWARIZMI_MAX)
    print("Ptolemy negative control (arcmin):",PTOLEMY_MAX)
    print("Sine-control (angle, solar residual, lunar residual):",sine_checks)
    print("High-moon rate degrees/day:",float(RATE_DEG_PER_DAY),
          "period days:",float(CYCLE_DAYS))
    print("High-moon integer minus exact floor across full 180-day phase:",
          dict(phase_errors))
    for name,rate in INDIAN_APOGEE.items():
        print(name,"apsidal period days:",float(360/rate),
              "57-year slope-only delta degrees:",float((RATE_DEG_PER_DAY-rate)*D))
    print("PASS: E1 table and rational-rate fingerprints; E3 not claimed.")
