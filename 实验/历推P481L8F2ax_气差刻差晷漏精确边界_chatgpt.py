# P481L8F2ax — Python notebook core executed; assembled CLI not separately run.
from fractions import Fraction as F
import json
Y=F(3068055,8400)
r=[60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]
K=[F(0)]
for x in r: K.append(K[-1]+Y/24-F(x*100,8400))
quarters=[dict(index=i,days=str(K[i+6]-K[i]),residual=str(26*(K[i+6]-K[i])-2350)) for i in [0,6,12,18]]
radix=[]
for b in [60,84,100,120]:
    m=2+F(10,b);p=94+F(50,b)
    radix.append(dict(b=b,days=str(p/m),residuals=[str(m*(K[i+3]-K[i])-p) for i in [0,9,12,21]]))
L=[(27,40),(21,29),(27,74),(26,10),(25,9),(23,74),(22,42),(21,10),(90,75),(18,74),(18,10),(17,55),(17,44),(17,55),(18,10),(18,74),(19,75),(21,10),(22,42),(23,74),(25,9),(26,10),(26,74),(27,29)]
L0=[F(a)+F(b,84) for a,b in L]
L1=L0[:]
for i in [1,2,8]: L1[i]=L0[24-i]
D0=[F(95,2)-x for x in L0];D1=[F(95,2)-x for x in L1]
assert [i for i,v in enumerate(D0) if v<=0]==[8]
def lin(t,ix,vs):
    t=t%Y
    for j in range(len(ix)-1):
        a,b=K[ix[j]],K[ix[j+1]]
        if a<=t<=b:return vs[j]+(vs[j+1]-vs[j])*(t-a)/(b-a)
    raise ValueError(t)
G=lambda t:lin(t,[0,6,12,18,24],[-2350,0,2350,0,-2350])
C=lambda t:lin(t,[0,3,9,12,15,21,24],[0,F(189,2),F(189,2),0,-F(189,2),-F(189,2),0])
H=lambda t:lin(t,list(range(25)),D1+[D1[0]])
n=0;maxg=maxk=maxsum=F(0)
for i in range(24):
    for j in range(4):
        t=K[i]+(K[i+1]-K[i])*F(j,4);h=H(t);g=G(t);c=C(t)
        for f in [F(-1),F(-1,2),F(0),F(1,2),F(1)]:
            x=h*f;gc=g*(1-abs(x)/h);kc=c*x
            assert gc==g*(1-abs(-f)) and kc==-c*(-x)
            if abs(f)==1:assert gc==0
            if f==0:assert kc==0
            for sign in [-1,1]:
                assert sign*gc+sign*kc==sign*(gc+kc)
                n+=1
            maxg=max(maxg,abs(gc));maxk=max(maxk,abs(kc));maxsum=max(maxsum,abs(gc+kc))
assert n==960
U=8400;S=40000;YY=3068055*S;P=248057*S;J=2285826512*4;A=23145819*400;N=7070138;DAY=U*S
Ki=[int(x*DAY) for x in K]
assert all(F(x,DAY)==y for x,y in zip(Ki,K))
Csol=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):return abs(a)//abs(b)*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=0
    while i<len(tab)-2 and x>=tab[i+1][0]:i+=1
    l,a=tab[i];h,b=tab[i+1]
    return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*A//2
    for i,v in enumerate(ar):mt.append((h+i*DAY,v*S*(-1 if side else 1)))
    mt.append((h+A//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(A,0)]);solar=list(zip(Ki,[x*S for x in Csol]))
def sample(w):
    total=gate=day=daygate=flip=0;maxg=maxk=maxc=F(0)
    for k in range((N+71*w)*YY//P,(N+71*(w+1))*YY//P):
        t=k*P;sm=lerp(solar,t%YY);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J;p=z%(J//2);d=F(min(p,J//2-p),S)
        near=d<=F('9737.1744');total+=1;gate+=near
        ss=F(dt%YY,DAY);x=100*F(dt%DAY,DAY)-50;h=H(ss)
        if abs(x)>h:continue
        day+=1;daygate+=near
        if not near:continue
        g=G(ss)*(1-abs(x)/h);c=C(ss)*x;signed=d if z>=J//2 else -d
        flip+=int((signed<0)!=(signed+g+c<0))
        maxg=max(maxg,abs(g));maxk=max(maxk,abs(c));maxc=max(maxc,abs(g+c))
    return dict(w=w,n=total,near=gate,day=day,daynear=daygate,flip=flip,maxg=float(maxg),maxk=float(maxk),maxc=float(maxc))
samples=[sample(w) for w in [-1,0,1]]
assert [x['near'] for x in samples]==[151,151,152]
print(json.dumps(dict(quarters=quarters,radix=radix,grid=n,grid_max=list(map(float,[maxg,maxk,maxsum])),samples=samples),indent=2))
