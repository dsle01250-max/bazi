# F2bo — Python Fraction core executed; assembled CLI NOT_RUN.
from fractions import Fraction as F
from bisect import bisect_right
import statistics as st,json
Z=F(920446199,2520000)
red=list(map(F,[26,8,12,10,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
red[3]+=Z-365
yellow=[F(x,4) for x in [94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,20,19,68,41]]
yellow[3]+=Z-F(1461,4)
assert sum(red)==sum(yellow)==Z
q=Z/4; rates=list(range(12,3,-1))
pts=[(F(0),F(0))]
for i,r in enumerate(rates,1):pts.append((F(5*i),pts[-1][1]+F(5*r,240)))
pts.append((q-45,pts[-1][1]))
for i,r in enumerate(rates[::-1],1):pts.append((q-45+5*i,pts[-1][1]-F(5*r,240)))
def C(x):
    x=x%q
    i=bisect_right([p[0] for p in pts],x)-1
    a,b=pts[i];c,d=pts[i+1]
    return b+(d-b)*(x-a)/(c-a)
n=0
for (a,b),(c,d) in zip(pts,pts[1:]):
    r=(d-b)/(c-a)
    for f in [F(0),F(1,84),F(1,2),F(83,84),F(1)]:
        x=a+f*(c-a)
        assert C(x)==d-r*(c-x)
        n+=1
assert n==95
U=8400;S=40000;DAY=U*S
Y=3068055*S;P=248057*S;J=2285826512*4;A=23145819*400;N=7070138
K=[0]
for e in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]:K.append(K[-1]+Y//24-e*100*S)
Csol=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):return abs(a)//abs(b)*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=min(len(tab)-2,bisect_right([p[0] for p in tab],x)-1)
    l,a=tab[i];h,b=tab[i+1];return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*A//2
    for i,v in enumerate(ar):mt.append((h+i*DAY,v*S*(-1 if side else 1)))
    mt.append((h+A//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(A,0)]);solar=list(zip(K,[v*S for v in Csol]))
def phase_time(n):
    t=n*P//4;return t+lerp(solar,t%Y)+lerp(mt,t%A)
def sun(t):
    p=t%Y;i=min(23,bisect_right(K,p)-1)
    return Z*(F(i,24)+F(p-K[i],24*(K[i+1]-K[i])))
def node(k):
    t=k*J//2;return t+lerp(mt,t%A)
def offsets(k,t):
    x=sun(t);hou=(72*x/Z)//1;since=hou%36;near=min(since,36-since)
    same=((Z/4<=x<3*Z/4)==bool(k%2));s=1 if same else -1
    d=C(x)
    return {'base_only':d,'second_only':s*since*d/18,'two_stage':d+s*since*d/18,'folded':d+s*near*d/18,'both_signed':s*d+s*since*d/18,'reverse_parity':d-s*since*d/18}
modes=['base_only','second_only','two_stage','folded','both_signed','reverse_parity']
def win(w):
    lo=(N+71*w)*Y//P;hi=(N+71*(w+1))*Y//P
    tt=[phase_time(n) for n in range(4*lo,4*hi+1)]
    k0=tt[0]//(J//2)-3;k1=tt[-1]//(J//2)+4
    ns=[(node(k),k) for k in range(k0,k1)]
    assert all(a[0]<b[0] for a,b in zip(ns,ns[1:]))
    times=[t for t,k in ns];os=[offsets(k,t) for t,k in ns]
    inds=[bisect_right(times,t)-1 for t in tt]
    ks=[ns[i][1] for i in inds]
    count=sum(a!=b for a,b in zip(inds,inds[1:]))
    result={}
    for mode in modes:
        vs=[os[i][mode] for i in inds];diff=[b-a for a,b in zip(vs,vs[1:])]
        assert sum(diff)==vs[-1]-vs[0]
        assert all(v==0 for v,a,b in zip(diff,inds,inds[1:]) if a==b)
        nz=[v for v,a,b in zip(diff,inds,inds[1:]) if a!=b]
        dc=[d*84/(b//DAY-a//DAY) for d,a,b in zip(diff,tt,tt[1:])]
        result[mode]=[float(max(map(abs,diff))),float(st.mean(map(abs,nz))),float(st.mean(map(abs,dc))),float(max(map(abs,dc))),sum(d!=0 for d in diff)]
    return [len(tt)-1,count,len(set(ks)),result]
res=[win(w) for w in [-1,0,1]]
print(json.dumps(dict(tests=n,quarter=str(q),peak=str(max(y for x,y in pts)),windows=res),indent=2))
