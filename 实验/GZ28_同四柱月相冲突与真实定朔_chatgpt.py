# GZ28: modern geocentric ephemeris diagnostic, not a historical calendar.
import swisseph as s
import math, datetime as dt, collections
from scipy.optimize import brentq
F=s.FLG_MOSEPH
def pos(j,p): return s.calc_ut(j,p,F)[0]
def diff(j): return (pos(j,s.MOON)[0]-pos(j,s.SUN)[0]+180)%360-180
def jd(d): return s.julday(d.year,d.month,d.day,4,s.GREG_CAL)
def key(d,j):
    lon=pos(j,s.SUN)[0]
    m=int(((lon-315)%360)//30)
    y=d.year-(d.month<=2 and lon<315)
    a=(y-4)%60
    g=(int(math.floor(j+0.5+8/24))+49)%60
    h=6
    return (a,(2*(a%5)+2+m)%10,(m+2)%12,g,(2*(g%5)+h)%10,h)
def vals(j):
    mo=pos(j,s.MOON); so=pos(j,s.SUN); node=pos(j,s.TRUE_NODE)[0]
    return [so[0],mo[0],mo[1],node,abs((mo[0]-node+90)%180-90),abs(diff(j)),s.pheno_ut(j,s.MOON,F)[1]]
start=dt.date(1664,1,1); end=dt.date(1901,1,1)
groups=collections.defaultdict(list); total=0
for i in range((end-start).days):
    d=start+dt.timedelta(days=i)
    if (d.year-4)%10!=7 and not (d.month<=2 and (d.year-5)%10==7): continue
    j=jd(d); k=key(d,j)
    if k[0]%10!=7: continue
    groups[k].append((d,j,abs(diff(j)))); total+=1
pairs=[(k,min(v,key=lambda x:x[2]),max(v,key=lambda x:x[2])) for k,v in groups.items() if len(v)>1 and min(x[2] for x in v)<=8 and max(x[2] for x in v)>=90]
print(s.version,total,len(groups),len(pairs))
print(pairs[0],[(x[0],vals(x[1])) for x in pairs[0][1:]])
roots=[]; j=s.julday(1664,1,1,0)
while len(roots)<236:
    a,b=diff(j),diff(j+1)
    if a<0<=b: roots.append(brentq(diff,j,j+1,xtol=1e-8))
    j+=1
rows=[(r,*vals(r)) for r in roots[:235]]
print("root span",s.revjul(rows[0][0]),s.revjul(rows[-1][0]))
print("beta",min(abs(r[3]) for r in rows),max(abs(r[3]) for r in rows),sum(abs(r[3])<=1 for r in rows),sum(abs(r[3])>=4 for r in rows))
print("node",sum(r[5]<=10 for r in rows),max(r[5] for r in rows))
for r in [min(rows,key=lambda x:abs(x[3])),max(rows,key=lambda x:abs(x[3]))]: print(s.revjul(r[0]),r)
for off in [0,7.76,8]:
    starts=[math.floor(r+0.5+off/24) for r in roots]
    n=0; cs=[0]*4; ds=[[0]*4 for _ in range(4)]; lens=collections.Counter()
    for a,b in zip(starts,starts[1:]):
        lens[b-a]+=1
        for d in range(a,b):
            for h in range(24):
                j=d-.5-off/24+(h+.5)/24
                e=abs(diff(j)); day=d-a+1
                rr=[day==b-a,day>=27 or day<=2,e<=7,e<=8]; n+=1
                for i in range(4):
                    cs[i]+=rr[i]
                    for q in range(i): ds[i][q]+=rr[i]!=rr[q]
    print(off,n,dict(lens),cs,ds)
