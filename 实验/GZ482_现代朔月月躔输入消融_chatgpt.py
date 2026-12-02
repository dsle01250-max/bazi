import swisseph as s, numpy as np, math, json
from scipy.optimize import brentq
from collections import defaultdict, Counter
F=s.FLG_MOSEPH
def lon(t,p): return s.calc_ut(t,p,F)[0][0]
def wrap(x): return (x+180)%360-180
def phase(t): return wrap(lon(t,s.MOON)-lon(t,s.SUN))
def jd(y,m,d): return s.julday(y,m,d,0,s.GREG_CAL)
def civil(t): return math.floor(t+.5+8/24)
def noon(d): return d-.5+4/24
def roots(fn,a,b):
    xs=np.arange(a,b+1,1)
    return [brentq(fn,x,x+1,xtol=1e-8) for x in xs if fn(x)<=0<fn(x+1)]
a,b=jd(2022,10,1),jd(2027,2,1)
new=roots(phase,a,b)
terms=sorted((t,k) for k in range(12) for t in roots(lambda t:wrap(lon(t,s.SUN)-30*k),a,b))
ws=[(t,next(i for i in range(len(new)-1) if civil(new[i])<=civil(t)<civil(new[i+1]))) for t,k in terms if k==9]
months=[]
for (_,i),(_,j) in zip(ws,ws[1:]):
    n=j-i
    empty=[k for k in range(i+1,j) if not any(civil(new[k])<=civil(t)<civil(new[k+1]) for t,_ in terms)]
    leap=empty[0] if n==13 else -1
    label=11
    for k in range(i,j):
        if k>i and k!=leap:label=label%12+1
        months.append((k,label,k==leap))
rows=[]
for i,m,leap in months:
    t0,t1=new[i:i+2]
    for d in range(civil(t0),civil(t1)):
        t=noon(d)
        if not jd(2023,1,1)<=t<jd(2026,1,1):continue
        L=lon(t,s.MOON); S=lon(t,s.SUN); S0=lon(t0,s.SUN); age=t-t0; agecivil=t-noon(civil(t0))
        def step(x):
            if x<0:return 14*x
            return sum(max(0,min(x,v)-u)*r for u,v,r in [(0,4,14),(4,8,13),(8,19,12),(19,23,13),(23,32,14)])
        base=(315+30*(m-1))%360
        rate=360/27.321661
        pred=dict(month=base, monthDay=base+rate*agecivil, newCivil=S0+rate*agecivil, newInstant=S0+rate*age,
                  old13=S0+13*360/365.25*age, modern13=S0+13*age, piece=S0+step(age), pieceOld=S0+step(age)*360/365.25,
                  phaseCivil=S+360/29.530589*agecivil, phaseInstant=S+360/29.530589*age)
        err={k:wrap(v-L) for k,v in pred.items()}
        match={k:int((v%360)//30==L//30) for k,v in pred.items()}
        rows.append(dict(d=d,m=m,leap=leap,age=age,agecivil=agecivil,L=L,S=S,rate=s.calc_ut(t,s.MOON,F|s.FLG_SPEED)[0][3],err=err,match=match))
def stats(rs):
    return {k:[round(float(np.mean([abs(x['err'][k]) for x in rs])),4),round(max(abs(x['err'][k]) for x in rs),4),sum(x['match'][k] for x in rs)] for k in rs[0]['err']}
bins=[]
for u,v,r in [(0,4,14),(4,8,13),(8,19,12),(19,23,13),(23,32,14)]:
    rr=[x for x in rows if u<=x['agecivil']<v]
    rates=[x['rate'] for x in rr];bins.append([u,v,len(rr),round(float(np.mean(rates)),4),round(min(rates),4),round(max(rates),4)])
print(json.dumps(dict(version=s.version,n=len(rows),months=len(set((x['m'],x['leap'],x['d']-int(x['agecivil'])) for x in rows)),leaps=[(s.revjul(new[i]),m) for i,m,l in months if l],stats=stats(rows),leapN=sum(x['leap'] for x in rows),leapStats=stats([x for x in rows if x['leap']]),bins=bins,ageMin=min(x['age'] for x in rows),ageMax=max(x['age'] for x in rows),winter=ws),ensure_ascii=False))
g={}
for leap in [False,True]:
    rr=[x for x in rows if x["leap"]==leap]
    g[str(leap)]={}
    for delta in [-15,0,15,30]:
        es=[wrap(315+30*(x["m"]-1)+delta+360/27.321661*x["agecivil"]-x["L"]) for x in rr]
        hits=sum(int(((x["L"]+e)%360)//30==x["L"]//30) for x,e in zip(rr,es))
        g[str(leap)][delta]=[round(float(np.mean(np.abs(es))),4),hits,len(rr)]
print(g)
g2=defaultdict(set)
for x in rows:g2[(x['m'],x['leap'],x['d']-int(x['agecivil']))].add(int(x['L']//30))
print(Counter(map(len,g2.values())))
print(sum(x['age']<0 for x in rows), sum(x['agecivil']==0 for x in rows))
