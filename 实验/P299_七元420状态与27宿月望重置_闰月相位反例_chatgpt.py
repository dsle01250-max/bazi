#!/usr/bin/env python3
# P299: typed E2 internal reconstruction, not an absolute historical epoch.
from math import gcd, lcm
import json
H=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
S=[x for x in H if x!="牛"]
phase=H.index("虚")
A=list("翼角氐心箕女室娄昴觜鬼星")
def month(m,d):
    assert 1<=m<=12 and 1<=d<=30
    return S[(S.index(A[m-1])+d-15)%27]
def check():
    rows=[''.join(H[(phase+60*k+15*j)%28] for j in range(4)) for k in range(7)]
    source=["虚张室轸","奎亢胃房","毕尾参斗","鬼女星危","翼壁角娄","氐昴心觜","箕井牛柳"]
    assert rows==source and len(set(''.join(rows)))==28
    assert gcd(60,28)==4 and lcm(60,28)==420 and gcd(15,28)==1
    pairs={(t%60,(phase+t)%28) for t in range(420)}
    assert len(pairs)==420
    assert pairs=={(g,h) for g in range(60) for h in range(28) if (h-g-phase)%4==0}
    cases=[(2,13,"翼"),(2,14,"轸"),(2,15,"角"),(2,16,"亢"),(2,17,"氐"),(2,5,"毕"),(12,1,"虚"),(12,15,"星")]
    assert all(month(m,d)==x for m,d,x in cases)
    assert all(S[(S.index(A[m-1])+d+12)%27]==month(m,d) for m in range(1,13) for d in range(1,31))
    assert month(12,30)=="室" # T2465 E2 says 星, unresolved, never overwrite source.
    leaps=[dict(length=L,continuous28=L%28,continuous27=L%27,repeat_month=0) for L in (29,30)]
    assert [(r["continuous28"],r["continuous27"],r["repeat_month"]) for r in leaps]==[(1,2,0),(2,3,0)]
    q=(418631-1+360)%420
    assert q==250 and q%60==10 and H[(phase+q)%28]=="牛"
    return dict(status="E1_CONDITIONAL_PASS",yuan_heads=rows,reachable_pair_count=len(pairs),
                pair_compatibility="h-g=2 mod4 (fixed phase)",
                month15=A,month1=[month(m,1) for m in range(1,13)],source_cases=cases,
                equivalent_abbreviation_month_day_cells=360,
                month12_day30_T1299_model="室",month12_day30_T2465_E2="星",
                leap_ablation=leaps,P298_BOVINE_CONDITIONAL_phase_example=q,
                absolute_epoch="UNLOCKED",S1=0,E3=0,E4=0,E5="OPEN",remote_CI="NOT_RUN")
if __name__=="__main__":
    print(json.dumps(check(),ensure_ascii=False,indent=2))
