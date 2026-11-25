"""P422: day-fraction allocation and first-midnight diagnostics.
Frozen P417/P421 conditional corrected stages. Modern positions score only.
Competing allocations are research hypotheses, not historical emendations.
"""
from fractions import Fraction as F
import numpy as np, math
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P419_预登记留出与速度兼容_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def near(x):return math.floor(x+F(1,2))
def alloc(D,scale,mode):
    X=[a*scale for a in D];fl=[math.floor(a) for a in X]
    r=[a-b for a,b in zip(X,fl)];total=near(sum(X));n=len(X)
    if mode=="prefix":
        c=[0]+[near(sum(X[:j])) for j in range(1,n+1)];q=[b-a for a,b in zip(c,c[1:])]
    elif mode=="largest":
        q=fl.copy()
        for i in sorted(range(n),key=lambda i:(-r[i],i))[:total-sum(fl)]:q[i]+=1
    elif mode=="pair":
        q=fl.copy();active=[i for i in range(n) if r[i]]
        while len(active)>1:
            active.sort(key=lambda i:(r[i],i));lo,hi=active[0],active[-1];a=r[lo]+r[hi]
            if a>=1:
                q[hi]+=1;r[hi]=0;r[lo]=a-1;active.remove(hi);active=[i for i in active if r[i]]
            else:r[hi]=a;r[lo]=0;active.remove(lo)
        if active:q[active[0]]+=near(r[active[0]])
    else:raise ValueError(mode)
    assert sum(q)==total and all(a>=0 for a in q)
    assert all(abs(F(a)-b)<1 for a,b in zip(q,X))
    return [F(a,scale) for a in q]
def H(t):
    n=t//1;return F(n*(n-1),2)+(t-n)*n
def w(t,D,V,d):return V*t/D+d*(H(t)-t*H(D)/D)
def vfirst(D,V,d):return V/D-d*H(D)/D
def main():
    windows=[(724,762),(763,779),(780,799),(800,819)]
    evs={p:extended(p,"ind") for p in PARS};data=[]
    for lo,hi in windows:
        for name,half,ds,tag in TABLES:
            start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
            last=start+5*math.floor((end-start-1e-8)/5)
            for (t,typ,xx),(nt,_,_) in zip(evs[name],evs[name][1:]):
                if nt<=start or t>last:continue
                D,V,_=segments(name,half,typ,xx,"leave" if name=="Venus" else "special")
                data.append((lo,hi,name,tag,t,typ,nt,D,V,ds if typ==0 else [-a for a in ds[::-1]]))
    print("version",swe.version,"cases",len(data),"positive segments",sum(sum(a>0 for a in x[7]) for x in data))
    for scale in (760,1):
        print("pair equals largest",sum(alloc(x[7],scale,"pair")==alloc(x[7],scale,"largest") for x in data),len(data))
        for mode in ("prefix","largest","pair"):
            for name in ("Venus","Mercury"):
                dur=[];bound=[];total=[];zero=0;lost=0;bad=0;gap=[];N=0
                for lo,hi,p,tag,t,typ,nt,D,V,ds in data:
                    if p!=name:continue
                    N+=1;q=alloc(D,scale,mode)
                    dur.extend(abs(float(a-b)) for a,b in zip(q,D))
                    bound.extend(abs(float(sum(q[:i])-sum(D[:i]))) for i in range(1,len(D)+1))
                    total.append(abs(float(sum(q)-sum(D))))
                    zero+=sum(a>0 and b==0 for a,b in zip(D,q))
                    lost+=sum(b==0 and v!=0 for b,v in zip(q,V))
                    bad+=any(b==0 and v!=0 for b,v in zip(q,V))
                    gap.append(float(sum(q)-sum(D)))
                print("ALLOC",scale,mode,name,N,"segMAE,max",np.mean(dur),max(dur),"boundaryMAE,max",np.mean(bound),max(bound),"totalmax",max(total),"zero+",zero,"nonzero_arc_collapsed",lost,"badcases",bad,"gapshift",min(gap),max(gap))
    # First stage only; deliberately not a completed midnight ephemeris.
    for name in ("Venus","Mercury"):
        efirst=[];ephase=[];elit=[];ealt=[];ecount=0;lit_err=[];alt_err=[];qerr=[];maxm=0;counts=0;edges=[0,0]
        for lo,hi,p,tag,t,typ,nt,D,V,ds in data:
            if p!=name:continue
            a,b,d=D[0],V[0],ds[0];h=1-(F(t-jd0)%1);v=vfirst(a,b,d)
            if h>min(a,F(nt-t)):continue
            counts+=1;assert w(h,a,b,d)==h*v
            q=near((1-h)*760);edges[0]+=q==0;edges[1]+=q==760
            hq=1-F(q,760);qerr.append(abs(float((hq-h)*v)))
            mmax=math.floor(min(a,F(nt-t))-h);maxm=max(maxm,mmax)
            for m in range(mmax+1):
                z=h+m;ref=w(z,a,b,d)
                literal=h*v+m*v+d*F(m*(m+1),2)
                alternative=h*v+m*v+d*F(m*(m-1),2)
                assert literal-ref==m*(1-h)*d and alternative-ref==-m*h*d
                jd=t+float(z);truth=swe.calc_ut(jd,PARS[name][-1],swe.FLG_MOSEPH)[0][0];anchor=sun(t)
                for lst,k in ((ephase,ref),(elit,literal),(ealt,alternative)):
                    lst.append(abs(wrap(anchor+float(k)*360/float(C)-truth)))
                lit_err.append(abs(float(literal-ref)));alt_err.append(abs(float(alternative-ref)))
                if m==0:efirst.append(ephase[-1])
                ecount+=1
        print("NIGHT",name,"cases",counts,"samples",ecount,"maxm",maxm,"initialMAE",np.mean(efirst),"phase/literal/alternative MAE",*[float(np.mean(z)) for z in (ephase,elit,ealt)],"vs phase max",max(lit_err),max(alt_err),"quant first max ancient deg",max(qerr),"edges",edges)
if __name__=="__main__":main()
