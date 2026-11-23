#!/usr/bin/env python3
"""P254: independently audit Ming seven-volume scanned-image navigation.
Only the index/sources are tested, not the unseen 'Jinshi' original plates.
"""
from collections import Counter
TOTAL, BOOK1, BOOK2 = 266, 129, 137
RANGES = {
    'front': (1,5), 'vol1': (5,39), 'vol2': (39,72),
    'vol3': (73,129), 'vol4': (130,158), 'vol5': (158,193),
    'vol6': (193,250), 'vol7': (250,266),
}
counts = Counter(page for start, end in RANGES.values() for page in range(start,end+1))
assert BOOK1+BOOK2 == TOTAL
assert sorted(counts)==list(range(1,TOTAL+1))
assert sum(counts.values()) == 271
assert sorted([p for p,n in counts.items() if n==2]) == [5,39,158,193,250]
assert max(counts.values())==2
assert RANGES['vol6'][1]-RANGES['vol6'][0]+1==58
assert (RANGES['vol6'][0]-BOOK1, RANGES['vol6'][1]-BOOK1)==(64,121)
print('P254 index E1 PASS | 8 reading units yield 271 displayed pages but 266 unique scans')
print('Five overlap scans exactly: 5 39 158 193 250')
print('Volume 6: global scans 193-250 inclusive (58) = book2 scans 64-121 inclusive')
print('S1 sample visual pages: 193(left, 孔仲尼之命) and 194(right, 子路之命; left, 颜亚圣之命)')
print('S1 target original Jinshi plate not sighted. ITEM-A and ITEM-B must not be merged.')
print('DO NOT promote site excerpt or page-range detection to plate identity.')
print('S1_SAMPLE=2 S1_JINSHI_TARGET=0 E3_BIRTH=0 E4_FULL=0 E5=OPEN')
