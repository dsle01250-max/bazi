#!/usr/bin/env python3
"""P302. E2 text transcription, no original physical manuscript claim."""
from collections import Counter
import json
B=list("子丑寅卯辰巳午未申酉戌亥")
RAW={2:[[22,23],[1,24,25],[2,3,26,27],[4,5,28,29],[6,7,30],[8,9],[10,11],[12,13],[14,15],[16,17],[18,19],[20,21]],
3:[[25],[2,28],[3,9],[6,8],[1,9,11],[4,12,14],[7,15,17],[10,18,20],[13,21,23],[16,24,26],[19,27,29],[22,30]],
4:[[5],[3,9],[4,7,13],[8,11,17],[2,12,15,21],[6,16,19,25],[10,20,23,29],[14,24,27],[18,28],[22],[26],[1]],
5:[[7],[4,12],[5,9,17],[10,14,22],[3,15,19,27],[8,20,24],[1,13,25,29],[6,18,30],[11,23],[16,28],[21],[2,26]],
6:[[9,19],[5,15,25],[6,11,21],[12,17,27],[4,18,23],[10,24,29],[2,16,30],[8,22],[14,28],[1,20],[7,26],[3,13]]}
A=(0,-1,-3,-4,-5,-8)
F=(0,1,2,3,4,5,6,10)
def zi(n,d):
    q=(d+n-1)//n;r=n*q-d
    return (1+q+(-1)**r*r)%12
def check():
    counts=Counter();exceptions=[]
    for n,rows in RAW.items():
        for d in range(1,31):
            s=[i for i,ds in enumerate(rows) if d in ds];z=zi(n,d)
            counts["source_entries"]+=len(s)
            counts["matching_entries"]+=s.count(z)
            if s==[z]:counts["unique_match"]+=1
            else:
                counts["missing" if not s else "ambiguous" if len(s)>1 else "wrong"]+=1
                exceptions.append((n,d,[B[x] for x in s],B[z]))
    assert counts==dict(source_entries=149,matching_entries=148,unique_match=147,missing=2,ambiguous=1)
    assert exceptions==[(3,5,[],"寅"),(3,9,["寅","辰"],"辰"),(4,30,[],"亥")]
    patterns=[]
    for z in range(12):
        p=[(z+a)%12 for a in A];q=[(4-z+b)%12 for b in F]
        co=tuple((i,j) for i,x in enumerate(p) for j,y in enumerate(q) if x==y)
        assert (q[1]-p[2])%12==(8-2*z)%12
        assert len(set(p+q))==14-len(co)
        assert all((4+F[j]-A[i])%2==0 for i,j in co)
        patterns.append(co)
    assert len(set(patterns))==6 and patterns[:6]==patterns[6:]
    assert [len(c) for c in patterns]==[4,4,2,4,4,6]*2
    diffs={d:[(8-2*zi(n,d))%12 for n in range(2,7)] for d in (1,15)}
    assert diffs=={1:[6,0,10,8,2],15:[4,8,0,0,6]}
    return dict(status="E1_CONDITIONAL_PASS",counts=counts,exceptions=exceptions,
                patterns=6,dual_star_palaces=[len(c) for c in patterns],sun_moon_differences=diffs,
                physical_original_read=0,E3=0,E4=0,E5="OPEN",remote_CI="NOT_RUN")
if __name__=="__main__":
    print(json.dumps(check(),ensure_ascii=False,indent=2))
