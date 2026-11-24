"""P420: frozen P419 polynomial profiles vs P418 uniform and old daily difference.
Raw stages only; no modern position enters the prediction. Also test daily-average vs instantaneous constraints.
"""
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("历推P419_预登记留出与速度兼容_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def evaluate(name,rows,ds,lo,hi):
    grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
    ys=np.array([swe.calc_ut(t,PARS[name][-1],swe.FLG_MOSEPH)[0][0] for t in grid])
    ev=extended(name,"ind");out={k:{} for k in ("uniform","daily","nonlinear")}
    p=profiles(name,rows)
    full=p+[v.subs(x,1-x) for v in p[::-1]]
    allrows=rows+rows[::-1]
    assert all(sp.integrate(v,(x,0,1))*rat(D)==rat(V) for v,(D,V) in zip(full,allrows))
    assert all(a.subs(x,1)==b.subs(x,0) for a,b in zip(full,full[1:]+full[:1]))
    fun=[sp.lambdify(x,sp.integrate(v,x)-sp.integrate(v,x).subs(x,0),"numpy") for v in full]
    h=len(rows);gaps=[];ends=[]
    for (t,typ,_),(nxt,_,_) in zip(ev,ev[1:]):
        if nxt<=grid[0] or t>grid[-1]:continue
        r=allrows[typ*h:typ*h+h];d=ds if typ==0 else [-a for a in ds[::-1]]
        D=np.array([float(a) for a,b in r]);V=np.array([float(b) for a,b in r])
        B=np.r_[0,np.cumsum(D)];A0=np.r_[0,np.cumsum(V)]
        gaps.append(nxt-t-B[-1]);ends.append(wrap(sun(t)+A0[-1]*360/float(C)-sun(nxt)))
        ids=np.where((grid>=t)&(grid<nxt)&(grid-t<B[-1]))[0]
        for j in ids:
            k=np.searchsorted(B,grid[j]-t,side="right")-1
            u=grid[j]-t-B[k];v0=V[k]*u/D[k]
            v1=v0+float(d[k])*(dayindex_float(u)-u*dayindex_float(D[k])/D[k])
            v2=D[k]*fun[typ*h+k](u/D[k])
            for key,v in zip(out,[v0,v1,v2]):
                out[key][int(j)]=wrap(sun(t)+(A0[k]+v)*360/float(C)-ys[j])
    assert all(set(z)==set(out["uniform"]) for z in out.values())
    return out,(len(grid),len(out["uniform"]),max(gaps),min(gaps),np.mean(np.abs(ends)),len(gaps))
def daily_boundary(name,r):
    p=profiles(name,r);first=[];last=[]
    for (D,V),v in zip(r,p):
        t=1/rat(D)
        first.append(sp.integrate(v,(x,0,t))*rat(D))
        last.append(sp.integrate(v,(x,1-t,1))*rat(D))
    conflict=2*r[3][1]/r[3][0]-1
    # For arithmetic progression of integer daily increments, minimizing
    # max of two absolute discrepancies to fixed daily anchors 1 and 0.
    assert (1+conflict/2+conflict/2)*r[3][0]/2==r[3][1]
    print("minimax",conflict/2,"slow daily first,last",first[3],last[3],
          "adjacent mean diffs",[float(b-a) for a,b in zip(last,first[1:])])
if __name__=="__main__":
    results={}
    for lo,hi in [(724,762),(763,779),(780,799),(800,819)]:
        for name,r,d,tag in TABLES:
            o,m=evaluate(name,r,d,lo,hi);results[lo,tag]=(o,m)
            print(lo,tag,m,[np.mean(np.abs(list(e.values()))) for e in o.values()])
        common=set.intersection(*(set(results[lo,t][0]["uniform"]) for t in ["raw","7","43"]))
        print("COMMON",len(common),[[np.mean([abs(e[j]) for j in common]) for e in results[lo,t][0].values()] for t in ["raw","7","43"]])
    for name,r,d,tag in TABLES:
        print(tag);daily_boundary(name,r)
