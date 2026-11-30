# GZ299: actual calculation reproduction; modern calendar proxy, not historical ephemeris.
import swisseph as s
import numpy as np
import math,json
from scipy.optimize import brentq
from functools import lru_cache
@lru_cache(None)
def sun(j):return s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]
@lru_cache(None)
def moon(j):return s.calc_ut(j,s.MOON,s.FLG_MOSEPH)[0][0]
def ph(j):return (moon(j)-sun(j))%360
def civ(j):return math.floor(j+.5+8/24)
W=[12,14,16,18,20,22,25,1,3,5,8,10]
s.set_sid_mode(s.SIDM_LAHIRI)
rows=[];calendarstats=[]
for y in [1000,1250,1590,2020]:
    start=s.julday(y,1,1,0,s.GREG_CAL);end=s.julday(y+10,1,1,0,s.GREG_CAL)
    js=np.arange(start-400,end+400)
    p=[ph(j) for j in js];u=[sun(j) for j in js]
    roots=[brentq(lambda t:(ph(t)+180)%360-180,js[i],js[i+1]) for i in range(len(js)-1) if p[i]>300 and p[i+1]<60]
    terms=[]
    for i in range(len(js)-1):
        if int(u[i]//30)!=int(u[i+1]//30):
            target=(int(u[i+1]//30)*30)%360
            terms.append((brentq(lambda t:(sun(t)-target+180)%360-180,js[i],js[i+1]),target))
    dates=np.array([civ(r) for r in roots])
    idx=lambda t:int(np.searchsorted(dates,civ(t),side='right')-1)
    winter=[idx(t) for t,a in terms if a==270 and 0<=idx(t)<len(roots)-1]
    have={idx(t) for t,a in terms}
    months={};leaps=[]
    for a,b in zip(winter,winter[1:]):
        n=b-a
        assert n in (12,13)
        lp=next((k for k in range(a+1,b) if k not in have),None) if n==13 else None
        assert n!=13 or lp is not None
        m=11
        for k in range(a,b):
            if k!=a and k!=lp:m=m%12+1
            months[k]=(m,k==lp)
        if lp is not None:leaps.append(months[lp][0])
    for j in np.arange(start,end):
        k=idx(j);m,leap=months[k];d=civ(j)-dates[k]+1
        sid=s.calc_ut(j,s.MOON,s.FLG_MOSEPH|s.FLG_SIDEREAL)[0][0]
        rows.append((y,m,bool(leap),int(d),(W[m-1]+d-15)%27,moon(j),(int(sid*27/360)+1)%27))
    calendarstats.append((y,len(leaps),leaps))
def diff(a,b,n=27):return min((a-b)%n,(b-a)%n)
train=[r for r in rows if r[0]==1000]
offset=max(range(27),key=lambda k:sum((int(r[5]*27/360)+k)%27==r[4] for r in train))
def p(r):return (r[4]+(-1 if r[4]<6 else 0 if r[4]<18 else 1))%27
def po(r):return (r[4]+(1 if r[4]<6 else 0 if r[4]<18 else -1))%27
blocks=[]
for y in [1000,1250,1590,2020]:
    a=[r for r in rows if r[0]==y]
    blocks.append(dict(y=y,n=len(a),leap=sum(r[2] for r in a),lahiri=sum(r[4]==r[6] for r in a),lahiri_near=sum(diff(r[4],r[6])<=1 for r in a),rot_tropical=sum(r[4]==(int(r[5]*27/360)+offset)%27 for r in a),day15=sum(r[3]==15 for r in a),day15_lahiri=sum(r[3]==15 and r[4]==r[6] for r in a),adjacent=[sum(p(r)==r[6] for r in a),sum(po(r)==r[6] for r in a),sum(p(r)==(int(r[5]*27/360)+offset)%27 for r in a),sum(po(r)==(int(r[5]*27/360)+offset)%27 for r in a)]))
leaps={}
for leap in [False,True]:
    a=[r for r in rows if r[2]==leap]
    leaps[str(leap)]=[len(a),sum(r[4]==r[6] for r in a),sum(diff(r[4],r[6])<=1 for r in a)]
a=[r for r in rows if r[2]]
rules={}
for name,f in [('same',lambda r:r[4]),('next',lambda r:(W[r[1]%12]+r[3]-15)%27),('half',lambda r:r[4] if r[3]<=15 else (W[r[1]%12]+r[3]-15)%27)]:
    rules[name]=[sum(f(r)==r[6] for r in a),sum(diff(f(r),r[6])<=1 for r in a)]
best=[]
for m in range(4):
    for k in range(27):
        seq=[(k+(9*i+m)//4)%27 for i in range(12)]
        best.append((sum(x==y for x,y in zip(seq,W)),k,m,seq))
def siam(n):
    a=np.zeros((n,n),int);r,c=0,n//2
    for v in range(1,n*n+1):
        a[r,c]=v;rr,cc=(r-1)%n,(c+1)%n
        r,c=((r+1)%n,c) if a[rr,cc] else (rr,cc)
    return a
def lat(a):
    n=len(a);return sum(len(set(v))==n for v in list(a)+list(a.T))
magic=[]
for n in [3,5,7,9,11]:
    a=siam(n);q,r=np.divmod(a-1,n);S=n*(n*n+1)//2
    lines=list(a)+list(a.T)+[np.diag(a),np.diag(np.fliplr(a))]
    def affine(b):
        u=int(b[1,0]-b[0,0])%n;v=int(b[0,1]-b[0,0])%n;c=int(b[0,0])
        return [u,v,c,all(int(b[i,j])==(u*i+v*j+c)%n for i in range(n) for j in range(n))]
    magic.append(dict(n=n,S=S,magic=all(sum(x)==S for x in lines),quotient_latin=lat(q),residue_latin=lat(r),pairs=len({(int(q[i,j]),int(r[i,j])) for i in range(n) for j in range(n)}),affine_q=affine(q),affine_r=affine(r),line_sum_mod=[S%k for k in (7,12,28,60)],crt_pairs=[len({(x%k,x%(n*n)) for x in range(math.lcm(k,n*n))}) for k in (7,12,28,60)]))
a=np.array([[23,8,5,22,7],[20,10,17,12,6],[1,15,13,11,25],[2,14,9,16,24],[19,18,21,4,3]])
q,r=np.divmod(a-1,5)
print(json.dumps(dict(version=s.version,days=len(rows),W=W,steps=[(W[(i+1)%12]-W[i])%27 for i in range(12)],calendarstats=calendarstats,offset=offset,blocks=blocks,leaps=leaps,leap_rules=rules,uniform_best=sorted(best,reverse=True)[:4],magic=magic,counterexample=dict(matrix=a.tolist(),rows=a.sum(axis=1).tolist(),cols=a.sum(axis=0).tolist(),diagonals=[int(np.trace(a)),int(np.trace(np.fliplr(a)))],q_latin=lat(q),r_latin=lat(r))),ensure_ascii=False,indent=2))
