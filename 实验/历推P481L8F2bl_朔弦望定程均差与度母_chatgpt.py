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
def window(w):
    lo=(N+71*w)*Ytick//Ptick; hi=(N+71*(w+1))*Ytick//Ptick
    aa=[anchor(n) for n in range(4*lo,4*hi+1)]
    out=[];tw=[]
    for k,((t,a,x),(u,b,y)) in enumerate(zip(aa,aa[1:])):
        n=b-a; raw=sum(arate(d) for d in range(a,b)); target=y-x
        c=(target-raw)/n; q=int(c)
        assert raw+c*n==target
        out.append((n,float(c),float(target-raw),float(target-raw-q*n),min(arate(d)+float(c) for d in range(a,b)),float(abs(y-x-(raw-c*n))),float(abs(target-raw))))
        f=1-leak(a) if k%4<2 else leak(a); g=1-leak(b) if k%4<2 else leak(b)
        start=x+arate(a)*f; end=y+arate(b)*g
        raw2=raw+arate(b)*g-arate(a)*f
        delta=end-start-raw2
        cc=delta/(n+g-f)
        assert raw2+cc*(n+g-f)==end-start
        tw.append((float(c),float(cc),float(abs(c*(g-f))),float(g-f)))
    return out,tw
def metrics(ww):
    return [len(ww),min(x[0] for x in ww),max(x[0] for x in ww),min(x[1] for x in ww),max(x[1] for x in ww),st.mean(abs(x[1]) for x in ww),max(abs(x[3]) for x in ww),min(x[4] for x in ww),st.mean(x[6] for x in ww),st.mean(x[5] for x in ww)]
def twmet(r):
    return [len(r),max(abs(x[2]) for x in r),st.mean(x[2] for x in r),max(abs(x[0]-x[1]) for x in r),max(abs(x[3]) for x in r)]
old=1+F(106,120)+F(13,1800)+F(14,27000)
new=F(113,120)+F(7,1800)+F(5,4*27000)
rows=[window(w) for w in [-1,0,1]]
print(json.dumps(dict(Z=str(Z),Y=str(Y),quarter_residual=[str(q-i*Z/4) for i,q in enumerate(Q)],angle_mother=[str(F(120,84)),str(F(120,76))],old=str(old),new=str(new),old_minus_twice_new=str(old-2*new),cross_residual=str(363+F(66,84)-(360+4*new)),peak=float(F(722,120)*360/Z),windows=[metrics(x) for x,_ in rows],twilight=[twmet(x) for _,x in rows]),indent=2))
