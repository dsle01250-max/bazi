# F2bq: frozen F2bl core, exact Fraction execution; assembled CLI NOT_RUN independently.
# F2bl: exact arithmetic core executed in Python; assembled standalone entry not independently run.
# No modern ephemeris used. Quarter anchor candidate, not a full reconstruction of nine-path longitude.
from fractions import Fraction as F
from bisect import bisect_right
import statistics as st
import json
U=8400; S=40000; DAY=U*S
Ytick=3068055*S; Ptick=248057*S; Atick=23145819*400
N=7070138
Y=F(3068055,8400)
Z=365+F(2153,8400)+F(299,8400*300)
Q=[0,91+F(2638,8400)+F(599,4*300*8400),182+F(5276,8400)+F(599,2*300*8400),273+F(7915,8400)+F(299,2*300*8400),Z]
V1=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234]
V2=[1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
K=[0]
for e in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]: K.append(K[-1]+Ytick//24-e*100*S)
Csol=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):return abs(a)//abs(b)*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=min(len(tab)-2,bisect_right([p[0] for p in tab],x)-1)
    l,a=tab[i];h,b=tab[i+1];return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*Atick//2
    for i,v in enumerate(ar):mt.append((h+i*DAY,v*S*(-1 if side else 1)))
    mt.append((h+Atick//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(Atick,0)]);solar=list(zip(K,[v*S for v in Csol]))
def phase_time(n):
    t=n*Ptick//4
    return t+lerp(solar,t%Ytick)+lerp(mt,t%Atick)
def sun(t):
    n,p=divmod(t,Ytick); i=min(23,bisect_right(K,p)-1)
    return Z*(n+F(i,24)+F(p-K[i],24*(K[i+1]-K[i])))
def arate(day):
    p=day*DAY%Atick; side=int(p>=Atick//2); v=p-side*(Atick//2)
    return (V1,V2)[side][min(13,v//DAY)]
def anchor(n):
    t=phase_time(n);d,f=divmod(t,DAY);m=sun(t)+F(n,4)*Z
    return t,d,m*84-arate(d)*F(f,DAY)
L=[(27,40),(27,29),(26,74),(26,10),(25,9),(23,74),(22,42),(21,10),(19,75),(18,74),(18,10),(17,55),(17,44),(17,55),(18,10),(18,74),(19,75),(21,10),(22,42),(23,74),(25,9),(26,10),(26,74),(27,29)]
Ltab=list(zip(K,[84*a+b for a,b in L]+[84*L[0][0]+L[0][1]]))
def leak(day):
    p=day*DAY%Ytick;i=min(23,bisect_right(K,p)-1)
    return F(Ltab[i][1],8400)+F((Ltab[i+1][1]-Ltab[i][1])*(p-K[i]),8400*(K[i+1]-K[i]))

from collections import Counter
def rawint(t,u):
    if u<t:return -rawint(u,t)
    a=t//1;b=u//1
    if a==b:return arate(a)*(u-t)
    return arate(a)*(a+1-t)+sum(arate(d) for d in range(a+1,b))+arate(b)*(u-b)
def ev(n):
    t=phase_time(n);d,r=divmod(t,DAY)
    return (n,t,d,F(r,DAY),(sun(t)+F(n,4)*Z)*84)
def label(e,div,rule='dawn'):
    n,t,d,f,m=e;l=leak(d)
    if n%4==0:
        p=t%Ytick
        threshold=F(3,4)-(F(Ltab[6][1],8400)-l)/div if K[6]<=p<K[18] else F(3,4)
        return d+int(f>=threshold)
    return d-int(f<(l if rule=='dawn' else (1-l if n%4 in [1,2] else l)))
def ref(e,day,mode):
    l=leak(day);return day+(l if mode=='m' else 1-l)
def calc(w):
    lo=(N+71*w)*Ytick//Ptick;hi=(N+71*(w+1))*Ytick//Ptick
    E=[ev(n) for n in range(4*lo,4*hi+1)]
    labs={j:[label(e,j) for e in E] for j in [3,5]}
    alt=[label(e,5,'phase') for e in E]
    out={}
    out['events']=len(E)-1
    out['promotions']={j:sum(labs[j][i]!=E[i][2] for i in range(0,len(E)-1,4)) for j in [3,5]}
    out['retreat_dawn']=sum(labs[5][i]!=E[i][2] for i in range(len(E)-1) if i%4)
    out['retreat_phase']=sum(alt[i]!=E[i][2] for i in range(len(E)-1) if i%4)
    out['version_differences']=sum(labs[3][i]!=labs[5][i] for i in range(0,len(E)-1,4))
    out['month_lengths']={j:dict(Counter(labs[j][i+4]-labs[j][i] for i in range(0,len(E)-1,4))) for j in [3,5]}
    out['month_length_diff']=sum(labs[3][i+4]-labs[3][i]!=labs[5][i+4]-labs[5][i] for i in range(0,len(E)-1,4))
    base=[];gaps=[];corrected=[];shifted=0;eq=0;naive=[]
    for i,(e,h) in enumerate(zip(E,E[1:])):
        n,t,d,f,m=e;nn,tt,b,g,mm=h
        phys=F(t,DAY);ph2=F(tt,DAY)
        mode='e' if i%4<2 else 'm'
        r1=ref(e,d,mode);r2=ref(h,b,mode)
        q1=ref(e,labs[5][i],mode);q2=ref(h,labs[5][i+1],mode)
        raw=sum(arate(k) for k in range(d,b))
        a=m-arate(d)*f;y=mm-arate(b)*g
        res=y-a-raw
        base.append(abs(res/(b-d)))
        D1=mm-m+rawint(ph2,r2)-rawint(phys,r1)
        D2=mm-m+rawint(ph2,q2)-rawint(phys,q1)
        B1=rawint(r1,r2);B2=rawint(q1,q2)
        if D1-B1==D2-B2==mm-m-rawint(phys,ph2)==res:eq+=1
        shifted+=(r1!=q1 or r2!=q2)
        corrected.append(abs((D2-B2)/(q2-q1)))
        wrong1=m+arate(labs[5][i])*(q1-labs[5][i]-f)
        wrong2=mm+arate(labs[5][i+1])*(q2-labs[5][i+1]-g)
        naive.append(abs((wrong2-wrong1)-D2)/84)
        if i%4==1:
            dawn=ref(h,b,'m');dusk=ref(h,b,'e')
            gaps.append(rawint(dawn,dusk)/84)
    out.update(baseline_mean=float(st.mean(base)),closure=eq,shifted_intervals=shifted,bridge_min=float(min(gaps)),bridge_mean=float(st.mean(gaps)),bridge_max=float(max(gaps)),wrong_mae=float(st.mean(naive)),wrong_max=float(max(naive)),wrong_nonzero=sum(x!=0 for x in naive),civil_mean_abs_rate=float(st.mean(corrected)))
    out['version_cases']=[(e[0]//4,e[2],float(e[3]),float(leak(e[2])),label(e,3)-e[2],label(e,5)-e[2]) for e in E[:-1:4] if label(e,3)!=label(e,5)]
    assert eq==len(E)-1
    return out
if __name__=='__main__':
    print(json.dumps([calc(w) for w in [-1,0,1]],indent=2))
