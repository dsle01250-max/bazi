#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J191 source-version three-field 8-state discriminator; not historical full reconstruction."""
from itertools import product
from fractions import Fraction as F
from math import floor, ceil
Q=F(15)+F(1835,8400)+F(5,8*8400)
TERMS=('立冬','小雪','大雪','冬至','小寒','大寒','立春')
PEAK,STEP=F(51),F(17)
start=TERMS.index('冬至')
assert PEAK/STEP==3
observed={
 'Yuan_XinTang_J187':('qi','大寒','yin_minus'),
 'NIKH_Chinese_E2':('day','大雪','yin_plus'),
 'NIKH_Korean_translation_E2':('qi','大雪','yin_plus')
}
classes={}
for freq,end,sign in product(('day','qi'),('大雪','大寒'),('yin_plus','yin_minus')):
    terminal=TERMS.index(end)+1
    if terminal<=start:
        value='chronological_reversal'
    elif freq=='day':
        value='early_exhaustion_requires_long_zero_plateau'
    else:
        assert terminal-start==3
        value='internally_executable_at_term_end'
    classes[(freq,end,sign)]=value
assert len(classes)==8
assert sum(x=='chronological_reversal' for x in classes.values())==4
assert sum(x=='early_exhaustion_requires_long_zero_plateau' for x in classes.values())==2
assert sum(x=='internally_executable_at_term_end' for x in classes.values())==2
assert classes[observed['NIKH_Chinese_E2']]=='chronological_reversal'
assert classes[observed['NIKH_Korean_translation_E2']]=='chronological_reversal'
assert classes[observed['Yuan_XinTang_J187']]=='internally_executable_at_term_end'
assert [int(PEAK-STEP*n) for n in range(4)]==[51,34,17,0]
assert TERMS[start+3]=='立春'
for fn in (floor,ceil,round):
    days=F(4)
    assert max(F(0),PEAK-STEP*fn(days))==0
    assert floor(days/Q)==0
    assert max(F(0),PEAK-STEP*floor(days/Q))==51
assert classes[('qi','大寒','yin_plus')]==classes[('qi','大寒','yin_minus')]
print('J191 lexical 8-state + seasonal gate regression PASS')
print('days_per_qi',float(Q),'three_qi',float(3*Q),'daily_zero',3)
print('classes',{v:list(classes.values()).count(v) for v in sorted(set(classes.values()))})
for name,triplet in observed.items():
    print(name,triplet,classes[triplet])
print('sign_unresolved; Han-source-original-scan_E3_OPEN')
