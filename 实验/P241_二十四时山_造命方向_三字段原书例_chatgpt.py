#!/usr/bin/env python3
"""P241: documentary worked-example test in 《儒門崇理折衷堪輿完孝錄》卷二章42.
E2: same-book teaching example; not historical birth E3/E4, not physical ink S1.
The 24-position ring is NOT interchangeable with a 12-branch index.
"""
from collections import Counter
from itertools import product

RING = tuple("子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬")
BRANCHES = tuple("子丑寅卯辰巳午未申酉戌亥")
assert len(RING) == len(set(RING)) == 24
assert RING[::2] == BRANCHES
INDEX = {v: k for k, v in enumerate(RING)}

def forward(solar, reference_time, use_time):
    return RING[(INDEX[solar] + INDEX[use_time] - INDEX[reference_time]) % 24]

def reverse(solar, reference_time, use_time):
    return RING[(INDEX[solar] + INDEX[reference_time] - INDEX[use_time]) % 24]

def inspect_document():
    # Chapter 42 explicitly sets the example “正月太陽卯初三刻在子”.
    rows = [('乙', '癸'), ('辰', '丑'), ('巳', '艮')]
    match_f = match_r = 0
    for hour, recorded in rows:
        f = forward('子', '卯', hour)
        r = reverse('子', '卯', hour)
        match_f += f == recorded
        match_r += r == recorded
        print(f"ORIGINAL E2 use={hour} reported={recorded} forward={f} "
              f"reverse={r} forward_match={f==recorded} reverse_match={r==recorded}")
    assert match_f == 2 and match_r == 0
    print('E2 UNEMENDED: forward matches 2/3; reverse matches 0/3. NO all-pass claim.')
    # A hypothesis to verify in a source image, NOT a silent text correction.
    assert forward('子', '卯', '巽') == '艮'
    assert forward('子', '卯', '巳') == '寅'
    print('TEXT_VARIANT: 巽時→艮 would match; transmitted 巳時→艮 disagrees by one 24-step.')
    print('PROVENANCE: multiple electronic renderings of one work do not count as independent S1.')

def inspect_operator():
    equal = 0
    for solar, ref, use in product(RING, repeat=3):
        equal += forward(solar, ref, use) == reverse(solar, ref, use)
    assert equal == 24 * 24 * 2 == 1152
    print('24-STATE E1: 13824 inputs; forward/reverse equal 1152, distinct 12672.')
    # For branch-only times the 24-ring reduces exactly to the 12-ring;
    # for intermediate 乙/癸 etc the 12-ring is an invalid source representation.
    for s, r, h in product(BRANCHES, repeat=3):
        i, j, k = map(BRANCHES.index, (s,r,h))
        assert forward(s,r,h) == BRANCHES[(i+k-j)%12]
        assert reverse(s,r,h) == BRANCHES[(i+j-k)%12]
    assert '乙' not in BRANCHES and '癸' not in BRANCHES
    print('TYPE PASS: 1728 branch-only triples embed exactly, 乙時/癸山 need 24-state roles.')

def main():
    print('P241 E1 numerical test, E2 single-work example; NO S1 original leaf, E3, E4 or E5')
    inspect_document()
    inspect_operator()
    print('RESULT: DIRECTION_SUPPORT_FORWARD_CONDITIONAL; UNRESOLVED_巳_艮_MISMATCH')

if __name__ == '__main__':
    main()
