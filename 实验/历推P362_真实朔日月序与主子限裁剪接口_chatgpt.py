# P362 Python core executed in notebook; combined script not independently rerun.
import swisseph as s
import numpy as np
from scipy.optimize import brentq
from collections import Counter
from bisect import bisect_right
F=s.FLG_MOSEPH
def lon(t,p):return s.calc_ut(float(t),p,F)[0][0]
def roots(func,width,a,b,step):
    ts=np.arange(a,b+step,step)
    un=np.rad2deg(np.unwrap(np.deg2rad([func(t)%360 for t in ts])))
    assert np.all(np.diff(un)>0)
    out=[]
    for i in range(len(ts)-1):
        for k in range(int(np.floor(un[i]/width))+1,int(np.floor(un[i+1]/width))+1):
            target=k*width%360
            out.append((brentq(lambda t:(func(t)-target+180)%360-180,ts[i],ts[i+1],xtol=1e-8),round(target)))
    return out
a=s.julday(1978,1,1,0);b=s.julday(2030,1,1,0)
moons=roots(lambda t:lon(t,s.MOON)-lon(t,s.SUN),360,a,b,3)
terms=roots(lambda t:lon(t,s.SUN),30,a,b,3)
def civil(t,offset=8):return int(np.floor(t+.5+offset/24))
def build(offset=8):
    days=np.array([civil(t,offset) for t,_ in moons])
    mids=np.searchsorted(days,[civil(t,offset) for t,_ in terms],side="right")-1
    sol=[i for i,(_,k) in zip(mids,terms) if k==270 and 0<=i<len(days)-1]
    labels={}
    for i,j in zip(sol,sol[1:]):
        assert j-i in [12,13]
        leap=next((k for k in range(i+1,j) if k not in mids),None) if j-i==13 else None
        assert j-i==12 or leap is not None
        m=11
        for k in range(i,j):
            if k!=i and k!=leap:m=m%12+1
            labels[k]=(m,k==leap)
    return days,labels
days,labels=build()
def iso(j):return "%04d-%02d-%02d"%s.revjul(float(j)-.5)[:3]
rows=[];w=[]
for i,(m,l) in labels.items():
    if l or not 1980<=s.revjul(float(days[i])-.5)[0]<=2026:continue
    j=next(k for k in range(i+1,i+15) if labels.get(k)==(m,False))
    n=j-i;q=np.diff(days[i:i+13]);qq=np.diff(days[i:j+1])
    w.append((i,j,n,int(sum(q==29)),int(sum(qq==29)),int(days[i+12]-days[i]),int(days[j]-days[i])))
    if m==1:
        leap=next((labels[k][0] for k in range(i,j) if labels[k][1]),None)
        rows.append((iso(days[i]),n,leap,int(days[i+12]-days[i]),int(days[j]-days[i]),int(sum(q==29)),int(sum(qq==29)),iso(days[i]+360)))
print(s.version,len(moons),len(terms),len(rows),Counter(r[1] for r in rows),Counter(r[3] for r in rows),Counter(r[4] for r in rows))
print(rows)
print(len(w),Counter(x[2] for x in w),Counter(x[5] for x in w),Counter(x[6] for x in w),Counter(x[4]-x[3] for x in w))
assert all(x[3]+x[5]==360 for x in w)
print("named",Counter(x[4]+x[6]-360 for x in w))
for off in [0,5.5,8,9]:
    d,l=build(off);ix=set(labels)&set(l)
    print(off,sum(d[i]!=days[i] for i in ix),sum(l[i]!=labels[i] for i in ix),len(ix))
md=np.array([t for t,_ in moons])
diff=[]
for t,k in terms:
    i0=int(np.searchsorted(md,t,side='right')-1)
    i8=int(np.searchsorted(days,civil(t),side='right')-1)
    if i0!=i8 and i0 in labels and i8 in labels:diff.append((s.revjul(t),i0,i8,k))
print("continuous vs civil",len(diff),diff)
i=next(i for i in labels if iso(days[i])=='1987-07-26');t=moons[i][0]
print("new moon",s.revjul(t),s.time_equ(t)*1440)
for lon0 in [75.78,116.4,120,135]:print(lon0,s.revjul(t+lon0/360),s.revjul(t+lon0/360+s.time_equ(t)))
W=[7,20,6,10,7,18,16,19,17];U=120**2;tested=failures=clipping=0
for i,Y in enumerate(W):
    edges=[0];labs=[]
    for j in range(9):
        k=(i+j)%9
        for h in range(9):
            z=(k+h)%9
            edges.append(edges[-1]+Y*W[k]*W[z]);labs.append((k,z))
        assert edges[-1]==sum(Y*120*W[(i+r)%9] for r in range(j+1))
    assert edges[-1]==Y*U
    for j in range(1,81):
        for delta in [-1,0,1]:
            q=edges[j]+delta;k=bisect_right(edges,q)-1
            tested+=1;failures+=k!=(j-1 if delta==-1 else j)
            remainder=[(max(q,edges[h]),edges[h+1],labs[h]) for h in range(81) if edges[h+1]>q]
            assert remainder[0][0]==q and remainder[0][2]==labs[k]
            assert all(x[1]==y[0] for x,y in zip(remainder,remainder[1:]))
            assert sum(y-x for x,y,_ in remainder)==Y*U-q
            clipping+=1
print("boundary",tested,failures,clipping)
