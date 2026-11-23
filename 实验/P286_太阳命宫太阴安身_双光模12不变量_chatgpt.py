#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P286 standard-library E1 branch mathematics; NOT attested historical chart."""
import json
from collections import Counter

def ming(s, h): return (s + 3 - h) % 12
def moon_to_you(l, h): return (l + 9 - h) % 12
def ming_opposite(s, h): return (ming(s, h) + 6) % 12
def moon_direct(l): return l

def audit():
    counts = Counter()
    for s in range(12):
        for l in range(12):
            for h in range(12):
                m = ming(s,h)
                a = moon_to_you(l,h)
                b = ming_opposite(s,h)
                c = moon_direct(l)
                assert (a-m)%12 == (l-s+6)%12
                assert (a-b)%12 == (l-s)%12
                assert (a==b) == (l==s)
                assert (a==c) == (h==9)
                counts["total"] += 1
                counts["A_equals_B"] += (a==b)
                counts["A_equals_C"] += (a==c)
                counts["all_equal"] += (a==b==c)
                # Conditional season reference (not historical lunar-set formula)
                for rising,western,delta in [(4,8,4),(2,10,8)]:
                    M = (s+rising-h)%12
                    B = (l+western-h)%12
                    assert (B-M)%12 == (l-s+delta)%12
    expected = {"total":1728,"A_equals_B":144,"A_equals_C":144,"all_equal":12}
    assert dict(counts) == expected, counts
    assert [moon_to_you(l,8) for l in (0,3,6,9)] == [1,4,7,10]
    return expected

if __name__ == "__main__":
    print(json.dumps({"status":"E1_PASS_if_run","counts":audit(),
                      "source_image_fine_cells_verified":0,
                      "E3_actual_historical_birth":0,
                      "E4_complete_historical_chart":0},
                     ensure_ascii=False,sort_keys=True))