#!/usr/bin/env python3
"""J160: two quoted historical traditions and sexagenary/calendar integrity.
Sources: NAJDA 'Shiryo', vol 389, PDF index2-3 (images); NAOJ lunar calendar
1018 and Senmyoreki explanation. The 'Shiryo' is a LATER COMPILATION quoting
Nihon Kiryaku and Shoyuki, NOT two independently examined contemporaneous MSS.
Only Python standard library, no astronomical ephemeris.
"""
from datetime import date
stems="甲乙丙丁戊己庚辛壬癸"
branches="子丑寅卯辰巳午未申酉戌亥"
cycle=[stems[i%10]+branches[i%12] for i in range(60)]
assert len(set(cycle))==60
start=cycle.index("庚寅")
def label(day): return cycle[(start+day-1)%60]
assert [label(d) for d in (1,2,5,6,16,29)]==["庚寅","辛卯","甲午","乙未","乙巳","戊午"]
assert label(5)!="甲子"   # potential heading/OCR misreading in later compilation
# only within-Oct-Dec elapsed days from modern date objects, Julian offsets match
# within these dates (the leap calendar difference is irrelevant).
assert (date(1018,12,10)-date(1018,11,11)).days==29
assert (date(1018,11,26)-date(1018,11,11)).days+1==16
assert (date(1018,12,10)-date(1018,11,10)).days==30
assert (date(1018,11,26)-date(1018,11,10)).days+1==17
# Pure threshold: 6300/8400 = 3/4 of a day. An approximate 18:00
# clock time cannot resolve whether exact historical model is before threshold.
from fractions import Fraction as F
assert F(6300,8400)==F(3,4)
print("verified historical tenth month: 1018-11-11 (Julian) 庚寅朔, small 29d")
print("day5/6 sexagenary labels:", label(5), label(6))
print("1018-11-26 is 10th-month day16 under later compilation, day17 under no-shift.")
print("The archive 'Shiryo' transcribes two named old texts but is itself a later witness.")
print("NO inference of exclusive Futian, and no independent original manuscript check yet.")
