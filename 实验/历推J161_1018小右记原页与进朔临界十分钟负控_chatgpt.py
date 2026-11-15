#!/usr/bin/env python3
"""J161: direct Shoyuki manuscript-date reading and threshold discriminant.
Sources:
  - NAJDA 160-0228 volume 0031, winter of Kannin 2 (1018), 1684-era copy:
    https://commons.wikimedia.org/wiki/File:NAJDA-160-0228_小右記_寛仁2年冬.pdf
    PDF index 2 '十月一日庚寅', index 3 '五日甲午' in actual scan.
  - Ogawa (1942), Tenmon Geppo 35(8) p94, index2, table B:
    https://www.asj.or.jp/geppou/archive_open/1942/pdf/194208.pdf
    1018 month10 entry '25.743 己丑'; seasonal-limit discussion +/-84 parts.
This does not reconstruct ancient moon conjunction or prove Futian use.
"""
from fractions import Fraction as Q
from datetime import date

stems = "甲乙丙丁戊己庚辛壬癸"
branches = "子丑寅卯辰巳午未申酉戌亥"
sexagenary = [stems[i % 10] + branches[i % 12] for i in range(60)]
assert len(sexagenary) == len(set(sexagenary)) == 60

def sex_on_month_day(n):
    return sexagenary[(sexagenary.index("庚寅") + n - 1) % 60]
assert sexagenary.index("己丑") == 25
assert sexagenary.index("庚寅") == 26
assert [sex_on_month_day(d) for d in (1, 2, 5, 6, 16, 29, 30)] == [
    "庚寅", "辛卯", "甲午", "乙未", "乙巳", "戊午", "己未"
]

# Day intervals: date is used ONLY to subtract spans wholly within Nov/Dec
# 1018. These Julian-calendar spans equal the corresponding naive dates.
assert (date(1018,12,10)-date(1018,11,11)).days == 29
assert (date(1018,11,26)-date(1018,11,11)).days == 15

# Ogawa p94: 25.743 is his reconstructed serial day + fraction,
# NOT a 1018-vintage decimal time written by a Japanese calendar maker.
reconstructed_fraction = Q(743,1000)
standard_advance_threshold = Q(6300,8400)
margin = standard_advance_threshold-reconstructed_fraction
assert standard_advance_threshold == Q(3,4)
assert margin == Q(7,1000)
assert margin*8400 == Q(294,5)    # 58.8 units of an 8400-part day
assert margin*24*60 == Q(252,25)  # 10.08 minutes

# Ogawa remarks that seasonal shifts of the advancing limit can be
# as large as 84 parts, magnitude 14.4min > 10.08min margin.
seasonal_bound = Q(84,8400)
assert seasonal_bound > margin
assert Q(6300-84,8400) < reconstructed_fraction
assert reconstructed_fraction < Q(6300+84,8400)

# If .743 is rounded to nearest .001 of a day, gap to .750 still
# lies in this closed envelope; no exact original remaining fraction!
half_ulp = Q(1,2000)
margin_min = (margin-half_ulp)*1440
margin_max = (margin+half_ulp)*1440
assert (margin_min,margin_max)==(Q(234,25),Q(54,5))  # 9.36-10.80min
print("manuscript day 1/5:",sex_on_month_day(1),sex_on_month_day(5))
print("Ogawa 1942 fixed-6300 threshold margin (minutes):",float(margin*1440))
print("uncertainty from .743 three-decimal rounding:",float(margin_min),float(margin_max))
print("Ogawa discussion of seasonal threshold change: +/-84/8400 day=14.4min")
print("NO unadjusted Senmyo lunar-moment or historical seasonal limit derived.")
