# GZ29. Modern Moshier ephemeris diagnostics, not a reconstructed historical calendar.
import swisseph as s
import numpy as np
import datetime as dt
import collections as c
import math
from scipy.optimize import brentq
F=s.FLG_MOSEPH
def pos(j,p): return s.calc_ut(j,p,F)[0]
def diff(j): return (pos(j,s.MOON)[0]-pos(j,s.SUN)[0]+180)%360-180
def angerr(j,target): return (pos(j,s.SUN)[0]-target+180)%360-180
def jd(d): return s.julday(d.year,d.month,d.day,4,s.GREG_CAL)
def key(j):
    y,m,d,h=s.revjul(j+8/24,s.GREG_CAL)
    lon=pos(j,s.SUN)[0]
    sy=y-int(m<=2 and lon<315)
    a=(sy-4)%60; sm=int(((lon-315)%360)//30)
    g=(math.floor(j+.5+8/24)+49)%60
    hb=int(((h+1)%24)//2)
    return sy,(a,(2*(a%5)+2+sm)%10,(sm+2)%12,g,(2*(g%5)+hb)%10,hb)
def conflicts(g):
    return sum(len(v)>1 and min(x[2] for x in v)<=8 and max(x[2] for x in v)>=90 for v in g.values())
groups=c.defaultdict(list); abs_groups=c.Counter()
d0=dt.date(1664,1,1); d1=dt.date(1901,1,1)
for i in range((d1-d0).days):
    d=d0+dt.timedelta(days=i)
    if (d.year-4)%10!=7 and not (d.month<=2 and (d.year-5)%10==7): continue
    j=jd(d); y,k=key(j)
    if k[0]%10!=7: continue
    groups[k].append((d,j,abs(diff(j)))); abs_groups[(y,k)]+=1
print(s.version,sum(map(len,groups.values())),len(groups),conflicts(groups),len(abs_groups),max(abs_groups.values()))
examples=[]
for k,v in groups.items():
    for d,j,e in v:
        if abs(e-8)>1: continue
        t1,t2=j-50/1440,j+50/1440; a,b=abs(diff(t1)),abs(diff(t2))
        if (a<=8)!=(b<=8) and key(t1)==key(t2): examples.append((d,t1,t2,a,b,key(t1)))
print("same-day threshold",len(examples),examples[:5])
roots=[]; j=s.julday(1664,1,1,0)
while len(roots)<236:
    a,b=diff(j),diff(j+1)
    if a<0<=b: roots.append(brentq(diff,j,j+1,xtol=1e-8))
    j+=1
offsets=np.array([0,7.76,8]); origin=math.floor(roots[0]+.5)
r=np.array(roots)+.5-origin
starts=np.array([np.floor(r+o/24).astype(int) for o in offsets])
lo=max(starts[i,0]-o/24 for i,o in enumerate(offsets))
hi=min(starts[i,-1]-o/24 for i,o in enumerate(offsets))
edges=np.unique(np.r_[lo,hi,*[np.arange(starts[i,0],starts[i,-1]+1)-o/24 for i,o in enumerate(offsets)]])
edges=edges[(edges>=lo)&(edges<=hi)]
mid=(edges[1:]+edges[:-1])/2; w=np.diff(edges)*24
def flags(t,i):
    d=np.floor(t+offsets[i]/24).astype(int)
    k=np.searchsorted(starts[i],d,side='right')-1
    day=d-starts[i,k]+1; lens=starts[i,k+1]-starts[i,k]
    return k,day,day==lens,(day>=27)|(day<=2),d
fs=[flags(mid,i) for i in range(3)]
print("common hours, segments",24*(hi-lo),len(mid))
for i,j in [(0,1),(0,2),(1,2)]:
    print(offsets[i],offsets[j],[float(w[fs[i][q]!=fs[j][q]].sum()) for q in range(5)])
t=(np.arange(math.ceil(lo*24-.5),math.ceil(hi*24-.5))+.5)/24
f=[flags(t,i) for i in range(3)]
print("hourly misses",len(t),[int(np.count_nonzero(f[1][q]!=f[2][q])) for q in range(5)])
p=np.flatnonzero(fs[1][2]!=fs[2][2])[0]; z=mid[p]+origin-.5
print("same instant",s.revjul(z),abs(diff(z)),[(int(x[0][p]),int(x[1][p]),bool(x[2][p])) for x in fs])
def terms(target,first_window,end):
    t0,t1=first_window
    a=[brentq(lambda t:angerr(t,target),t0,t1)]; targets=[target]
    while a[-1]<end:
        target=(target+30)%360
        a.append(brentq(lambda t:angerr(t,target),a[-1]+25,a[-1]+35)); targets.append(target)
    return a,targets
j0=s.julday(1663,12,1,0); end=s.julday(1901,3,1,0)
ing,targets=terms(270,(j0,j0+35),end)
jj,_=terms(255,(j0,j0+15),end)
print("zhongqi intervals",len(ing)-1,min(np.diff(ing)),max(np.diff(ing)))
print("jie intervals",len(jj)-1,min(np.diff(jj)),max(np.diff(jj)))
while ing[-1]<s.julday(1901,12,31,0):
    target=(targets[-1]+30)%360
    ing.append(brentq(lambda t:angerr(t,target),ing[-1]+25,ing[-1]+35)); targets.append(target)
prev=brentq(diff,roots[0]-33,roots[0]-26); prev2=brentq(diff,prev-33,prev-26)
rr=[prev2,prev,*roots]
while rr[-1]<s.julday(1902,2,1,0):
    rr.append(brentq(diff,rr[-1]+26,rr[-1]+33,xtol=1e-8))
rs=np.floor(np.array(rr)+.5+8/24).astype(int); ms=np.floor(np.array(ing)+.5+8/24).astype(int)
sols=[math.floor(t+.5+8/24) for t,x in zip(ing,targets) if x==270]
idx=np.searchsorted(rs,sols,side='right')-1
labels={}; leaps=0
for a,b in zip(idx,idx[1:]):
    count=b-a
    no=[k for k in range(a+1,b) if not np.any((ms>=rs[k])&(ms<rs[k+1]))]
    assert count in (12,13) and (count!=13 or no)
    leap=no[0] if count==13 else None; m=11
    for k in range(a,b):
        if k!=a and k!=leap: m=m%12+1
        labels[k]=(m,k==leap); leaps+=k==leap
print("lunar labels",len(rr),len(idx)-1,len(labels),leaps)
lg=c.defaultdict(list); lgg=c.defaultdict(list); lgday=c.defaultdict(list)
for k,v in groups.items():
    for d,j,e in v:
        day=math.floor(j+.5+8/24); l=int(np.searchsorted(rs,day,side='right')-1)
        m,leap=labels[l]
        lg[(k,m)].append((d,j,e)); lgg[(k,m,leap)].append((d,j,e))
        lgday[(k,m,leap,day-rs[l]+1)].append((d,j,e))
for g in [groups,lg,lgg,lgday]: print("keys,conflicts,max multiplicity",len(g),conflicts(g),max(map(len,g.values())))
for d in [dt.date(1851,7,29),dt.date(1671,2,21),dt.date(1731,2,7)]:
    day=math.floor(jd(d)+.5+8/24); l=int(np.searchsorted(rs,day,side='right')-1)
    print(d,labels[l],day-rs[l]+1)
