#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推147L：观天历整张28转日朏朒表的连续性审计、1116/1790判别区间。
Sources: Songshi 77 modern transcript (only to transcribe numbers):
https://m.donglishuzhai.net/chapter/4912.html
Earlier Qing Wuyingdian image verified at PDF page14:
https://commons.wikimedia.org/w/index.php?page=14&title=File:NLC016-HWRB201817020-1836_宋史_四百九十六卷目錄三卷_第17冊.pdf
Additional archival carriers (NOT image-read on the target cell):
https://commons.wikimedia.org/wiki/File:NLC892-312002017339-363629_二十四史_第124冊.pdf
https://www.digital.archives.go.jp/file/en/3602569
External textual collation (does not emend day27):
https://zh.wikisource.org/wiki/古今圖書集成考證/曆象彙編/曆法典
"""
from fractions import Fraction as F

D=12030
THRESH=F(3*D,4)           # only 《元祐观天历》 autumn-after-equinox branch
DAY_27_DELTA=674
# Positive signed 朒, negative signed 朏. Exactly one record per day, 1 through 28.
# Day 7,14,21,28 have "initial and final" segments, not one uniform daily rate.
START_MAGNITUDES=[
    0,1187,2276,3221,3986,4546,4869,4959,4805,4436,3842,3032,2053,954,
    270,1431,2483,3383,4094,4606,4885,4922,4724,4301,3644,2798,1116,674
]
SIGNED_START=[
    F(v if i<=14 else -v) for i,v in enumerate(START_MAGNITUDES,1)
]
# Signed net integral between day i and i+1 (1..27).
# Day7: +99 -9 => +90; day14: -954 -270 => -1224; day21: -82 +45=> -37.
SIGNED_NET=[
    1187,1089,945,765,560,322,90,-154,-369,-594,-810,-979,-1099,-1224,
    -1161,-1052,-900,-711,-512,-279,-37,198,423,657,846,1008,1116
]

def jumps(starts):
    assert len(starts)==28 and len(SIGNED_NET)==27
    return {
        day+1: starts[day]-(starts[day-1]+SIGNED_NET[day-1])
        for day in range(1,28)
        if starts[day] != starts[day-1]+SIGNED_NET[day-1]
    }

PRINTED=jumps(SIGNED_START)
assert PRINTED=={7:F(1),27:F(674),28:F(-674)},PRINTED
CORRECTED=SIGNED_START.copy()
CORRECTED[26]=F(-1790)  # D27 朏1790 is only a mathematical candidate
REPAIR_JUMPS=jumps(CORRECTED)
assert REPAIR_JUMPS=={7:F(1)}, REPAIR_JUMPS
assert sum(abs(v) for v in PRINTED.values())==F(1349)
assert sum(abs(v) for v in REPAIR_JUMPS.values())==F(1)

def annotated_day(h):
    """Assume mean+solar+printed lunar correction total=h ancient parts from
    ordinary day zero, and autumn 3/4-day advancement rule. Carries included."""
    h=F(h)
    carry=h//D
    remainder=h-carry*D
    return int(carry)+int(remainder>=THRESH)

def differing_for_h(h):
    """For the 27th day 朏 correction, emend 1790 rather than printed 1116
    moves the conditional calculated event 674 parts EARLIER."""
    return annotated_day(h)!=annotated_day(F(h)-DAY_27_DELTA)

# All possible integer small fractions of a normalized day: exact discriminator.
DIFFERS=[h for h in range(D) if differing_for_h(h)]
assert DIFFERS==list(range(9023,9697)),(len(DIFFERS),DIFFERS[:5],DIFFERS[-5:])
assert len(DIFFERS)==674
assert differing_for_h(THRESH)
assert differing_for_h(THRESH+F(673,1))
assert not differing_for_h(THRESH-F(1,2))
assert not differing_for_h(THRESH+674)
# In continuous fractions, 9022.5 <= h < 9696.5 is exactly the flip band.
for h in (F(0),F(100),F(673),F(674),F(9000),THRESH-F(1,2),THRESH+674,F(D-1)):
    assert not differing_for_h(h)
# For other seasons/earlier Song calendars this bound must NOT be reused.

if __name__=="__main__":
    print("Printed table discontinuities (at entering day index):",PRINTED)
    print("After single cell 27 Fei=1790 mathematical repair:",REPAIR_JUMPS)
    print("Day7 one-part mismatch remains: historical rounding/special-rate not recovered.")
    print("Autumn annotation day flips in integer h band:",
          DIFFERS[0],"...",DIFFERS[-1],
          "count",len(DIFFERS))
    print("Exact continuous h band:",THRESH,"<= h <",THRESH+DAY_27_DELTA)
    print("Expected shift in nominal event time (minutes):",float(F(674*1440,D)))
    print("PASS independent E1 table-integral/midnight-carry/advance-rule control.")
    print("NO Yuan/Ming manuscript reading yet. Qing Wuyingdian page14 prints 1116.")
