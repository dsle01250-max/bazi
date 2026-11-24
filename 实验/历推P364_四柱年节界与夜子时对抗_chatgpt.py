# P364 Python core executed; saved consolidated script not independently run.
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

jie=roots(lambda t:lon(t,s.SUN)-315,30,a,b,3)
cny={s.revjul(float(days[i])-.5)[0]:float(days[i])-.5-8/24 for i,v in labels.items() if v==(1,False)}
lc={s.revjul(t+8/24)[0]:t for t,k in jie if k==0}
ys=list(range(1980,2027))
delta=np.array([lc[y]-cny[y] for y in ys])
print(s.version,len(moons),len(terms),len(jie),Counter(np.sign(delta)),abs(delta).sum(),abs(delta).mean(),abs(delta).max(),abs(delta).sum()/(lc[2027]-lc[1980]))
for y in [1985,1987,2000,2018,2024,2025,2026]:print(y,s.revjul(cny[y]+8/24),s.revjul(lc[y]+8/24),lc[y]-cny[y])
jt=np.array([t for t,k in jie]);jdeg=[k for t,k in jie]
def yy(t,anchor):return max(y for y,v in anchor.items() if v<=t)
def mp(t,ya):
    k=jdeg[bisect_right(jt,t)-1]//30
    return ((2*((ya-1984)%10)+2+k)%10,(k+2)%12)
def idx(g,b):return next(k for k in range(60) if k%10==g and k%12==b)
eps=1/86400
rows=[]
for t,k in jie:
    if not 1980<=s.revjul(t+8/24)[0]<=2026:continue
    x,y=t-eps,t+eps;yl,yr=yy(x,lc),yy(y,lc)
    rows.append((t,k,yl,yr,idx(*mp(x,yl)),idx(*mp(y,yr))))
print("solar transitions",len(rows),Counter((r[-1]-r[-2])%60 for r in rows),sum(r[2]!=r[3] for r in rows))
z=[];mism=[];dirrows=[]
for y in ys:
    t=cny[y];z.append((idx(*mp(t+eps,yy(t+eps,cny)))-idx(*mp(t-eps,yy(t-eps,cny))))%60)
    t=(lc[y]+cny[y])/2
    mism.append((idx(*mp(t,yy(t,cny)))-idx(*mp(t,yy(t,lc))))%60)
    t=lc[y];j=bisect_right(jt,t)-1
    for sex in [0,1]:
        d0=1 if ((y-1-1984)%2)==sex else -1
        d1=1 if ((y-1984)%2)==sex else -1
        l=t-eps;r=t+eps
        a0=((t-l) if d0==1 else (l-jt[j-1]))/3
        a1=((jt[j+1]-r) if d1==1 else (r-t))/3
        first0=(idx(*mp(l,y-1))+d0)%60
        first1=(idx(*mp(r,y))+d1)%60
        dirrows.append((y,sex,d0,d1,a0,a1,(first1-first0)%60))
print("mixed",Counter(z),Counter(mism))
print("direction",len(dirrows),Counter((r[2],r[3],r[-1]) for r in dirrows))
for d0 in [1,-1]:
    v=np.array([[r[4],r[5]] for r in dirrows if r[2]==d0])
    print(d0,v.min(axis=0),v.max(axis=0),abs(v[:,1]-v[:,0]).mean()*365.2422,abs(v[:,1]-v[:,0]).max()*365.2422)
def hourstate(i,minute,policy):
    late=minute>=1380;h=((minute+60)//120)%12
    d=(i+int(late and policy=="early"))%60
    dH=(i+int(late and policy in ["early","split"]))%60
    return d,idx((2*(dH%10)+h)%10,h)
grid=[(d,m) for d in range(60) for m in range(0,1440,30)]
pol=["midnight","early","split"]
st={p:[hourstate(d,m,p) for d,m in grid] for p in pol}
for p in pol:
    for q in pol:print(p,q,sum(a!=b for a,b in zip(st[p],st[q])),sum(a[0]!=b[0] for a,b in zip(st[p],st[q])),sum(a[1]!=b[1] for a,b in zip(st[p],st[q])))
    ar=st[p];print(p,Counter((ar[(i+1)%len(ar)][1]-ar[i][1])%60 for i in range(len(ar))))
print("example",[(p,[hourstate(57,m,p) for m in [1290,1410]]+[hourstate(58,30,p)]) for p in pol])
mt=["丙丁戊己庚辛壬癸甲乙丙丁","戊己庚辛壬癸甲乙丙丁戊己","庚辛壬癸甲乙丙丁戊己庚辛","壬癸甲乙丙丁戊己庚辛壬癸","甲乙丙丁戊己庚辛壬癸甲乙"]
ht=["甲乙丙丁戊己庚辛壬癸甲乙","丙丁戊己庚辛壬癸甲乙丙丁","戊己庚辛壬癸甲乙丙丁戊己","庚辛壬癸甲乙丙丁戊己庚辛","壬癸甲乙丙丁戊己庚辛壬癸"]
g="甲乙丙丁戊己庚辛壬癸"
print(sum(g[(2*y+2+m)%10]==mt[y%5][m] for y in range(10) for m in range(12)),sum(g[(2*d+h)%10]==ht[d%5][h] for d in range(10) for h in range(12)))
