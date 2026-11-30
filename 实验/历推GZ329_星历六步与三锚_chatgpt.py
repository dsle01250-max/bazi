import swisseph as sw, datetime as dt, collections, json
def lon(jd,p): return sw.calc_ut(jd,p,sw.FLG_MOSEPH)[0][0]%360
def solar_cross(y,m,d,target):
    jd=sw.julday(y,m,d,0); lo=jd-4;hi=jd+4
    for _ in range(45):
        x=(lo+hi)/2
        if (lon(x,sw.SUN)-target+180)%360-180<0:lo=x
        else:hi=x
    return (lo+hi)/2
dates=[(2025,1,20,300),(2025,3,20,0),(2025,5,21,60),(2025,7,22,120),(2025,9,23,180),(2025,11,22,240),(2026,1,20,300)]
bounds=[solar_cross(*t) for t in dates]
lengths=[round(b-a,6) for a,b in zip(bounds,bounds[1:])]
delta=[round(x-bounds[0]-i*60.875,6) for i,x in enumerate(bounds)]
groups=collections.defaultdict(set); triples=collections.defaultdict(set); hours=collections.defaultdict(set)
for i in range(365):
    day=dt.date(2025,1,1)+dt.timedelta(days=i)
    for h in range(0,24,2):
        jd=sw.julday(day.year,day.month,day.day,h-8)
        s=int(lon(jd,sw.SUN)//30);m=int(lon(jd,sw.MOON)//30)
        asc=int(sw.houses_ex(jd,35,114,b'P')[1][0]//30)
        groups[(s,h)].add(m); hours[(s,h)].add(asc);triples[(s,h)].add((m,asc))
print(sw.version, lengths,delta)
print(len(groups),collections.Counter(map(len,groups.values())),collections.Counter(map(len,hours.values())),collections.Counter(map(len,triples.values())))
