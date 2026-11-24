#!/usr/bin/env python3
"""P303: E2 sourced rules and E1 synthetic input ablation; not a historical natal chart."""
from collections import Counter
from datetime import date
import json
B="子丑寅卯辰巳午未申酉戌亥"
G="甲乙丙丁戊己庚辛壬癸"
N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
LU=[2,3,5,6,5,6,8,9,11,0]
HUA=[
["廉贞","破军","武曲","太阳"],["天机","天梁","紫微","太阴"],
["天同","天机","文昌","廉贞"],["太阴","天同","天机","巨门"],
["贪狼","太阴","右弼","天机"],["武曲","贪狼","天梁","文曲"],
["太阳","武曲","太阴","天同"],["巨门","太阳","文曲","文昌"],
["天梁","紫微","天府","武曲"],["破军","巨门","太阴","贪狼"]]
AUX_NAMES=["左辅","右弼","文昌","文曲","三台","八座"]
def aux(m,d,h):
    l=(3+m)%12;r=(11-m)%12
    return dict(zip(AUX_NAMES,[l,r,(10-h)%12,(4+h)%12,(l+d-1)%12,(r-d+1)%12]))
def zi(n,d):
    q=(d+n-1)//n;r=n*q-d
    return (1+q+(-1)**r*r)%12
def chart(y,m,ma,d,h):
    M=(m+1-h)%12;S=(m+1+h)%12
    s=(2*(y%5)+2+(M-2)%12)%10
    i=next(i for i in range(60) if i%10==s and i%12==M)
    n=dict(水=2,木=3,金=4,土=5,火=6)[N[i//2]]
    z=zi(n,d);f=(4-z)%12
    pos={k:(z+v)%12 for k,v in zip(["紫微","天机","太阳","武曲","天同","廉贞"],[0,-1,-3,-4,-5,-8])}
    pos.update({k:(f+v)%12 for k,v in zip(["天府","太阴","贪狼","巨门","天相","天梁","七杀","破军"],[0,1,2,3,4,5,6,10])})
    pos.update(aux(ma,d,h));l=LU[y]
    pos.update({"禄存":l,"擎羊":(l+1)%12,"陀罗":(l-1)%12})
    return {"ming":B[M],"shen":B[S],"pillar":G[s]+B[M],"bureau":n,
            "positions":{k:B[v] for k,v in pos.items()},
            "hua_labels":HUA[y],"hua_palaces":[B[pos[x]] for x in HUA[y]]}
def check():
    counts=Counter()
    pairs=[("左辅","右弼"),("文昌","文曲"),("三台","八座")]
    for m in range(1,13):
        for d in range(1,31):
            for h in range(12):
                p=aux(m,d,h);p2=aux(m%12+1,d,h)
                assert all((p[a]+p[b])%12==2 for a,b in pairs)
                yes=[p[a]==p[b] for a,b in pairs]
                assert yes==[m in (4,10),h in (3,9),(m+d)%6==5]
                assert [(p2[a]-p[a])%12 for a in AUX_NAMES]==[1,11,0,0,1,11]
                counts[sum(yes)]+=1
    assert counts=={0:2500,1:1500,2:300,3:20}
    rows=[]
    for d in (15,16):
        for m in (6,7):
            for ma in (6,7):
                r=chart(3,m,ma,d,3)
                assert r["bureau"]==6
                assert r["hua_palaces"]==(["辰","申","子","午"] if d==15 else ["亥","丑","巳","丑"])
                assert r["positions"]["紫微"]==("丑" if d==15 else "午")
                assert r["positions"]["天府"]==("卯" if d==15 else "戌")
                if d==16: assert (r["positions"]["三台"]==r["positions"]["八座"])==(ma==7)
                rows.append(dict(day=d,main_month=m,aux_month=ma,**r))
    assert [date(1987,8,d).toordinal()+1721425 for d in (9,10)]==[2447017,2447018]
    assert chart(4,6,6,15,3)["hua_palaces"][2]=="巳"
    assert chart(4,6,7,15,3)["hua_palaces"][2]=="辰"
    return dict(status="E1_CONDITIONAL_PASS",pair_counts=counts,rows=rows,S1=0,E3=0,E4=0,E5="OPEN",remote_CI="NOT_RUN")
if __name__=="__main__":print(json.dumps(check(),ensure_ascii=False,indent=2))
