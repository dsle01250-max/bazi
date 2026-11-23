#!/usr/bin/env python3
"""P255 conditional catalogue-to-folio address bridge.
Only metadata alignment (E1), not original Ming plate eyewitness evidence.
"""
# Verified E2 order: public catalogue ids 41..153 have the same first & last titles
# as Ming juan-6 scan 193..250, but are not yet a verified one-to-one transcript.
N_ITEMS = 153 - 41 + 1
assert N_ITEMS == 113
# Catalogue: B = 138, juren = 139, A = 140, nashu = 141.
first_id,last_id=41,153
mapping={
 '孔仲尼':41, '子路':42, '颜亚圣':43,
 '进士B阴男金四':138, '举人':139, '进士A阳男木三':140, '纳粟':141,
 '张侍郎':153,
}
# The right half of scan 193 precedes the left half. Its left has the first chart.
# Global image g=194 gives right chart #2, left #3, and so forth.
def slot_by_ordinal(n):
    if n == 1:
        return (193,'left')
    image = 193 + n//2
    half = 'right' if n % 2 == 0 else 'left'
    return (image,half)
assert slot_by_ordinal(1)==(193,'left')
assert slot_by_ordinal(2)==(194,'right')
assert slot_by_ordinal(3)==(194,'left')
assert slot_by_ordinal(98)==(242,'right')
assert slot_by_ordinal(100)==(243,'right')
print('P255 SOURCE-ORDER BRIDGE: catalogue IDs 41..153, chart count =', N_ITEMS)
print('CALIBRATION 193-left #1, 194-right #2, 194-left #3; 250-right final #113')
for title,id in mapping.items():
    ordinal=id-first_id+1
    print(f'  {title}: catalogue {id}, ordinal {ordinal}, no-gap slot {slot_by_ordinal(ordinal)}')
# One unlisted half page is implied because #113 would otherwise land in scan249-left
# but archive metadata reports last chart in scan250-right. Without knowing where
# a gap occurs, the gap may fall before both, between, or after the two Jinshi.
# One extra half-slot changes 242-right->242-left and 243-right->243-left.
print('GAP-SENSITIVITY: if exactly one unlisted half-leaf before the case')
print('  B: scan242 right OR left; A: scan243 right OR left')
print('SEARCH WINDOW (catalogue identity not yet S1): original scans 242..244 inclusive, lower-book scans 113..115')
print('CLAIM STATUS: exact plate not viewed, 242-244 is prioritization only; S1_ITEM_A=0 S1_ITEM_B=0')
