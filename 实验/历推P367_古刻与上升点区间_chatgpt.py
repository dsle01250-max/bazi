import math,itertools
import numpy as np
import swisseph as swe
dates=[(2025,3,20),(2025,6,21),(2025,9,22),(2025,12,21)]
lats=[0,20,40,55]; lons=[75.78,116.4,120,135]
schemes={"100":[0,14.4,28.8,43.2,57.6,60],"96":[0,15,30,45,60],"120":[0,12,24,36,48,60]}
def asc(jd,lat,lon):
    return swe.houses_ex(jd,lat,lon,b'P')[1][0]
def interval(jd,lat,lon,start,end):
    a=asc(jd+start/1440,lat,lon)
    b=asc(jd+end/1440,lat,lon)
    w=(b-a)%360
    assert 0<w<90
    return w, math.floor(a/30)!=math.floor(b/30)
rows={}
for lat in lats:
    d={k:[0,0,0.,0.] for k in [*schemes,"hour"]}
    for date,lon in itertools.product(dates,lons):
        jd=swe.julday(*date,0)-lon/360-1/24
        for key,offsets in schemes.items():
            for half in range(24):
                for a,b in zip(offsets,offsets[1:]):
                    w,c=interval(jd,lat,lon,half*60+a,half*60+b)
                    r=d[key];r[0]+=1;r[1]+=c;r[2]+=w;r[3]=max(r[3],w)
        for h in range(12):
            w,c=interval(jd,lat,lon,h*120,(h+1)*120)
            r=d["hour"];r[0]+=1;r[1]+=c;r[2]+=w;r[3]=max(r[3],w)
    rows[lat]=d
print(swe.version,rows)
J=int(swe.julday(1893,2,23,12));print(J,(J+49)%60,(J+50)%60)
mids=[]
for lat in lats:
    diff=[];flips=0
    for date,lon in itertools.product(dates,lons):
        jd=swe.julday(*date,0)-lon/360-1/24
        for half in range(24):
            for k in range(4):
                a=asc(jd+(60*half+(k+.5)*14.4)/1440,lat,lon)
                b=asc(jd+(60*half+(k+.5)*15)/1440,lat,lon)
                diff.append((b-a)%360)
                flips+=int(a//30!=b//30)
    mids.append((lat,len(diff),flips,float(np.mean(diff)),max(diff)))
print(mids)
