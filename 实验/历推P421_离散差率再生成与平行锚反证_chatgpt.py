"""P421: five discrete difference regeneration candidates, frozen P417 corrected stages.
No modern positions used in rates. The anchor rule is a structural control.
"""
from pathlib import Path
import runpy,math
g=runpy.run_path(str(Path(__file__).with_name("历推P419_预登记留出与速度兼容_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
H=dayindex
HF=dayindex_float
modes=["fixed","span","relative","both","anchor"]
def moments(D):
    return H(D)/D,F(math.ceil(D)-1)-H(D)/D
def rates(D,V,d):
    if D==0:return F(0),F(0)
    m,n=moments(D)
    return V/D-d*m,V/D+d*n
def slopes(D,V,rows,ds,mode,typ):
    if mode=="anchor":
        h=len(D);a=2 if typ==0 else h-3;out=[F(0)]*h
        for step in [-1,1]:
            j=a+step;prev=V[a]/D[a]
            while 0<=j<h:
                if V[j]==0:prev=F(0)
                else:
                    m,n=moments(D[j]);k=n if step==-1 else -m
                    if k==0:return None
                    out[j]=(prev-V[j]/D[j])/k
                    prev=rates(D[j],V[j],out[j])[0 if step==-1 else 1]
                j+=step
        return out
    out=[]
    for D1,V1,(D0,V0),d in zip(D,V,rows,ds):
        if not V0 or not d:out.append(F(0));continue
        z=d
        if mode in ("relative","both"):z*= (V1/D1)/(V0/D0)
        if mode in ("span","both"):z*=F(math.ceil(D0)-1,math.ceil(D1)-1) if D1>1 else F(0)
        out.append(z)
    return out
def run(name,half,ds,lo,hi):
    grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
    ys=np.array([swe.calc_ut(t,PARS[name][-1],swe.FLG_MOSEPH)[0][0] for t in grid])
    ev=extended(name,"ind")
    out={m:{} for m in modes};stats={m:[0,0,0,[],0] for m in modes};total=0
    for (t,typ,xx),(nxt,_,_) in zip(ev,ev[1:]):
        if nxt<=grid[0] or t>grid[-1]:continue
        D,V,_=segments(name,half,typ,xx,"leave" if name=="Venus" else "special")
        rows=half if typ==0 else half[::-1];d0=ds if typ==0 else [-a for a in ds[::-1]]
        total+=1
        dd=np.array(D,dtype=float);vv=np.array(V,dtype=float)
        B=np.r_[0,np.cumsum(dd)];A0=np.r_[0,np.cumsum(vv)]
        ids=np.where((grid>=t)&(grid<nxt)&(grid-t<B[-1]))[0]
        for mode in modes:
            s=stats[mode];d=slopes(D,V,rows,d0,mode,typ)
            if d is None:s[0]+=1;continue
            ep=[rates(a,b,c) for a,b,c in zip(D,V,d)]
            s[1]+=sum(v*a<0 or v*b<0 for v,(a,b) in zip(V,ep))
            s[2]+=sum(a*b<0 for a,b in zip(d,d0))
            s[3].extend(float(abs(a[1]-b[0])) for a,b in zip(ep,ep[1:]))
            for a,b,c in zip(D,V,d):
                if a:
                    q=b/a-c*H(a)/a
                    assert a*q+c*H(a)==b
                    s[4]+=1
            if any(v*a<0 or v*b<0 for v,(a,b) in zip(V,ep)):
                s[0]+=1;continue
            for j in ids:
                k=np.searchsorted(B,grid[j]-t,side="right")-1
                u=grid[j]-t-B[k];dur=dd[k];arc=vv[k]
                v=arc*u/dur+float(d[k])*(HF(u)-u*HF(dur)/dur)
                out[mode][int(j)]=wrap(sun(t)+(A0[k]+v)*360/float(C)-ys[j])
    common=set.intersection(*(set(out[k]) for k in modes[:-1]))
    allcommon=set.intersection(*(set(out[k]) for k in modes))
    print(name,lo,total,len(common),len(allcommon))
    for k,e in out.items():
        s=stats[k]
        print(k,len(e),np.mean(np.abs(list(e.values()))),np.mean([abs(e[j]) for j in allcommon]),s[:3],np.mean(s[3]),s[4])
    return out,stats,total
if __name__=="__main__":
    results={}
    for lo,hi in [(724,762),(763,779),(780,799),(800,819)]:
        for name,r,d,tag in TABLES:
            print(tag);results[lo,tag]=run(name,r,d,lo,hi)
        common=set.intersection(*(set(results[lo,t][0][k]) for t in ["raw","7","43"] for k in modes))
        print("Venus all common",lo,len(common),{t:[np.mean([abs(results[lo,t][0][k][j]) for j in common]) for k in modes] for t in ["raw","7","43"]})
    print("total",sum(v[2] for v in results.values()),{k:sum(v[1][k][4] for v in results.values()) for k in modes})
