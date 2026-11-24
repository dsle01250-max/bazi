"""P417: inner-planet conditional absolute longitude. Fixed Julian-date grids.
No modern planet positions enter predictions; no gap interpolation.
P415/P416 parameters frozen; 1x stage differences even when Venus conjunction is doubled.
"""
from pathlib import Path
from bisect import bisect_right
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P416_金倍跨历尺度与迟行候选_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def sun(t): return (270+360*(phase(t)-sol(t))/float(Y))%360
KV=[(797,209),(791,209),(515,156),(515,137),(515,92),(515,86),(515,84),(515,83),(515,84),(515,86),(515,92),(515,137),(515,156),(797,209),(797,209)]
KM=[(286,287),(286,287),(495,194),(496,195),(497,196),(498,197),(500,198),(498,198),(497,196),(496,195),(493,194),(286,287),(286,287)]
water=[(f(16,715),f(33,715)),(f(12),f(17)),(f(9),f(9)),(f(6),f(4)),(f(3),F(0)),(f(11),-f(6))]
def events(name,mode):
    R,d,rs,m,k,p=PARS[name];R=F(R,100);d=F(d,100);prog=make_prog(rs,d);P=R/U
    out=[];up=None
    for n in range(N0-3,N0+80):
        Dn=n*S//U;limit=(n+1)*S//U-Dn;O=(n*d%(C*U))/U
        first=((R-Dn*U%R)/U)%P
        x=first-P/2 if first>=P/2 else first;typ=1 if first>=P/2 else 0
        while x<limit:
            t=jd0+Dn-D0+float(x);c=prog(x-O)*F(m,760*k)
            fac=(2 if name=="Venus" else 1) if mode!="single" else 1
            if mode=="mean":q=t;corr=F(0)
            elif mode=="prop" and typ==1:
                if up is None:x+=P/2;typ=1-typ;continue
                q=up+float(P/2);corr=F(q-t)
            else:
                tc=t+float(fac*c);q=tc+sol(tc);corr=fac*c+F(sol(tc))
                if typ==0:up=q
            out.append((q,typ,x-O+corr));x+=P/2;typ=1-typ
    return out
def segments(name,half,typ,xx,kind):
    rows=half+half[::-1];h=len(half);i0=typ*h;i1=i0+h;rows=rows[i0:i1]
    D=[a for a,b in rows];V=[b for a,b in rows];ls=[F(0)]
    for a in D:ls.append(ls[-1]+a)
    if kind=="raw":return D,V,0
    R,d,rs,_,_,p=PARS[name];prog=make_prog(rs,F(d,100));K=KV if name=="Venus" else KM
    b=[prog(xx+l)*F(a,760*c) for l,(a,c) in zip(ls,K[i0:i1+1])]
    delta=[v-u for u,v in zip(b,b[1:])]
    D=[a+z for a,z in zip(D,delta)]
    V=[a+z if a else a for a,z in zip(V,delta)]
    spill=0
    if kind in ("leave","special"):
        stay=4 if typ==0 else (2 if name=="Venus" else 1)
        slow=stay-1 if typ==0 else stay+1
        V[slow]+=delta[stay]
        if name=="Mercury" and kind=="special":
            fast=1 if typ==0 else 4
            D[fast]=rows[fast][0];D[stay]+=delta[fast]
            if D[stay]<0:D[slow]+=D[stay];D[stay]=F(0);spill=1
        assert sum(V)==sum(b for a,b in rows)+sum(delta)
        assert sum(D)==sum(a for a,b in rows)+sum(delta)
    return D,V,spill
def evaluate(name,half,mode,kind,grid,ys):
    ev=events(name,mode);es={};gaps=[];jumps=[];neg=0;reversals=0;zero=0;spill=0;n=0
    for (t,typ,xx),(nextt,_,_) in zip(ev,ev[1:]):
        if nextt<=grid[0] or t>grid[-1]:continue
        D,V,s=segments(name,half,typ,xx,kind)
        n+=1;spill+=s;zero+=sum(x==0 for x in D)
        if any(x<0 or (x==0 and v!=0) for x,v in zip(D,V)):
            neg+=1;continue
        base=half if typ==0 else half[::-1]
        reversals+=sum((v>0 and vv<0) or (v<0 and vv>0) for (_,v),vv in zip(base,V))
        bounds=np.r_[0,np.cumsum([float(x) for x in D])]
        arcs=np.r_[0,np.cumsum([float(x) for x in V])]
        gaps.append(nextt-t-bounds[-1])
        jumps.append(wrap(sun(t)+arcs[-1]*360/float(C)-sun(nextt)))
        ix=np.where((grid>=t)&(grid<nextt)&(grid-t<bounds[-1]))[0]
        for j in ix:
            k=bisect_right(bounds,grid[j]-t)-1
            if k>=len(D):continue
            q=arcs[k]+(arcs[k+1]-arcs[k])*(grid[j]-t-bounds[k])/(bounds[k+1]-bounds[k])
            es[int(j)]=wrap(sun(t)+q*360/float(C)-ys[j])
    a=np.array(list(es.values()))
    return es,dict(n=n,cover=len(a),mae=float(np.mean(abs(a))),rmse=float(np.sqrt(np.mean(a*a))),max=float(np.max(abs(a))),bad=neg,rev=reversals,zero=zero,spill=spill,gapmax=max(gaps),overlapmin=min(gaps),endpoint_mae=float(np.mean(np.abs(jumps))))
if __name__=="__main__":
    for lo,hi in [(724,762),(763,779),(780,799)]:
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        for name,halves in [("Venus",[("raw",base),("7",alt7),("43",alt43)]),("Mercury",[("raw",water)])]:
            ys=np.array([swe.calc_ut(t,PARS[name][-1],swe.FLG_MOSEPH)[0][0] for t in grid])
            modes=["mean","ind","single","prop"] if name=="Venus" else ["mean","ind","prop"]
            kinds=["raw","double","leave"]+(["special"] if name=="Mercury" else [])
            res={(label,mode,kind):evaluate(name,half,mode,kind,grid,ys) for label,half in halves for mode in modes for kind in kinds}
            common=set.intersection(*(set(e) for e,s in res.values()))
            print(lo,hi,name,len(grid),len(common))
            for key,(e,s) in res.items():print(key,s,"commonMAE",float(np.mean([abs(e[j]) for j in common])))
