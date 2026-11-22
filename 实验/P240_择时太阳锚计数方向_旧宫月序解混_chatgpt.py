#!/usr/bin/env python3
"""P240: conditional E1 algebra only, not a historical E3/E4/E5 verification.
Brach index 子0..亥11; solar and month anchors MUST remain typed independently.
"""
from collections import Counter
from itertools import product

BR = '子丑寅卯辰巳午未申酉戌亥'
def name(n): return BR[n % 12]
def traditional(S, R, H): return (S + R - H) % 12
def sunrise_forward(S, R, H): return (S + H - R) % 12
def alternate_negcontrol(S, R, H): return (R + H - S) % 12

def test_direction():
    shapes = Counter()
    agreements = Counter()
    for S, R, H in product(range(12), repeat=3):
        a, b, c = traditional(S,R,H), sunrise_forward(S,R,H), alternate_negcontrol(S,R,H)
        shapes[len({a,b,c})] += 1
        agreements['a_b'] += (a == b)
        agreements['a_c'] += (a == c)
        agreements['b_c'] += (b == c)
        assert (a == b) == ((H-R) % 6 == 0)
        assert (a == c) == ((S-H) % 6 == 0)
        assert (b == c) == ((S-R) % 6 == 0)
    assert shapes == Counter({3: 960, 2: 720, 1: 48}), shapes
    assert agreements == Counter({'a_b':288, 'a_c':288, 'b_c':288}), agreements
    print('DIRECTION PASS 1728 inputs; all distinct 960; exactly two equal 720; all equal 48; each pair 288 equal')
    for season, S,R,H in [('winter',1,4,6), ('summer',7,2,6)]:
        print('CONSTRUCTED',season,'Sun',name(S),'sunrise',name(R),'hour',name(H),
              'traditional',name(traditional(S,R,H)),
              'forward',name(sunrise_forward(S,R,H)),
              'control',name(alternate_negcontrol(S,R,H)))

def test_month_residual():
    cases=0
    zero_count=0
    for mc,mz,H,delta in product(range(1,13),range(1,13),range(12),(-1,0,1)):
        sun = (1-mc+delta) % 12
        solar_life = (sun+3-H) % 12
        c_life = (4-mc-H) % 12
        z_body = (mz+1+H) % 12
        residual = (solar_life+z_body-5)%12
        assert residual == (delta+mz-mc)%12
        assert (solar_life-c_life)%12 == delta%12
        cases+=1
        zero_count+=(residual==0)
    assert cases==5184 and zero_count==432
    print('MONTH RESIDUAL PASS 5184 typed inputs; zero residual 432: ZERO can hide offset cancellation')
    for delta,dmonth in [(0,0),(-1,0),(0,1),(-1,1),(0,-1),(-1,-1)]:
        print('CUT',f'solar_delta={delta:+d}',f'month_delta={dmonth:+d}',
              'residual', (delta+dmonth)%12)
    mc=4; H=2
    print('CONTROL four-month hour 寅: C_life',name(4-mc-H),'Z_body_m4',name(4+1+H),
          'Sun_life_pre',name((1-mc)+3-H),'Sun_life_post',name((1-mc-1)+3-H),
          'Z_body_m5',name(5+1+H))

if __name__=='__main__':
    print('P240 E1 ONLY; original 1582 ink S1 NOT READ, historical E3/E4/E5 NOT ESTABLISHED')
    test_direction()
    test_month_residual()
