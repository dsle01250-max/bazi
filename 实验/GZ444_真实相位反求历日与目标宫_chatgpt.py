import math,json,swisseph as s
from collections import Counter
LON=114
LATS=[0,20,40,55]
TARGETS=[0,30,60,90,120,180,240,270,300,330]
DATES={0:[1],30:[2,3],60:[5,6],120:[10],180:[15],240:[20],300:[25,26],330:[28,29]}
def phase(j):return (s.calc_ut(j,s.MOON,s.FLG_MOSEPH)[0][0]-s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0])%360
def signed(j,t):return (phase(j)-t+180)%360-180
def root(a,b,t):
    for _ in range(40):
        c=(a+b)/2
        if signed(c,t)<0:a=c
        else:b=c
    return (a+b)/2
def roots(a,b,t):
    out=[];x=a
    while x<b:
        y=min(x+.5,b);f,g=signed(x,t),signed(y,t)
        if f<=0<g and g-f<30:out.append(root(x,y,t))
        x=y
    return out
def day(j):return math.floor(j+.5+LON/360)
def sunr(j,lat):
    return s.rise_trans(j,s.SUN,s.CALC_RISE|s.BIT_DISC_CENTER|s.BIT_NO_REFRACTION,(LON,lat,0),0,10,s.FLG_MOSEPH)[1][0]
def last_rise(j,lat):
    x=sunr(j-1.1,lat)
    while True:
        y=sunr(x+.001,lat)
        if y>j:return x
        x=y
def hist(xs):return dict(sorted(Counter(xs).items()))
rows=[]
for year in [1600,2024]:
    a=s.julday(year,1,1,0);b=s.julday(year+1,1,1,0)
    moons=roots(a,b+32,0)
    for z,n in zip(moons,moons[1:]):
        if z>=b:continue
        for t in TARGETS:
            e=z if t==0 else roots(z+.001,n-.001,t)[0]
            civil=day(e)-day(z)+1
            ti=[int(phase(last_rise(e,p))//12)+1 for p in LATS]
            rows.append(dict(y=year,moon=round(z,6),angle=t,event=round(e,6),civil=civil,tithi=ti))
out={"version":s.version,"n":len(rows),"lunations":len({x["moon"] for x in rows}),"byAngle":{},"rows":rows}
for t in TARGETS:
    rr=[x for x in rows if x["angle"]==t];ds=DATES.get(t)
    out["byAngle"][str(t)]={"n":len(rr),"civil":hist(x["civil"] for x in rr),"sunriseTithi":hist(i for x in rr for i in x["tithi"]),"civilHit":None if ds is None else sum(x["civil"] in ds for x in rr),"tithiHit":None if ds is None else sum(i in ds for x in rr for i in x["tithi"])}
def combos():
    a=Counter()
    for u in range(12):
        for v in range(12):
            for p in range(12):
                tr={(p+i)%12 for i in [0,4,8]}
                sq={(p+i)%12 for i in [0,3,6,9]}
                d=(v-u)%12
                if d in [4,8]:
                    a["trinePairs"]+=1
                    a["trineSameTarget"]+=int(u in tr and v in tr)
                if d==6:
                    a["oppPairs"]+=1
                    a["oppSquareTarget"]+=int(u in sq and v in sq)
                if d in [3,9]:
                    a["quartilePairs"]+=1
                    a["quartileSquareTarget"]+=int(u in sq and v in sq)
                a["bothInTriad"]+=int(u in tr and v in tr)
                a["bothInSquare"]+=int(u in sq and v in sq)
    a["total"]=1728
    return dict(a)
print(json.dumps({**{k:v for k,v in out.items() if k!="rows"},"combos":combos(),"yearCounts":hist(x["y"] for x in rows if x["angle"]==0)},ensure_ascii=False))
