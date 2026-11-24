#!/usr/bin/env python3
from collections import Counter
import json
H=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
B=list("子丑寅卯辰巳午未申酉戌亥")
G=list("甲乙丙丁戊己庚辛壬癸")
N=list("金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水")
NUM=dict(水=2,木=3,金=4,土=5,火=6)
def jdn(y,m,d):
    a=(14-m)//12;y+=4800-a;m+=12*a-3
    return d+(153*m+2)//5+365*y+y//4-32083
def stem(y,b):return (2*(y%5)+2+(b-2)%12)%10
def bureau(y,b):
    i=next(i for i in range(60) if i%10==stem(y,b) and i%12==b)
    return NUM[N[i//2]]
def zi(n,d):
    q=(d+n-1)//n;r=n*q-d
    return (1+q+(-r if r%2 else r))%12
def stars(z):return tuple((z+x)%12 for x in [0,-1,-3,-4,-5,-8])+tuple((4-z+x)%12 for x in [0,1,2,3,4,5,6,10])
def check():
    j=jdn(1171,10,31);assert j==2149069
    assert [H[(j+x+11)%28] for x in [-118,-88,-59,-30,0,29,59]]==list("毕参井鬼星张轸")
    cases=[(2,1,"丑"),(2,2,"寅"),(3,1,"辰"),(3,2,"丑"),(4,1,"亥"),(4,2,"辰"),(5,1,"午"),(5,2,"亥"),(6,1,"酉"),(6,2,"午"),(6,4,"辰")]
    assert all(B[zi(n,d)]==a for n,d,a in cases)
    delta=Counter();rel=Counter();changes=0
    for y in range(5):
        for b in range(12):
            n,n2=bureau(y,b),bureau(y,(b+1)%12)
            changes+=n!=n2
            for d in range(1,31):
                z,z2=zi(n,d),zi(n2,d)
                delta[(z2-z)%12]+=1
                rel[sum((a-b)%12!=(c-b-1)%12 for a,c in zip(stars(z),stars(z2)))]+=1
    assert changes==30 and [delta[i] for i in range(12)]==[960,80,97,75,84,67,57,53,84,63,98,82]
    assert rel=={14:1638,6:82,8:80}
    return dict(status="E1_CONDITIONAL_PASS",xia1171_unbracketed=1,xia1171_restored=5,xia1171_inferred_not_scored=1,source_zi_anchors=11,full_150_source_table="NOT_VERIFIED",changed_bureau=changes,states=1800,delta=delta,relative_stars_changed=rel,S1=0,E3=0,E4=0,E5="OPEN",remote_CI="NOT_RUN")
if __name__=="__main__":print(json.dumps(check(),ensure_ascii=False,indent=2))
