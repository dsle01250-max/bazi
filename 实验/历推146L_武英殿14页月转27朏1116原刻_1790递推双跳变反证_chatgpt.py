#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推146L：目读清武英殿本宋史77卷第17册PDF14页左半叶，
第26/27/28转日累计朏积与损率的连续性反证。

STRICT EVIDENCE:
National Library of China / Eisei Bunko, 1916 Shanghai facsimile of Qing
Wuyingdian imprint; not the Yuan original:
https://commons.wikimedia.org/w/index.php?page=14&title=File:NLC016-HWRB201817020-1836_%E5%AE%8B%E5%8F%B2_%E5%9B%9B%E7%99%BE%E4%B9%9D%E5%8D%81%E5%85%AD%E5%8D%B7%E7%9B%AE%E9%8C%84%E4%B8%89%E5%8D%B7_%E7%AC%AC17%E5%86%8A.pdf

The physical leaf says:
26 日 損 1008, 朏 2798
27 日 損 1116, 朏 1116
28 日 (初)損 674, 朏 674.
These are exact readings; 1790 is an ALGORITHMIC EMENDATION CANDIDATE, not a
claimed inscription. The original large PDF wasn't extracted locally; a hosted
image preview was read by vision and page number 14 is the hosted PDF page.
Compare manuscript witnesses before replacing a printed source value.

The row-index '27' denotes [26,27) days into turning period when computing
ordinary linear daily corrections. D=12030 small fraction units per day.
"""
from fractions import Fraction as F

D = 12030
LUNAR_TURN_PARTIAL_LAST_DAY=6672
PRINT={
    26: {"fei":2798,"sun":1008},
    27: {"fei":1116,"sun":1116},
    28: {"fei":674,"initial_sun":674},
}
def end_fei(day):
    if day in (26,27):
        return F(PRINT[day]["fei"]-PRINT[day]["sun"])
    if day==28:
        return F(674)-F(674)*F(LUNAR_TURN_PARTIAL_LAST_DAY,LUNAR_TURN_PARTIAL_LAST_DAY)
    raise ValueError

d26_end=end_fei(26)
d27_start_print=F(PRINT[27]["fei"])
d27_end_print=end_fei(27)
d28_start=F(PRINT[28]["fei"])
assert d26_end == 1790
assert d27_start_print == 1116
assert d27_end_print == 0
assert d28_start == 674
# Two exact 674-part discontinuities at the two neighboring full-day boundaries.
assert d26_end-d27_start_print == 674
assert d28_start-d27_end_print == 674

# The unique one-cell repair holding 26th starting number, 26th loss, 27th
# loss, and 28th beginning number fixed:
CANDIDATE_DAY27_FEI=d26_end
assert CANDIDATE_DAY27_FEI==PRINT[27]["sun"]+PRINT[28]["fei"]==1790
for t in (F(0),F(1,5),F(1,2),F(4,5),F(1)):
    printed=F(1116)-F(1116)*t
    emended=F(1790)-F(1116)*t
    assert emended-printed == 674
assert F(1790)-F(1116)==674

delta_minutes=F(674*1440,D)
delta_seconds=F(674*86400,D)
assert 80 < delta_minutes < 81
assert 4840 < delta_seconds < 4842
# The sign of a syzygy correction using 朏减 means the emended model
# moves event time 674 units earlier than the printed branch for day27.
def correction_day27(phase_fraction, emend=False):
    assert F(0)<=phase_fraction<=F(1)
    start=F(1790 if emend else 1116)
    return -(start-F(1116)*phase_fraction)
for t in (F(0),F(1,3),F(2,3),F(1)):
    assert correction_day27(t,True)-correction_day27(t,False)==-674

# No user-specific/personal dates or historic day-label fitting are used.
if __name__=="__main__":
    print("Published Qing Wuyingdian at PDF page 14 row27:",PRINT[27])
    print("From day26:",d26_end,"From day28:",PRINT[27]["sun"]+d28_start)
    print("Two print-branch boundary jumps:",d26_end-d27_start_print,d28_start-d27_end_print)
    print("Unique conditional local emendation:",CANDIDATE_DAY27_FEI)
    print("Phase correction shift",float(delta_minutes),"minutes",
          float(delta_seconds),"seconds")
    print("PASS E1 local recurrence; E2 printed-image witness =1116.")
    print("NOT a proof the Yuan source had 1790; CADAL and early-print leaves UNREAD.")
