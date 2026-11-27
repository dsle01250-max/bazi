# GZ126 | ChatGPT-Web | 2026-11-28
# Executed Python kernel core, consolidated for replay.
# E1 conditional: Gregorian, UTC+8 noon, apparent tropical geocentric Moshier.
import numpy as np
import swisseph as swe
import math,json
from collections import Counter
from scipy.optimize import brentq
els='金水火土木'
def N(i):
    s,b=i%10,i%12
    return (s//2+(b//2)%3)%5
def original(i):
    s,b=i%10,i%12
    t=[6,7,4,5,2,3][b%6]
    k=1+(t-s)%10
    return {7:0,5:1,3:2,1:3,9:4}[k]
def pillar(s,b):
    return next(i for i in range(60) if i%10==s and i%12==b)
def year_month(y,m):return pillar((2*(y%10)+2+m)%10,(m+2)%12)
def day_hour(d,h):return pillar((2*(d%10)+h)%10,h)
def lon(t,p):return swe.calc_ut(float(t),p,swe.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
def elong(t):return (lon(t,swe.MOON)-lon(t,swe.SUN))%360
def data(y):
    a=swe.julday(y,1,1,4)
    ts=a+np.arange(366+360)
    sun=np.array([lon(t,swe.SUN) for t in ts])
    moon=np.array([lon(t,swe.MOON) for t in ts])
    ny=np.array([N((math.floor(t+8/24+.5)+49)%60) for t in ts])
    return sun,moon,ny
def run(y):
    sun,moon,ny=data(y)
    a=swe.julday(y,1,1,4);end=swe.julday(y+1,1,1,4);n=round(end-a)
    s,m,n0=sun[:n],moon[:n],ny[:n]
    c=np.zeros((5,12),int)
    for v,b in zip(n0,(m//30).astype(int)):c[v,b]+=1
    rr={}
    for k in [30,60,360]:
        v=[wrap(sun[k:k+n]-s),wrap(moon[k:k+n]-m),wrap((moon[k:k+n]-sun[k:k+n])-(m-s))]
        st=[[float(np.min(x)),float(np.median(x)),float(np.max(x)),float(np.mean(abs(x))),float(np.sqrt(np.mean(x*x)))] for x in v]
        match=[int(np.sum(np.floor(x[:n]/30)==np.floor(x[k:k+n]/30))) for x in [sun,moon,(moon-sun)%360]]
        rr[k]={'Nmatch':int(np.sum(n0==ny[k:k+n])),'stats':st,'same_bin':match}
    ts=np.arange(a-31,end+32)
    ph=np.array([elong(t) for t in ts])
    roots=[brentq(lambda t:wrap(elong(t)),float(t),float(t+1),xtol=1e-8) for t,x,z in zip(ts[:-1],ph[:-1],ph[1:]) if x>300 and z<60]
    rows=[]
    for x,z in zip(roots[:-1],roots[1:]):
        if a<=x<end:
            j0=math.floor(x+8/24+.5);j1=math.floor(z+8/24+.5)
            rows.append((j0,j1,j1-j0,N((j0+49)%60)==N((j1+49)%60),z-x))
    ct=np.zeros((5,30),int)
    for v,b in zip(n0,(((m-s)%360)//12).astype(int)):ct[v,b]+=1
    return {'n':n,'joint':c.tolist(),'shift':rr,'newmoon_rows':rows,'tithi_table':ct.tolist(),'tithi_best':int(np.max(ct,axis=0).sum())}
if __name__=='__main__':
    seq=[N(i) for i in range(60)]
    print(swe.version,'sequence',''.join(els[x] for x in seq))
    print('periods',[p for p in range(1,61) if all(seq[i]==seq[(i+p)%60] for i in range(60))])
    print('old rule match',sum(N(i)==original(i) for i in range(60)))
    keys=set();hist=Counter()
    for y in range(60):
        for m in range(12):
            mp=year_month(y,m)
            for d in range(60):
                for h in range(12):
                    k=(y,mp,d,day_hour(d,h))
                    keys.add(k);hist[tuple(map(N,k))]+=1
    print('formal',len(keys),len(hist),Counter(hist.values()))
    print('N+branch',len(set((N(i),i%12) for i in range(60))))
    print('N+stem',len(set((N(i),i%10) for i in range(60))))
    print('N+five_tiger_seed',len(set((N(i),year_month(i,0)%10) for i in range(60))))
    print('seed+branch',len(set((year_month(i,0)%10,i%12) for i in range(60))))
    print(json.dumps({y:run(y) for y in (1603,2024)},ensure_ascii=False,indent=2))
