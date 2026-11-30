# GZ296 — exact finite state comparison and Swiss Ephemeris Moshier.
# Proleptic Gregorian, 00 UT / 08 UTC+8, equal tropical bins, not historical mansions.
import swisseph as s
import datetime as dt
from collections import defaultdict
import json

blocks=[(1000,1010),(1250,1260),(1590,1600),(2020,2030)]
def sign(l): return int(l//30)%12
def mans(l): return int(l*28/360)%28
def ep(j,p): return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
geom={(i*12//84,i*28//84) for i in range(84)}
crt={(i%12,i%28) for i in range(84)}
def key(j):
    y,m,d,_=s.revjul(j,s.GREG_CAL)
    sun=ep(j,s.SUN);moon=ep(j,s.MOON); A=int(j+.5)
    day=(A+49)%60;sy=y-(m<=2 and 270<=sun<315)
    year=(sy-1984)%60;mb=int(((sun-315)%360)//30)
    month=(12*year+mb+2)%60
    mg=int(((sun-330)%360)//30)
    hour=(12*day+4)%60
    return (year,month,day,hour),mg,sign(sun),mans(moon),moon
data=[]
for start,end in blocks:
    d=dt.date(start,1,1);rows=[]
    while d<dt.date(end,1,1):
        j=s.julday(d.year,d.month,d.day,0,s.GREG_CAL)
        a,mg,z,l,moon=key(j)
        rows.append((d.isoformat(),int(j+.5),a[2],a[3],a[0],a[1],mg,z,l,sign(moon)))
        d+=dt.timedelta(days=1)
    data.append(rows)
train=data[0]
offsets=[max(range(n),key=lambda k:sum((r[1]+k)%n==r[ix] for r in train)) for n,ix in [(12,7),(28,8)]]
out={"version":s.version,"geometry":len(geom),"crt":len(crt),"intersection":len(geom&crt),"offsets":offsets,"blocks":[]}
for rows in data:
    result={"start":rows[0][0],"days":len(rows),"sun_moon":len({(r[7],r[8]) for r in rows}),"moon_both":len({(r[9],r[8]) for r in rows}),"crt_possible":sum((r[7]-r[8])%4==0 for r in rows),"sign_matches":sum((r[1]+offsets[0])%12==r[7] for r in rows),"mansion_matches":sum((r[1]+offsets[1])%28==r[8] for r in rows),"joint_matches":sum((r[1]+offsets[0])%12==r[7] and (r[1]+offsets[1])%28==r[8] for r in rows),"preimages":[]}
    for idx in [(2,3),(2,3,6),(4,5,2,3),(4,5,2,3,6)]:
        g=defaultdict(set)
        for r in rows:g[tuple(r[i] for i in idx)].add(r[8])
        result["preimages"].append([list(idx),len(g),sum(len(v)>1 for v in g.values()),max(map(len,g.values()))])
    n=eq=eqmg=eqboth=0;dist=[];examples=[]
    for row in rows:
        j=row[1]-.5;a,b=key(j),key(j+21900)
        if a[0]!=b[0]:continue
        n+=1;eq+=a[3]==b[3];eqmg+=a[1]==b[1];eqboth+=(a[1]==b[1] and a[3]==b[3])
        dist.append(abs((a[4]-b[4]+180)%360-180))
        if a[1]==b[1] and not examples:examples.append([row[0],list(s.revjul(j+21900,s.GREG_CAL)[:3]),list(a),list(b)])
    result.update({"pair_count":n,"same_mansion":eq,"same_mg":eqmg,"same_both":eqboth,"min_moon_distance":round(min(dist),3),"max_moon_distance":round(max(dist),3),"example":examples})
    out["blocks"].append(result)
print(json.dumps(out,ensure_ascii=False,indent=2))
