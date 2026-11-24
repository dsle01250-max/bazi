# P363 core executed in Python; consolidated file not independently rerun.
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

ordinary=[i for i,(m,l) in labels.items() if not l]
starts=[i for i in ordinary if 1980<=s.revjul(float(days[i])-.5)[0]<=2026]
print(s.version,len(moons),len(terms),len(starts))
for n in [12,21]:
    records=[]
    for i in starts:
        j=i+n;k=ordinary[ordinary.index(i)+n]
        short=lambda end: int(np.sum(np.diff(days[i:end+1])==29))
        for d in [1,15,29,30]:
            if d>days[i+1]-days[i]:continue
            b=int(days[i]+d-1)
            true=b+30*n
            def calc(end,clamp):
                dest=int(days[end])+(min(d,int(days[end+1]-days[end])) if clamp else d)-1
                return dest+short(end)
            records.append((i,d,k-j,calc(j,False)-true,calc(j,True)-true,calc(k,False)-true,calc(k,True)-true,calc(j,False)+short(k)-short(j)-true,int(days[j+1]-days[j]),int(days[k+1]-days[k])))
    a1=np.array(records)
    assert np.all(a1[:,3]==0)
    print(n,len(records),'leaps',Counter(a1[:,2]),'diff',[(c,Counter(a1[:,c])) for c in range(3,8)])
    print('30 birth count',sum(a1[:,1]==30),'phys short target',sum((a1[:,1]==30)&(a1[:,8]==29)),'named short target',sum((a1[:,1]==30)&(a1[:,9]==29)))
    for d in [1,15,29,30]:
        z=a1[a1[:,1]==d];print(d,len(z),Counter(z[:,4]),Counter(z[:,6]))
    i=next(i for i in starts if iso(days[i])=='1987-01-29')
    j=i+n;k=ordinary[ordinary.index(i)+n]
    print('1987',n,iso(days[i]),iso(days[j]),labels[j],iso(days[k]),labels[k],iso(days[i]+30*n),int(np.sum(np.diff(days[i:j+1])==29)))
    i=next(i for i in starts if days[i+1]-days[i]==30 and days[i+n+1]-days[i+n]==29)
    j=i+n;short=int(np.sum(np.diff(days[i:j+1])==29))
    print('overflow',n,iso(days[i]),iso(days[i]+29),iso(days[j]),iso(days[j]+29),iso(days[j]+28),short,iso(days[i]+29+30*n))
sun=roots(lambda t:lon(t,s.SUN)-315,30,a,b,3)
se=[]
for (t0,k),(t1,k1) in zip(sun,sun[1:]):
    if s.revjul(t0)[0] not in [1987,2000,2024,2025]:continue
    for f in np.arange(1,10)/10:
        t=t0+f*(t1-t0)
        se.append((t,t1,t0,(s.time_equ(t1)-s.time_equ(t))*365.2422/3,(s.time_equ(t)-s.time_equ(t0))*365.2422/3))
ss=np.array(se)
print('intervals',len(ss)//9)
for j in [3,4]:print('apparent elapsed error days',j,np.mean(abs(ss[:,j])),np.max(abs(ss[:,j])),np.min(ss[:,j]),np.max(ss[:,j]))
for lo in [75.78,116.4,120,135]:
    mix=-(lo/360-8/24+np.array([s.time_equ(t) for t in ss[:,0]]))*365.2422/3
    print(lo,np.mean(abs(mix)),np.max(abs(mix)),np.min(mix),np.max(mix))
