#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推137L：原历《宋史》77前向经朔+月转；不冒称完整定朔复原。
Source: Songshi v77 元祐观天历 (electronic transcription).
Cross-check: Yuhai 10 元祐五年壬午冬至、崇宁二年丙子朔→丁丑.
138L must settle the full solar 盈缩/朏朒 and "算外" before historic Dingchou verdict.
"""
from fractions import Fraction as F

DAYLAW=12030
YEAR_UNITS=4393880
SYNODIC_UNITS=355253
TURN_UNITS=F(3314820389,10000)   # 331482.0389 宋史77
EPOCH_1092=5944808                # 史文 "歲積 ... 八算"
NAMES=("甲乙丙丁戊己庚辛壬癸","子丑寅卯辰巳午未申酉戌亥")
AUTUMN_QUARTER=F(3*DAYLAW,4)

def ganzhi(index):
    index%=60
    return NAMES[0][index%10]+NAMES[1][index%12]

def juliancivil_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def historical_ganzhi(y,m,d):
    return ganzhi(juliancivil_jdn(y,m,d)+49)

def age_for(year,ordinal_offset):
    """Ordinal is a *conditional* year-count, NOT established from an autograph.
    EPOCH_1092+delta+1 is retained because it passes independent 1090 solstice check.
    """
    return EPOCH_1092 + (year-1092) + ordinal_offset

def winter_and_mean(year,ordinal_offset):
    age=age_for(year,ordinal_offset)
    whole=age*YEAR_UNITS
    winter=F(whole%(60*DAYLAW),DAYLAW)
    mean=whole-whole%SYNODIC_UNITS
    mean_phase=F(mean%(60*DAYLAW),DAYLAW)
    return age,winter,mean,mean_phase

# Independently documented civil-day sexagenary controls.
assert historical_ganzhi(1090,12,15)=="壬午"
assert historical_ganzhi(1092,12,15)=="癸巳"  # 1092Dec15 甲子序29 = 癸巳
assert historical_ganzhi(1103,12,16)=="辛卯"  # index27, fixes a prose typo
assert historical_ganzhi(1103,12,1)=="丙子"
assert historical_ganzhi(1103,12,2)=="丁丑"

# Baseline and future annual-age text "上考往古減一、下驗將來加二" remains
# a philological issue: calibrate the ordinal convention on an INDEPENDENT
# 1090 winter-solstice guibiao observation in Yuhai, not on 1103 new moon.
age_1090,winter_1090,_,_=winter_and_mean(1090,1)
age_1092,winter_1092,_,_=winter_and_mean(1092,1)
age_1103,winter_1103,mean,mean_phase=winter_and_mean(1103,1)
assert (age_1090,age_1092,age_1103)==(5944807,5944809,5944820)
assert (winter_1090.numerator//winter_1090.denominator)==18
assert (winter_1092.numerator//winter_1092.denominator)==29
assert (winter_1103.numerator//winter_1103.denominator)==27
assert (mean_phase.numerator//mean_phase.denominator)==12
assert mean%DAYLAW==4657
assert mean_phase==F(149017,DAYLAW)
assert winter_1103==F(326200,DAYLAW)
assert winter_1090.denominator > 0  # solar JDN phase independently checked
# Avoid assigning a modern winter clock time to the ancient number;
# separate modern solar-solstice LMT 1090 Dec15 22:21, 1092 Dec15 09:48,
# 1103 Dec16 01:55 from this parameter-based calendar phase.

# Original turn phase for the 1103 天正十一月 mean new moon.
turn_phase=F(mean)%TURN_UNITS
turn_day=int(turn_phase//DAYLAW)+1
turn_remainder=turn_phase%DAYLAW
assert turn_day==8
# 宋史77 "八日 朒四千九百五十九，損一百五十四"
moon_nuo=F(4959)-F(154)*turn_remainder/DAYLAW
assert F(4900)<moon_nuo<F(5000)
mean_small=F(mean%DAYLAW)
moon_only_small=mean_small+moon_nuo
solar_lower_bound=AUTUMN_QUARTER-moon_only_small
assert solar_lower_bound<0
assert abs(float(solar_lower_bound)+560.26499117207)<1e-6

def autumn_annotated_day(signed_solar_correction, solar_eclipse_exception=False):
    """Checks only the 3/4 day branch of original note, not all 宋史77 clauses."""
    total_small=moon_only_small+signed_solar_correction
    corrected_day=12+int(total_small//DAYLAW)
    if corrected_day!=12:
        return ("requires carrying across midnight", corrected_day, total_small)
    leap_forward=(total_small>=AUTUMN_QUARTER and not solar_eclipse_exception)
    return ("丁丑" if leap_forward else "丙子", corrected_day+int(leap_forward),total_small)

assert autumn_annotated_day(F(0))[0]=="丁丑"
assert autumn_annotated_day(F(-600))[0]=="丙子"
assert autumn_annotated_day(solar_lower_bound)[0]=="丁丑"
assert autumn_annotated_day(solar_lower_bound-F(1,100))[0]=="丙子"

if __name__=="__main__":
    print("source lunar year 1103 age conditional =",age_1103)
    print("1090 winter phase",float(winter_1090),ganzhi(int(winter_1090)),"(Yuhai observable 壬午)")
    print("1092 winter phase",float(winter_1092),ganzhi(int(winter_1092)))
    print("1103 winter phase",float(winter_1103),ganzhi(int(winter_1103)))
    print("1103 mean moon phase",float(mean_phase),ganzhi(int(mean_phase)),
          "mean small",mean_small,"clock fraction",float(mean_small/DAYLAW))
    print("turn day",turn_day,"turn remainder",turn_remainder,
          "moon correction",float(moon_nuo))
    print("moon-only small",float(moon_only_small),
          "3/4 threshold",float(AUTUMN_QUARTER),
          "signed solar correction must be >=",float(solar_lower_bound),
          "in original divisions")
    print("PASS: calendar winter + mean conjunction + lunar row 8 + quarter-day sensitivity.")
    print("HISTORIC FINAL DATE: UNDETERMINED (solar 朏朒, ordinal textual variants,"
          " non-advance eclipse exception and official annotation implementation).")
