# ChatGPT-Web GZ124 | 2026-11-28 | E1 conditional
# Executed core, 30-minute root scan and 5-minute partition + exact event roots.
# Proleptic Gregorian, fixed UTC+8, apparent tropical geocentric Moshier.
# Equal 27 bins are a proxy, not historical Chinese unequal lunar mansions.
import swisseph as swe, numpy as np
from scipy.optimize import brentq
from collections import defaultdict
from math import floor
from functools import lru_cache
P=[swe.SUN,swe.MOON,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN]
LAT,LON=35,110
@lru_cache(maxsize=100000)
def values(t):
    return tuple(swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0] for p in P)+(swe.houses_ex(t,LAT,LON,b'P')[1][0],)
def wrap(x):return (x+180)%360-180
def event_roots(a,b,x0,x1,i,w,offset=0):
    u=(x0-offset)%360; v=u+wrap(x1-x0)
    if v==u:return []
    lo,hi=sorted((u,v))
    out=[]
    for k in range(floor(lo/w)+1,floor(hi/w)+1):
        target=(offset+k*w)%360
        f=lambda t:wrap(values(t)[i]-target)
        if f(a)*f(b)<0:out.append(brentq(f,a,b,xtol=1e-9))
        elif abs(f(b))<1e-10:out.append(b)
        elif abs(f(a))<1e-10:out.append(a)
    return out
def jd(y):return swe.julday(y,1,1,-8)
def getroots(y,step):
    a,b=jd(y),jd(y+1);n=round(b-a)
    grid=a+np.arange(n*1440//step+1)*step/1440
    vv=[values(float(t)) for t in grid]
    specs=[(i,30,0) for i in range(8)]+[(1,360/27,0),(0,30,315)]
    roots={s:[] for s in specs}
    for j in range(len(grid)-1):
        for i,w,o in specs:
            roots[(i,w,o)].extend(event_roots(float(grid[j]),float(grid[j+1]),vv[j][i],vv[j+1][i],i,w,o))
    return roots
def calc(y,step=30,res=(0,120,60,30,15,5)):
    a,b=jd(y),jd(y+1);n=round(b-a)
    roots=getroots(y,step)
    E=sorted(set(np.r_[a+np.arange(n*288+1)*5/1440,*roots.values()]))
    E=np.array(E); E=E[np.r_[True,np.diff(E)>1e-8]]
    C=sorted(set([a,b]+[r for rr in roots.values() for r in rr if a<r<b]))
    C=np.array(C);C=C[np.r_[True,np.diff(C)>1e-8]]
    cv=[values(float(t)) for t in (C[1:]+C[:-1])/2]
    cstates=[]
    for v in cv:
        m=floor((v[0]-315)%360/30)
        cstates.append((m,tuple(floor(q/30) for q in v[:7]),floor(v[1]/(360/27)),floor(v[7]/30)))
    keys={r:{d:{} for d in (0,23)} for r in res}
    daykeys={d:defaultdict(set) for d in (0,23)}
    for x,z in zip(E,E[1:]):
        mid=(x+z)/2
        minute=int(floor((mid-a)*1440+1e-7))
        day,md=divmod(minute,1440)
        m,seven,moon,asc=cstates[int(np.searchsorted(C,mid,side="right")-1)]
        yi=(y-1984-int(day<45 and m>=10))%60
        mb=(m+2)%12; ms=(2*(yi%10)+2+m)%10
        h=((md+60)//120)%12
        g=(10-seven[0])%12
        for rule in (0,23):
            daylabel=day+int(rule==23 and md>=1380)
            d=(floor(a+8/24+.5)+daylabel+49)%60
            hs=(2*(d%10)+h)%10
            k=(yi,ms,mb,d,hs,h)
            daykeys[rule][k[:4]].add(daylabel)
            for r in res:
                key=k if r==0 else (k,g) if r==120 else (k,g,((md+60)%120)//r)
                item=keys[r][rule].get(key)
                if item is None:
                    item=[0.,set(),set(),set(),set()];keys[r][rule][key]=item
                item[0]+=z-x
                item[1].add(seven);item[2].add(moon);item[3].add(asc);item[4].add((seven,moon,asc))
    def summary(d):
        return [len(d)]+[(sum(len(v[i])>1 for v in d.values()),round(float(sum(v[0] for v in d.values() if len(v[i])>1)),9),max(len(v[i]) for v in d.values())) for i in range(1,5)]
    result={'year':y,'days':n,'scan_minutes':step,'roots':{str(k):len(v) for k,v in roots.items()},'date_keys':{r:[len(d),sum(len(v)>1 for v in d.values())] for r,d in daykeys.items()},'stats':{r:{d:summary(v) for d,v in dd.items()} for r,dd in keys.items()}}
    values.cache_clear()
    return result
if __name__=='__main__':
    import json
    print(swe.version)
    for y in (1601,2025):
        r=calc(y)
        print(json.dumps(r,ensure_ascii=False))
        finer=getroots(y,15)
        print('scan15',y,{str(k):len(v) for k,v in finer.items()})
        values.cache_clear()
    t0=swe.julday(2025,3,20,12-8)
    print('JD',t0,'seven',values(t0)[:7])
    for lat in (0,35,55):
        print(lat,[swe.houses_ex(t0,lat,lon,b'P')[1][0] for lon in (80,110,140)])
