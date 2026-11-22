#!/usr/bin/env python3
"""P238: Explicit direction gate for Chinese astral body palace, not predictive astrology.

E1 pure combinatorics; E2 documentary hypotheses only. Historical source from
1611 Xin ke Xing ping zong hui ming hai quan bian explicitly says solar 顺数至卯,
lunar 逆数至酉. Earlier P237 only implemented lunar 顺数至酉; that candidate
must be retained for reproducibility and separated from the documentary model.

Branch index: 子0丑1寅2卯3辰4巳5午6未7申8酉9戌10亥11.
"""
from itertools import product
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
B = {x: i for i,x in enumerate(BRANCHES)}


def four(s: int, l: int, h: int, r: int = 3):
    m = (s+r-h) % 12
    return {
        'M':m,
        'D_moon_direct':l,
        'LF_moon_forward_to_you':(l+9-h)%12,
        'LR_moon_reverse_to_you':(l+h-9)%12,
        'A_life_opposition':(m+6)%12,
    }


def exhaustive():
    counts = {4:0,3:0,2:0,1:0}
    pair = {('D','LF'):0,('D','LR'):0,('D','A'):0,('LF','LR'):0,('LF','A'):0,('LR','A'):0}
    for s,l,h in product(range(12),repeat=3):
        d = four(s,l,h)
        v = {'D':d['D_moon_direct'],'LF':d['LF_moon_forward_to_you'],
             'LR':d['LR_moon_reverse_to_you'],'A':d['A_life_opposition']}
        counts[len(set(v.values()))]+=1
        for a,b in pair:pair[a,b] += (v[a]==v[b])
        assert (v['LF']==v['LR']) == (h in (3,9))  # 2H == 18 mod12
        assert (v['D']==v['LF']) == (h==9)
        assert (v['D']==v['LR']) == (h==9)
        # Two distinguishable algebraic invariants at the same R=卯 anchor:
        # both-forward: B_F - M is fixed for S,L independently of birth hour.
        # solar-forward/lunar-reverse: B_R + M is fixed for S,L independently of hour.
        assert (v['LF']-four(s,l,h)['M'])%12 == (l-s+6)%12
        assert (v['LR']+four(s,l,h)['M'])%12 == (s+l-6)%12
    assert counts=={4:1080,3:480,2:156,1:12},counts
    assert pair=={('D','LF'):144,('D','LR'):144,('D','A'):144,
                  ('LF','LR'):288,('LF','A'):144,('LR','A'):144},pair
    return counts,pair


CASES = [
    ('虞學士', '乙未年四月二十九日午時', '酉','戌','午','午','命宮原文明示；身宮未見；歷年未定'),
    ('蔡樞密', '己丑年十二月二十七日申時', '子','寅','申','未','命宮據「未宮論」章名推定、太陽子/寅電子異文未解'),
]


def main():
    cnt,pair=exhaustive()
    print('P238: HISTORICAL DIRECTION GATE / E1 exhaustive, original exemplars E2 unverified')
    print('D=L; LF=L+9-H; LR=L+H-9; A=M+6; M=S+R-H mod12')
    print('counts by number of distinct output branches:',cnt)
    print('pairwise equality counts:',pair)
    print('LF==LR iff birth hour H is 卯 or 酉; choosing such hours cannot identify direction.')
    print('INVARIANT LF-M=(L-S+6)%12, but LR+M=(S+L-6)%12 for R=卯, regardless of birth hour')
    for name,date,s,l,h,m,flag in CASES:
        x=four(B[s],B[l],B[h],3)
        assert x['M']==B[m],(name,x)
        print('\n'+name+' '+date)
        print('source S='+s+' L='+l+' H='+h+' M='+m+'; B original unavailable')
        print('conditional R=卯: '+' '.join(f'{k}={BRANCHES[v]}' for k,v in x.items()))
        print('source caveat: '+flag)
        for r in ('寅','卯','辰'):
            y=four(B[s],B[l],B[h],B[r]);print('R='+r+' M='+BRANCHES[y['M']]+' LR='+BRANCHES[y['LR_moon_reverse_to_you']]+' A='+BRANCHES[y['A_life_opposition']])
    print('\nE1 PASS. S1 material original not independently read, E3 birth independently unverified, E4 5-field full chart zero, E5 source transmission open.')


if __name__ == '__main__':main()
