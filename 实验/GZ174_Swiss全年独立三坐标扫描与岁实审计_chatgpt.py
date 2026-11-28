# GZ174 — standalone reconstruction of the actual Python kernel experiment.
# Read original GZ172 JS arrays without executing JS. Swiss Moshier independent time scan.
from pathlib import Path
import re, math, json
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
import swisseph as swe
raw=Path(__file__).with_name("GZ172_统一晨昏时间轴与整月交宫实验_chatgpt.js").read_text(encoding="utf-8")
def arr(name):
    m=re.search(r"\b"+name+r"=\[",raw)
    return np.array(json.JSONDecoder().raw_decode(raw[m.end()-1:])[0])
R,rr,V,A,W,BT=[arr(x) for x in ["R","rr","V","A","W","B"]]
assert [(a.size,sum(round(float(x)*10000)*(i+1) for i,x in enumerate(a.ravel()))) for a in [R,rr,V,A,W,BT]]==[(28,54977825),(92,2658200291),(28,544545740000),(84,34138375050000),(183,34877390830000),(183,40583687500000)]
B=2188925.56-116.5/360
Ns=[0,19,313,166,319,95,241,47,287,62,222];hold=[77,128,203,351]
wrap=lambda x:(x+180)%360-180
def pos(t,body=swe.MOON,flags=swe.FLG_MOSEPH,tt=False):
    return (swe.calc if tt else swe.calc_ut)(B+t,body,flags)[0]
