#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P290 typed upper/lower palace audit from Wan Minying, E1+E2 electronic only.
No original imprint or independent birth data verified.
"""
import json
from collections import Counter
Z="子丑寅卯辰巳午未申酉戌亥"
def m12(n):return n%12
def ming(s,h,r=3):return m12(s+r-h)
def u(x,M,r=3):return m12(x+M-r) # upper->lower
def v(x,M,r=3):return m12(x+r-M) # lower->upper
def f_hour(x,h):return m12(x+3-h)
CASES=[
 ("Yu",9,6,6,"DIRECT",[(9,6),(10,7)]),
 ("Cai",0,8,7,"COMPOSED_SAME_CHAPTER",[(2,10),(1,9)]),
 ("AnDun",0,6,9,"DIRECT",[(5,11),(6,0),(0,6),(1,7)])
]
def audit():
    counts=Counter()
    details=[]
    for name,s,h,M,kind,pairs in CASES:
        assert ming(s,h)==M
        assert m12(M-s+h)==3
        for x,y in pairs:
            a=v(x,M);b=u(x,M);c=f_hour(x,h)
            assert a==y,(name,x,y,a)
            details.append({"name":name,"kind":kind,"earth":Z[x],
                            "target":Z[y],"V":Z[a],"U_wrong_direction":Z[b],
                            "hour_only":Z[c]})
            counts["n"]+=1;counts["V"]+=a==y;counts["U_wrong"]+=b==y
            counts["hour_only"]+=c==y
            counts["direct"]+=kind=="DIRECT"
            counts["composed"]+=kind!="DIRECT"
    assert dict(counts)=={"n":8,"V":8,"U_wrong":4,"hour_only":2,"direct":6,"composed":2}
    assert u(8,8)==1 and v(1,8)==8 # volume12 申上→丑下 and reverse
    summary=Counter()
    for s in range(12):
        for h in range(12):
            M=ming(s,h)
            for x in range(12):
                a=v(x,M);b=u(x,M);c=f_hour(x,h)
                assert a==m12(x+h-s)
                summary["total"]+=1
                summary["UV_equal"]+=a==b
                summary["V_hour_equal"]+=a==c
                for r in (2,3,4):
                    Mr=ming(s,h,r)
                    assert v(x,Mr,r)==a
                    assert m12(v(x,Mr,3)-v(x,Mr,r))==m12(3-r)
                    summary["seasonal_tests"]+=1
    assert dict(summary)=={"total":1728,"UV_equal":288,"V_hour_equal":144,"seasonal_tests":5184}
    return {"E1":"PASS", "named_events":dict(counts),"full_space":dict(summary),
            "shen_upper8_to_earth1":u(8,8),"shen_earth1_to_upper8":v(1,8),
            "E2_records":details,"S1_original_print":0,
            "E3_independent_birth":0,"E4_complete_chart":0}
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,sort_keys=True,indent=2))
