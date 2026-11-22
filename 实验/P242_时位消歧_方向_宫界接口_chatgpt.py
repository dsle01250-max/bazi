#!/usr/bin/env python3
"""P242 standalone 24-time-slot identity and source ambiguity tests.

Historical premises E2: 《儒門崇理折衷堪輿完孝錄》卷二第四十二章
'卯初三刻在子' and published worked list 乙->癸 辰->丑 巳->艮.
No claim to have read physical original ink (S1). Do not silently emend.
"""
from itertools import product
from collections import defaultdict

RING = tuple('子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬')
ZODIAC = tuple('子丑寅卯辰巳午未申酉戌亥')
assert len(RING) == 24 == len(set(RING))
assert RING[::2] == ZODIAC
IDX={k:i for i,k in enumerate(RING)}
SRC=[('乙','癸'),('辰','丑'),('巳','艮')]
def predict(t,sign,offset):return RING[(sign*IDX[t]+offset)%24]

def main():
    # Freeze 24-time interpretation: author explicitly anchors 卯初三刻 to 太陽子.
    anchor_offset=(IDX['子']-IDX['卯'])%24
    assert anchor_offset==18
    for t,reported in SRC:
        f=predict(t,+1,anchor_offset)
        r=predict(t,-1,(IDX['子']+IDX['卯'])%24)
        print(f'SOURCE time={t} target={reported} forward={f} reverse={r} match={int(f==reported)}/{int(r==reported)}')
    # Even without trusting source's anchor, the first two example outputs fix
    # signed ring increment and intercept; the third cannot be reconciled.
    matches=defaultdict(list)
    for sign,off in product((1,-1),range(24)):
        ok=tuple(i for i,(t,o) in enumerate(SRC) if predict(t,sign,off)==o)
        matches[ok].append((sign,off))
    assert matches[(0,1)]==[(1,18)]
    assert not matches.get((0,1,2))
    print('AFFINE IDENTIFICATION PASS: unique phase/orientation fits first two = (+1,18); NONE fits all three')

    # Two distinct one-token textual emendations both fully reconcile, so do not
    # privilege one merely because it is easy to suggest visually.
    emend_input=SRC[:2]+[('巽','艮')]
    emend_output=SRC[:2]+[('巳','寅')]
    for tag,rows in [('TIME 巳=>巽',emend_input),('RESULT 艮=>寅',emend_output)]:
        assert all(predict(t,1,18)==o for t,o in rows)
        print('EDIT_CANDIDATE PASS_CONDITIONAL:',tag,'3/3; not authorization to change source')

    # Distinct from a textual edit: colloquial broad 12-branch '巳時' includes
    # intervals before 巳初三刻 (24-slot 巽), within its middle (巳),
    # and after 巳正三刻 (丙). Need exact 刻 to disambiguate.
    broad_shi_slots=('巽','巳','丙')
    outputs=tuple(predict(t,1,18) for t in broad_shi_slots)
    assert outputs==('艮','寅','甲')
    print('BROAD_巳_hour INTERVAL-SENSITIVE: inputs', '/'.join(broad_shi_slots),
          'outputs', '/'.join(outputs),'; claimed 艮 is possible, not universal')

    # Exhaustive branch-only embedding: two 24-states per branch transition.
    for s,r,h in product(ZODIAC, repeat=3):
        i,j,k=(ZODIAC.index(x) for x in (s,r,h))
        f=RING[(IDX[s]+IDX[h]-IDX[r])%24]
        b=ZODIAC[(i+k-j)%12]
        assert f==b
    print('EMBED PASS 1728/1728 twelve-branch-only triples; intermediate 24 slots are not 12-branch typed')

    # Magnitude of direction discrimination unchanged from P241.
    eq=sum(1 for s,r,h in product(range(24), repeat=3)
           if (s+h-r)%24==(s+r-h)%24)
    assert eq==1152
    print('FULL_STATE PASS 13824; forward/reverse equal',eq,'different',13824-eq)
    print('HISTORY_GATE: full 24-slot historical algorithm E1/E2 INCONCLUSIVE; physical ink S1 BLOCKED')

if __name__=='__main__':main()
