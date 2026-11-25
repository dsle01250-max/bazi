"""P462: reproduce historical Mercury diagnostics from frozen P415/P417.
Modern Moshier only scores. This reconstructed entrypoint has not been separately run.
"""
from pathlib import Path
from bisect import bisect_right
import runpy
import numpy as np
from scipy.optimize import brentq
g=runpy.run_path(str(Path(__file__).with_name("历推P415_金水双合历元与疾行日度转移_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
C=float(C);Y=float(Y)
def sun(t):return (270+360*(phase(t)-sol(t))/Y)%360
def modern(t,p):return swe.calc_ut(t,p,swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED)[0]
def el(t):return wrap(modern(t,swe.MERCURY)[0]-modern(t,swe.SUN)[0])
def vel(t):return modern(t,swe.MERCURY)[3]
def roots2(f,lo,hi,step,angle=False):
    ts=np.arange(lo,hi+step,step);a=ts[0];fa=f(a);out=[]
    for b in ts[1:]:
        fb=f(b)
        if fa*fb<0 and (not angle or abs(fa-fb)<180):
            out.append((brentq(f,a,b,xtol=1e-7),int(fa>0)))
        a,fa=b,fb
    return out
R=F(35227972,100);d=F(13678,100);rs=[643,585,501,391,255,93]
T=float((S+d)/U);Q=T/4;L=T/24
c=2*rs[1]-rs[0]-rs[2];B=[None]+[F(rs[i]+rs[i+1],2)+F(c,4) for i in range(4)]
B[0]=2*rs[0]-B[1];B.append(2*rs[4]-B[4]);B.append(2*rs[5]-B[5])
def prog(x):
    x=x%T;i=int(x//Q);z=x-i*Q
    if i%2:z=Q-z
    j=min(5,int(z//L));u=(z-j*L)/L
    return (sum(rs[:j])+float(B[j])*u+float(B[j+1]-B[j])*u*u/2)*(1 if i<2 else -1)
def phase(t):
    n=N0+int((t-jd0)/Y)
    while t<jd0+(n*S/U-D0):n-=1
    while t>=jd0+((n+1)*S/U-D0):n+=1
    return t-(jd0+(n*S/U-D0))
def events(mode):
    out=[]
    for n in range(N0-3,N0+100):
        Dn=n*S//U;limit=(n+1)*S//U-Dn;O=float((n*d%(F(4441519,12160)*U))/U)
        first=((R-Dn*U%R)/U)%(R/U)
        x=first-R/U/2 if first>=R/U/2 else first;typ=int(first>=R/U/2)
        while x<limit:
            t=jd0+Dn-D0+float(x);xx=float(x)-O
            correction=0 if mode=="mean" else prog(xx)*286/(760*287)
            tc=t+correction;q=tc+(0 if mode=="mean" else (-1 if mode=="reverse" and typ else 1)*sol(tc))
            out.append((q,typ,xx+q-t,t));x+=R/U/2;typ=1-typ
    return out
D0h=np.array([16+715/760,12,9,6,3,11.]);V0h=np.array([33+715/760,17,9,4,0,-6.])
DD=np.r_[D0h,D0h[::-1]];VV=np.r_[V0h,V0h[::-1]]
K=np.array([286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287])
def segment(t,typ,xx,kind):
    a=typ*6;b=a+6;D=DD[a:b].copy();V=VV[a:b].copy();baseD=D.copy();baseV=V.copy()
    f,stay,slow,ret=(1,4,3,5) if typ==0 else (4,1,2,0)
    bounds=np.r_[0,np.cumsum(D)]
    bb=np.array([prog(xx+l)*k/760 for l,k in zip(bounds,K[a:b+1])]);delta=np.diff(bb)
    if kind=="raw":return D,V,0
    D+=delta;V+=np.where(V==0,0,delta)
    if kind=="double":return D,V,0
    V[slow]+=delta[stay]
    if kind=="leave":return D,V,0
    if kind!="special":V[f]-=2*delta[ret]
    if kind=="retro2":return D,V,0
    D[f]=baseD[f]
    if kind=="dualSolar": # deliberately incomplete diagnostic, not historical solar rule
        z=(1 if typ==0 else -1)*(sol(t)-sol(t+bounds[f]))
        V[0]+=z if typ==0 else 0;V[-1]+=z if typ==1 else 0
        D[-1 if typ==0 else 0]+=z
    D[stay]+=V[f]-baseV[f] if kind in ("dualPost","dualPostPost","dualSolar") else delta[f]
    spill=max(0.,-D[stay]);D[stay]+=spill;D[slow]-=spill
    if kind=="dualPostPost":V[slow]+=D[stay]-baseD[stay]-delta[stay]
    return D,V,spill
def jd(y):return swe.julday(y,1,1,0,swe.JUL_CAL)
kinds=["raw","double","leave","special","retro2","dualPre","dualPost","dualPostPost","dualSolar"]
windows=[(724,762),(763,779),(780,799),(800,819)]
if __name__=="__main__":
 for lo,hi in windows:
    start,end=jd(lo),jd(hi+1);grid=np.arange(start,end,5)
    truth=np.array([modern(t,swe.MERCURY)[0] for t in grid])
    conj=roots2(el,start-150,end+150,2,True);stations=roots2(vel,start-150,end+150,.75)
    ev=events("same");res={}
    for mode in ["mean","same","reverse"]:
        ee=events(mode)
        for typ in (0,1):
            true=[t for t,j in conj if j==typ and start<=t<end];p=[t for t,j,*_ in ee if j==typ]
            ix=[min(range(len(p)),key=lambda i:abs(p[i]-t)) for t in true]
            print("conjunction",lo,mode,typ,len(true),len(set(ix)),np.mean([abs(p[i]-t) for i,t in zip(ix,true)]))
    for kind in kinds:
        errors={};gaps=[];arcs=[];bad=zero=0;evt=[];last=None
        for (t,typ,xx,_),(nt,ntyp,*_) in zip(ev,ev[1:]):
            if nt<=start or t>=end:continue
            D,V,spill=segment(t,typ,xx,kind)
            if np.any(D<0) or np.any((D==0)&(V!=0)) or np.any(np.sign(V)!=np.sign(VV[typ*6:typ*6+6])):
                bad+=1;continue
            zero+=int(np.sum(D==0));bounds=np.r_[0,np.cumsum(D)];va=np.r_[0,np.cumsum(V)]
            gaps.append(nt-t-bounds[-1]);arcs.append(wrap(sun(t)+va[-1]*360/C-sun(nt)))
            ix=np.where((grid>=t)&(grid<nt)&(grid-t<bounds[-1]))[0]
            for j in ix:
                a=bisect_right(bounds,grid[j]-t)-1
                if a>=6:continue
                v=va[a]+V[a]*(grid[j]-t-bounds[a])/D[a]
                errors[int(j)]=wrap(sun(t)+v*360/C-truth[j])
            if typ==0:last=(t,nt,bounds,V.copy())
            elif last and abs(last[1]-t)<1e-6 and start<=t<end:
                t0,_,b0,v0=last;s0=t0+(b0[4]+b0[5])/2;s1=t+(bounds[1]+bounds[2])/2
                tc=min([z for z,j in conj if j==1],key=lambda z:abs(z-t))
                st0=max(z for z,j in stations if j==1 and z<tc);st1=min(z for z,j in stations if j==0 and z>tc)
                arc=-wrap(modern(st1,swe.MERCURY)[0]-modern(st0,swe.MERCURY)[0]);predarc=-(v0[5]+V[0])*360/C
                evt.append([t,s0-st0,s1-st1,(s1-s0)-(st1-st0),predarc-arc,D[0]+b0[-1]-b0[-2],predarc,st1-st0,arc])
        res[kind]=(errors,bad,zero,np.array(gaps),np.array(arcs),np.array(evt))
    common=set.intersection(*(set(r[0]) for r in res.values()))
    print("grid",lo,hi,len(grid),len(common))
    for kind,(e,bad,zero,gaps,arcs,evt) in res.items():
        print(kind,len(e),bad,zero,np.mean([abs(e[i]) for i in common]),np.mean(abs(gaps)),np.mean(abs(arcs)),len(evt),np.mean(abs(evt[:,1:5]),axis=0),np.mean(abs(evt[:,5]-evt[:,7])),np.corrcoef(evt[:,7:9].T)[0,1],np.corrcoef(evt[:,5:7].T)[0,1] if np.std(evt[:,5])>1e-10 else None)
    for kind in ["raw","dualPre","dualPost","dualPostPost","dualSolar"]:
        arr=[]
        for e1,e2,e3 in zip(ev,ev[1:],ev[2:]):
            t,typ,x,_=e1;t2,typ2,x2,_=e2;t3,typ3,*_=e3
            if typ!=0 or not start<=t<end:continue
            D1,V1,_=segment(t,typ,x,kind);D2,V2,_=segment(t2,typ2,x2,kind)
            arr.append([sum(D1)+sum(D2)-(t3-t),wrap(sun(t)+(sum(V1)+sum(V2))*360/C-sun(t3))])
        print("full",lo,kind,len(arr),np.mean(abs(np.array(arr)),axis=0))