def mid(N):return N*(3652425-N//100)/1e4
C=365.2575; Q=C/4; Y=365.2425; S=29.530593; J=27.212224; T=27.5546; M=13.36875;k=360/C
rb=np.r_[0,np.cumsum(R)[:-1]];r0=(rb[10]+6+315.1075)%C
xx=np.r_[rr,Q];yy=np.r_[np.arange(92),Q]
def four(a,x,y):
    n=math.floor(a/Q);u=a-n*Q
    return n*Q+(np.interp(u,x,y) if n%2==0 else Q-np.interp(Q-u,x,y))
def ri(a):return four(a,yy,xx)
def ih(a):return four(a,xx,yy)
def p(x):return x*(11110000-(325*x+28100)*x)/1e8
def q(x):return .11081575-.0005815*x-.00000975*x*(x-1)
def lunar(u):
    u%=T;z=T/2
    return -p(u/.082) if u<6.888 else -p((z-u)/.082) if u<z else p((u-z)/.082) if u<z+6.888 else p((T-u)/.082)
def v(u):
    u%=T
    return 1.0962+q(u/.082) if u<=6.642 else 1.0962 if u<=7.052 else 1.0962-q(abs(T/2-u)/.082) if u<=20.4193 else 1.0962 if u<=20.8293 else 1.0962+q((T-u)/.082)
def solar(t):
    t%=Y;z=Y/2;ps=lambda x:x*(5133200-(31*x+24600)*x)/1e8;ns=lambda x:x*(4870600-(27*x+22100)*x)/1e8
    return ps(t) if t<=88.909225 else ns(z-t) if t<z else -ns(t-z) if t<=z+93.712025 else -ps(Y-t)
def frac(t,dusk):
    t%=Y;s=t>=Y/2;x=t-(Y/2 if s else 0);a,b=(BT,W) if s else (W,BT)
    f=np.interp(x,np.r_[np.arange(183),Y/2],np.r_[a,b[0]])/1e6
    return 1-f if dusk else f
def node(y):
    z=y%C;winter=z<C/2;u=z%(C/2);initial=u<=Q;x=u if initial else C/2-u;L=14.66-14.66*x/Q;K=98+(-1 if winter else 1)*24*x/Q
    N=Q+(L if initial else -L) if winter else 3*Q+(-L if initial else L)
    return N,K
def F(r,e):
    a=r-e[0];j=math.floor(a%C/Q);u=a%Q;x=min(u,Q-u)
    return r+(-1 if j%2 else 1)*x*(e[1]-x)/1000
def hist(N,Rp,U,E,mode):
    mid=N*(3652425-N//100)/1e4
    rWinter=r0+(((N*(3652425-N//100)+3151075)%(3652575+N//100))-3151075)/1e4
    start=mid-(mid+Rp)%S
    ts0=lambda i:start+i*S/4
    d1=lambda i:ts0(i)+.082*(solar(ts0(i)-mid)+lunar(ts0(i)+U))/v(ts0(i)+U)
    corr=lambda t:0 if mode=='none' else (2+29/60)*math.sin(2*math.pi*(t-start)/S)*math.cos(2*math.pi*((t-start)/S-(t+U)/T))
    def at(i):
        t=ts0(i);tt=d1(i)
        if mode=='none':return tt
        f=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k
        return brentq(lambda x:f(x)-f(tt)+corr(x),t-.9,t+.9,xtol=1e-10)
    shape=lambda x:M*x-lunar(x+U)+corr(x)/k
    ia=np.arange(-18,75);ats=np.array([at(i) for i in ia]);off=np.array([t-mid+solar(t-mid)+i*Q-shape(t) for i,t in zip(ia,ats)])
    H=lambda t:shape(t)+np.interp(t,ats,off)
    red=lambda t:ri(H(t))
    events=[]
    for j in range(math.ceil((mid+E-70)/J),math.ceil((mid+Y+E+70)/J)):
        t=j*J-E;s=start+math.floor((t-start)/S)*S;tt=t+.082*lunar(t+U)/v(t+U)
        a,b=node(s-mid+M*(t-s));a+=C*round((red(tt)-a)/C);events.append((a,b))
    origins=[events[0][0]];edges=[]
    for o,e in zip(events,events[1:]):
        b=e[0];g=max(x-rWinter+C*math.floor((b-x+rWinter)/C) for x in rb);h=o[0]+3*Q
        L=F(g,o)-F(h,o)+F(b,e)-F(g,e)
        origins.append(origins[-1]+3*Q+L);edges.append(g)
    def mapr(r):
        j=np.searchsorted(edges,r,side='right');e=events[j]
        return origins[j]+F(r,e)-e[0]
    coord=lambda t:mapr(red(t))
    palaceRaw=np.array([rb[i]+v for i,v in [(11,12.2615),(14,1.5996),(16,3.6378),(18,7.1579),(21,9.064),(23,4.0021),(25,14.8403),(27,9.2784),(2,1.1165),(5,3.1546),(7,4.0528),(9,2.1309)]])
    pb=palaceRaw[0]+(palaceRaw-palaceRaw[0])%C-rWinter
    br=lambda z:pb[z%12]+z//12*C
    first=[]
    for e in events:
        z=12*math.floor((e[0]-pb[0])/C)
        while br(z)<e[0]:z+=1
        while br(z-1)>=e[0]:z-=1
        first.append(z)
    bounds=[]
    for z in range(first[0]+12,first[-1]-12):
        for j in range(1,len(events)-1):
            r=br(first[j])+(z-first[j])*30.4381
            if edges[j-1]<=r<edges[j] and red(mid-2)<=r<red(mid+Y+10):
                bounds.append((z,r,ih(r),mapr(r)))
    bounds.sort()
    idx=lambda x:math.floor(x%T)
    day=lambda t:math.floor(t+.06)-.06
    segments=[]
    for phase in range(-8,64):
        if not mid-12<=d1(phase)<mid+Y+12:continue
        a,b=at(phase),at(phase+1);d,db=day(a),day(b);n=round(db-d);dusk=phase%4<2
        t0=d+frac(a-mid,dusk);t1=db+frac(b-mid,dusk)
        y0=coord(a)+(t0-a)*V[idx(d+U)]/1e4;y1=coord(b)+(t1-b)*V[idx(db+U)]/1e4
        physical=np.array([t0]+[d+l+frac(d+l-mid,dusk) for l in range(1,n)]+[t1])
        i,j=idx(t0+U),idx(t1+U);m=(j-i)%28;raw=V[(i+np.arange(m))%28];full=V[[idx(t+U) for t in physical[:-1]]]
        base=(A[i,m-6] if 6<=m<=8 else raw.sum())+full.sum()-raw.sum()
        diff=(y1-y0-base/1e4)/n
        ys=np.r_[y0,y0+np.cumsum(full/1e4+diff)]
        segments.append([phase,physical,ys,t0,t1])
    limits=[[s[3],s[4]] for s in segments];pieces=[]
    for j in range(1,len(segments)):
        prev,cur=segments[j-1],segments[j];a,b=prev[4],cur[3]
        if b>a+1e-9:pieces.append((a,b,prev[2][-1],cur[2][0]))
        elif a>b+1e-9:
            limits[j-1][1]=b;limits[j][0]=a
            pieces.append((b,a,np.interp(b,prev[1],prev[2]),np.interp(a,cur[1],cur[2])))
    for s,(l,r) in zip(segments,limits):
        for a,b,x,y in zip(s[1][:-1],s[1][1:],s[2][:-1],s[2][1:]):
            aa,bb=max(a,l),min(b,r)
            if bb>aa:pieces.append((aa,bb,x+(y-x)*(aa-a)/(b-a),x+(y-x)*(bb-a)/(b-a)))
    pieces.sort();pred=[]
    for a,b,x,y in pieces:
        for z,r,h,w in bounds:
            if x<=w<y:
                t=a+(b-a)*(w-x)/(y-x)
                if mid-1<=t<mid+Y+1:pred.append((z,t))
    return mid,bounds,pred,[(int(i),float(t)) for i,t in zip(ia,ats) if i%4==0]
def stats(a):
    a=np.asarray(a);return dict(n=int(a.size),rmse=float(np.sqrt(np.mean(a*a))) if a.size else None,bias=float(a.mean()) if a.size else None,max=float(abs(a).max()) if a.size else None)
@lru_cache(None)
def modern_grid(N):
    m=mid(N); ts=np.r_[np.arange(m-1,m+Y+1,.25),m+Y+1]
    vals=np.array([pos(float(t))[:2] for t in ts])
    eps=np.array([pos(float(t),swe.ECL_NUT)[0] for t in ts])
    r0s=np.rad2deg(np.arctan2(np.sin(np.deg2rad(vals[:,0]))*np.cos(np.deg2rad(eps)),np.cos(np.deg2rad(vals[:,0]))))%360
    ra=np.array([pos(float(t),flags=swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0] for t in ts])
    ph=np.array([wrap(l-pos(float(t),swe.SUN)[0]) for t,l in zip(ts,vals[:,0])])
    moonroots=[]
    for a,b,x,y in zip(ts[:-1],ts[1:],ph[:-1],ph[1:]):
        if x<=0<y:
            moonroots.append(brentq(lambda t:wrap(pos(t)[0]-pos(t,swe.SUN)[0]),a,b,xtol=1e-9))
    return ts,{'ancient_ecliptic':vals[:,0],'modern_ra_beta0':r0s,'modern_ra_truebeta':ra},moonroots
def ra0(t):
    l=np.deg2rad(pos(t)[0]); e=np.deg2rad(pos(t,swe.ECL_NUT)[0])
    return np.rad2deg(np.arctan2(np.sin(l)*np.cos(e),np.cos(l)))%360
funcs={'ancient_ecliptic':lambda t:pos(t)[0],'modern_ra_beta0':ra0,'modern_ra_truebeta':lambda t:pos(t,flags=swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0]}
def external(N,history):
    m,bs,pred,newmoons=history
    ts,grid,real_new=modern_grid(N);result={}
    p0={z:t for z,t in pred if m<=t<m+Y};pa={z:t for z,t in pred}
    for kind,g in grid.items():
        idx=2 if kind=='ancient_ecliptic' else 1
        thresholds=np.array([270+u[idx]*k for u in bs])
        vals=np.rad2deg(np.unwrap(np.deg2rad(g)))
        vals+=360*round((thresholds[0]-vals[0])/360)
        assert abs(thresholds[0]-vals[0])<90
        truths={}
        for z,x in zip([u[0] for u in bs],thresholds):
            j=np.searchsorted(vals,x,side='right')-1
            if 0<=j<len(ts)-1:
                rt=brentq(lambda t:wrap(funcs[kind](t)-x),ts[j],ts[j+1],xtol=1e-9)
                truths[z]=rt
        tr={z:t for z,t in truths.items() if m<=t<m+Y}
        matches=sorted(tr.keys()&p0.keys());e=np.array([(p0[z]-tr[z])*1440 for z in matches])
        allmatch=sorted(tr.keys()&pa.keys());ee=np.array([(pa[z]-tr[z])*1440 for z in allmatch])
        result[kind]=dict(truth=len(tr),pred=len(p0),missing=len(tr.keys()-p0.keys()),extra=len(p0.keys()-tr.keys()),duplicate=len([1 for z,t in pred if m<=t<m+Y])-len(p0),padded_missing=len(tr.keys()-pa.keys()),abs=stats(e),padded_abs=stats(ee),interval=stats([((p0[z2]-p0[z1])-(tr[z2]-tr[z1]))*1440 for z1,z2 in zip(matches,matches[1:]) if z2==z1+1]),scan_backwards=int(sum(np.diff(vals)<=0)),root_max=float(max([abs(wrap(funcs[kind](rt)-thresholds[[u[0] for u in bs].index(z)])) for z,rt in truths.items()],default=0)),missing_ids=list(tr.keys()-p0.keys()),extra_ids=list(p0.keys()-tr.keys()))
    phase_err=[]
    for i,t in newmoons:
        if m<=t<m+Y and real_new:
            near=min(real_new,key=lambda x:abs(t-x))
            if abs(t-near)<1.5:phase_err.append((t-near)*1440)
    return result,phase_err
def pool(rows,field,kind=None):
    a=[(r['coords'][kind] if kind else r)[field] for r in rows];n=sum(x['n'] for x in a)
    return dict(n=n,rmse=math.sqrt(sum(x['n']*x['rmse']**2 for x in a if x['n'])/n),bias=sum(x['n']*x['bias'] for x in a if x['n'])/n,max=max(x['max'] for x in a if x['n']))
if __name__=="__main__":
    h=hist(19,20.205,13.0205,26.0388,'none')
    assert abs(dict(h[2])[114]-7184.957508776)<1e-7
    allrows=[]
    for N in Ns+hold:
        for Rp,U,E in [(20.185,13.1904,26.018786),(20.205,13.0205,26.0388)]:
            for mode in ['none','india']:
                r,ph=external(N,hist(N,Rp,U,E,mode))
                allrows.append(dict(N=N,Rp=Rp,mode=mode,coords=r,phase=stats(ph)))
    summary={}
    for name,ns in [('old',Ns),('holdout',hold)]:
        for mode in ['none','india']:
            rows=[r for r in allrows if r['N'] in ns and r['mode']==mode]
            summary[name+'/'+mode]={'phase':pool(rows,'phase'),'coords':{}}
            for kind in funcs:
                q=summary[name+'/'+mode]['coords'][kind]={field:sum(r['coords'][kind][field] for r in rows) for field in ['truth','pred','missing','extra','duplicate','padded_missing','scan_backwards']}
                q.update({field:pool(rows,field,kind) for field in ['abs','padded_abs','interval']})
                q['root_max']=max(float(r['coords'][kind]['root_max']) for r in rows)
    epoch=[]
    for N in sorted(Ns+hold):
        m=mid(N)
        t=brentq(lambda t:wrap(pos(t,swe.SUN)[0]-270),m-2,m+2)
        tt=brentq(lambda t:wrap(pos(t,swe.SUN,tt=True)[0]-270),m-2,m+2)
        acc=(N*3652425-sum(i//100 for i in range(N)))/1e4
        linear=N*(365.2425-N/100/10000)
        epoch.append(dict(N=N,old=(m-t)*1440,accum=(acc-t)*1440,linear=(linear-t)*1440,fixed=(N*365.2425-t)*1440,tt_wrong=(m-tt)*1440,tt_delta=(tt-t)*1440))
    print(json.dumps(dict(swiss=swe.version,summary=summary,annual=allrows,epoch=epoch,epoch_summary={key:stats([e[key] for e in epoch]) for key in ['old','accum','linear','fixed','tt_wrong','tt_delta']}),indent=2))
