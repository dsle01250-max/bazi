# GZ297 reproduction: fixed relative coordinate proxies, not historical calendars.
import swisseph as s
import numpy as np
from bisect import bisect_right
from functools import lru_cache
from collections import defaultdict
import json
w=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
h=[12,9,15,5,5,18,11,26+385/1539,8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17]
def make(widths,anchor):
    edges=np.r_[0,np.cumsum(widths)]
    def idx(l): return bisect_right(edges,((l-anchor[0])*edges[-1]/360+anchor[1])%edges[-1])-1
    return edges,idx
he,hi=make(h,(270,sum(h[:8])))
ye,yi=make(w,(0,sum(w[:14])+1.7363))
b=[(14,1.7363),(16,3.7456),(18,6.8805),(21,8.3494),(23,3.868),(25,15.2606),(27,10.0797),(2,1.1452),(5,3.0115),(7,2.7685),(9,2.0638),(11,12.6491)]
B=np.array([ye[i]+x for i,x in b])
D=(B-B[0])%ye[-1]*360/ye[-1]
@lru_cache(None)
def k(j):
    y,m,d,_=s.revjul(j,s.GREG_CAL)
    sun=s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]
    moon=s.calc_ut(j,s.MOON,s.FLG_MOSEPH)[0][0]
    A=int(j+.5); day=(A+49)%60;year=(y-(m<=2 and 270<=sun<315)-1984)%60
    mb=int(((sun-315)%360)//30)
    return (year,(12*year+mb+2)%60,day,(12*day+4)%60),int(((sun-330)%360)//30),sun,moon,(moon-sun)%360,A%28
rows=[]
for y in [1000,1250,1590,2020]:
    j=s.julday(y,1,1,0,s.GREG_CAL)
    n=int(s.julday(y+10,1,1,0,s.GREG_CAL)-j)
    rows.extend([j+i for i in range(n)])
def cls(v):return (int(v*28/360),hi(v),yi(v))
def diff(a,b):return abs((a-b+180)%360-180)
out=[]
for g in [21840,21900,21960,43800,43860,65700,65760,87660,109560,131460,153420,175320,197220,219120,219180]:
    n=mg=cy=0;eq=[0]*3;same_mg=[0]*3;phase=[0]*3;phaseeq=[0]*3;mins=[]
    for j in rows:
        a,b=k(j),k(j+g)
        if a[0]!=b[0]:continue
        n+=1;cy+=a[5]==b[5]
        ca,cb=cls(a[3]),cls(b[3]);e=[x==y for x,y in zip(ca,cb)]
        eq=[x+y for x,y in zip(eq,e)]
        if a[1]==b[1]:
            mg+=1;same_mg=[x+y for x,y in zip(same_mg,e)];mins.append(diff(a[3],b[3]))
            for i,p in enumerate([4,12,30]):
                if int(a[4]*p/360)==int(b[4]*p/360):
                    phase[i]+=1;phaseeq[i]+=e[0]
    out.append(dict(gap=g,n=n,mg=mg,cycle=cy,eq=eq,mg_eq=same_mg,phase_n=phase,phase_eq_equal=phaseeq,dist=[round(min(mins),3),round(max(mins),3)] if mins else []))
res=[]
for p in [0,4,12,30,60,360]:
    g=defaultdict(set)
    for j in rows:
        a=k(j);key=(a[0][2],a[1])+((int(a[4]*p/360),) if p else ())
        g[key].add(int(a[3]*28/360))
    res.append([p,len(g),sum(len(x)>1 for x in g.values()),max(map(len,g.values()))])
def dot(n):
    a=np.arange(1,n*n+1).reshape(n,n)
    i,j=np.indices((n,n));mask=(i%4==j%4)|((i%4+j%4)==3)
    return np.where(mask,a,n*n+1-a)
def verify(a):
    n=len(a);S=n*(n*n+1)//2
    return bool(len(set(a.ravel()))==n*n and all(a.sum(axis=0)==S) and all(a.sum(axis=1)==S) and np.trace(a)==S and np.trace(np.fliplr(a))==S)
lo=np.array([[8,1,6],[3,5,7],[4,9,2]])
a=np.zeros((5,5),int)
for v,p in zip(range(1,9),[11,16,24,25,3,10,5,2]):a.flat[p-1]=v
for v,p in zip(range(18,26),[22,21,6,23,4,1,20,15]):a.flat[p-1]=v
a[1:4,1:4]=np.array([[2,9,4],[7,5,3],[6,1,8]])+8
b=a.copy();b[4,3],b[4,4]=b[4,4],b[4,3]
print(json.dumps(dict(version=s.version,days=len(rows),han_total=sum(h),yuan_total=sum(w),yuan_boundaries=D.tolist(),yuan_widths=np.diff(np.r_[D,360]).tolist(),pairs=out,preimages=res,dot={n:verify(dot(n)) for n in [4,8,12,16]},lo=lo.tolist(),lo_valid=verify(lo),mnemonic=a.tolist(),mnemonic_valid=verify(a),repair=b.tolist(),repair_valid=verify(b)),ensure_ascii=False,indent=2))
