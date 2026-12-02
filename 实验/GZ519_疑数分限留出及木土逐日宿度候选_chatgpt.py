# GZ519 actual Python equivalent; uses predecessor as immutable source of arrays/functions.
# runpy also reruns GZ518 diagnostics. No modern planet longitude is an input.
import runpy
from pathlib import Path
g=runpy.run_path(str(Path(__file__).with_name("GZ518_损益校勘八模型及诸变符号留出_chatgpt.py")))
import swisseph as s, numpy as np
from fractions import Fraction as F
U,S,Y,C,star,W,solar,nearroot,Dtab=[g[k] for k in ["U","S","Y","C","star","W","solar","nearroot","Dtab"]]
c=float(C/U); off=114.35/360
T=g["T"]; patch={"木":{(0,2):3.70,(1,8):7.75,(1,11):2.39},"土":{(1,11):1.90}}
def cell(n,x):
    lim=T[n][0];side=int(x>=lim[0]);u=x-(lim[0] if side else 0);w=lim[side]/12
    j=min(int(u/w),11)
    return side,j,u-j*w,w
def corr(n,x,m):
    side,j,z,w=cell(n,x);_,r,b=T[n][side+1];b=list(b)
    if m in ("patch","patch5"):
        for (i,k),v in patch[n].items():
            if i==side:b[k]=v
        if m=="patch5" and n=="木" and side==0:b[10]=2.79
    val=b[j]+z*((b[j+1] if j<11 else 0)-b[j])/w if m=="interp" else b[j]+z*r[j]/1000
    return (-1 if side else 1)*val
def phase(n,y):
    p,r,pl=star[n];a=716497+y-1001;d=float((-a*S%p)/U)
    return (d,(d-float((a*r%C)/U))%c) if d<Y else None
def wrap(x):return (x+180)%360-180
modes=["raw","patch","patch5","interp"]
rows=[]
for y in list(range(900,985))+list(range(1041,1126)):
    w=W(y)
    if w is None:continue
    for n,(_,_,pl) in star.items():
        ph=phase(n,y)
        if ph is None:continue
        d,x=ph;truth=nearroot(w+d,pl)
        if truth is None:raise ValueError(y,n)
        e=[]
        for m in modes:
            f=corr(n,x,m);e.append(f-solar(d+f)-(truth-w-d))
        rows.append((y,n,cell(n,x)[:2],e))
assert len(rows)==321
for n in star:
    rr=[r for r in rows if r[1]==n]
    for name,subset in [('all',rr),('early',[r for r in rr if r[0]<985]),('late',[r for r in rr if r[0]>1040])]:
        v=np.array([r[3] for r in subset]);print(n,name,len(v),np.mean(abs(v),0))
    for cell0 in list(patch[n])+([(0,10)] if n=="木" else []):
        sub=[r for r in rr if r[2]==cell0];v=np.array([r[3] for r in sub]);print(n,cell0,len(v),np.mean(abs(v),0) if len(v) else None,np.sum(abs(v[:,1 if cell0!=(0,10) else 2])<abs(v[:,0])) if len(v) else 0)
H=np.array([13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75])
hs=np.r_[0,np.cumsum(H)];order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
assert abs(hs[-1]-365.25)<1e-8
def native_z(y):
    a=716497+y-1001;rr=(123+float(a*S%C/U))%c-75
    assert 0<=rr<26
    return hs[7]+rr*(1-.107)
def pts(n,y,variant,m,kzero=False):
    d,x=phase(n,y);l=d;w=W(y);z=native_z(y)
    dd,dl,dx=map(list,Dtab[n])
    if variant=="closure":
        dl[-1]+=1
        if n=="木":dd[7]+=10;dx[4]*=-1;dx[5]*=-1
    out=[]
    for j in range(11):
        f=corr(n,x,m);b=d+f;q=solar(b,946785.5);gate=j in (0,1,9,10)
        if n=="木":k=.2 if j==0 else (.2 if q>=0 else .25) if j==1 else (.25 if q>=0 else .2) if j==9 else .25
        else:k=(.1 if q>=0 else .13) if j==1 else (.13 if q>=0 else .1) if j==9 else .13
        if kzero:k=0
        out.append((w+b-(q if gate else 0),z+l+f-(k*q if gate else 0)))
        if j<10:d+=dd[j];l+=dl[j];x=(x+dx[j])%c
    return np.array(out)
def native_mansion(z):
    z=z%hs[-1];i=np.searchsorted(hs,z,side='right')-1
    return order[i],z-hs[i]
model=[("raw","raw",False),("closure","raw",False),("closure","patch",False),("closure","interp",False),("closure","raw",True)]
event=s.julday(1007,8,3,12,s.JUL_CAL)-off
for n,(_,_,pl) in star.items():
    for v,m,kzero in model:
        pp=[pts(n,y,v,m,kzero) for y in range(1005,1010) if phase(n,y)]
        counts=[];ev=None
        for y in [1007,1008]:
            start=s.julday(y,1,1,12,s.JUL_CAL)-off;end=s.julday(y+1,1,1,12,s.JUL_CAL)-off
            err=[];missing=overlap=0
            for t in np.arange(start,end):
                avail=[p for p in pp if p[0,0]<=t<=p[-1,0]]
                if not avail:missing+=1;continue
                overlap+=len(avail)>1;p=avail[-1]
                pos=np.interp(t,p[:,0],p[:,1]);sp=s.fixstar2_ut("Spica",t,s.FLG_MOSEPH)[0][0]
                lon=(sp+pos*360/hs[-1])%360
                true=s.calc_ut(t,pl,s.FLG_MOSEPH)[0][0]
                err.append(wrap(lon-true))
                if abs(t-event)<1e-8:ev=(native_mansion(pos),lon,true,wrap(lon-true))
            counts.append((y,len(err),missing,overlap,np.mean(abs(np.array(err))),np.mean(err),np.max(abs(np.array(err)))))
        print(n,v,m,kzero,counts,ev)
# No extrapolation across uncovered days. Candidate linear segment position, NOT ancient daily rate.
# Equal-grid interp extends final segment linearly by tiny C68/half-limit discrepancy.
# Native mansion position before external Spica conversion; H sum365.25, not C68.
