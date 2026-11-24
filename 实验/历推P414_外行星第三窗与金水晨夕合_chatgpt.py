"""P414: frozen outer-planet extension, inner-planet mean-table diagnostic.
Candidate Venus 7 days is mathematical only, not an emendation."""
from pathlib import Path
p=Path(__file__).with_name("历推P413_外行星统一函数_chatgpt.py")
src=p.read_text(encoding="utf-8")
assert src.count("range(N0-3,N0+59)")==1
g={"__file__":str(p),"__name__":"p413_frozen"}
exec(compile(src.replace("range(N0-3,N0+59)","range(N0-3,N0+80)"),str(p),"exec"),g)
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
def errs(ev,p,lo,hi):
    grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
    ts=[e[0] for e in ev];err={}
    for t in grid:
        i=bisect_right(ts,t)-1;st,ds,ar=ev[i];bounds=np.r_[0,np.cumsum(ds)]
        if np.any(ds<=0):continue
        j=bisect_right(bounds,t-st)-1
        if j>=len(ds):continue
        v=sun(st)+(sum(ar[:j])+ar[j]*(t-st-bounds[j])/ds[j])*360/float(C)
        err[t]=wrap(v-calc(t,p))
    return err
V=[(f(41,719),f(52,719)),(f(171),f(206)),(f(12),f(12)),(f(42),f(31)),(f(8),0),(f(10),-f(5)),(f(6),-f(5))]
Me=[(f(16,715),f(33,715)),(f(12),f(17)),(f(9),f(9)),(f(6),f(4)),(f(3),0),(f(11),-f(6))]
Vfix=V.copy();Vfix[-1]=(f(7),-f(5))
def tab(rows):
    full=rows+rows[::-1];T=[F(0)];E=[F(0)]
    for d,v in full:T.append(T[-1]+F(d,760));E.append(E[-1]+F(v-d,760))
    return T,E
def shape(rows,p,lo,hi):
    t,e=tab(rows);T=np.array(t,dtype=float);E=np.array(e,dtype=float)*360/float(C)
    roots=actual(p,lo,hi)
    signs=[np.sign(wrap(calc(t+.1,p)-calc(t+.1,swe.SUN))-wrap(calc(t-.1,p)-calc(t-.1,swe.SUN))) for t in roots]
    errors={};halfs={1:[],-1:[]};peaks={1:[],-1:[]}
    for i,(a,b) in enumerate(zip(roots,roots[1:])):
        s=signs[i]
        if s==signs[i+1]:continue
        halfs[s].append(b-a)
        grid=np.arange(a,b,.5);els=[wrap(calc(t,p)-calc(t,swe.SUN)) for t in grid];peaks[s].append(max(np.abs(els)))
        mid=len(rows);j=mid if s==-1 else 0;k=len(T) if s==-1 else mid+1
        rel=T[j:k]-T[j];vals=E[j:k]-E[j]
        for t,el in zip(grid,els):
            if t-a<=rel[-1]:errors[t]=np.interp(t-a,rel,vals)-el
    print(len(roots),[(s,len(v),min(v),max(v),np.mean(v)) for s,v in halfs.items()],[(s,min(v),max(v),np.mean(v)) for s,v in peaks.items()])
    return errors
if __name__=="__main__":
    allerr={}
    for name,(*pp,p) in params.items():
        ev=events(*pp)
        for lo,hi in [(724,762),(763,779),(780,799)]:
            print(name,lo,score(ev,p,pp[0],lo,hi))
            allerr[name,lo]=errs(ev,p,lo,hi)
    for lo in (724,763,780):
        a,b=allerr["J raw",lo],allerr["J candidate",lo];k=a.keys()&b.keys()
        print(lo,len(k),len(a.keys()-b.keys()),len(b.keys()-a.keys()),[np.mean([abs(z[t]) for t in k]) for z in (a,b)])
    for rows,R in [(V,177503012),(Vfix,177503012),(Me,35227972)]:
        T,E=tab(rows);print(T,E,"D minus period seconds",float((T[-1]-F(R,100*U))*86400))
    for lo,hi in [(724,762),(763,779)]:
        a=shape(V,swe.VENUS,lo,hi);b=shape(Vfix,swe.VENUS,lo,hi);k=a.keys()&b.keys()
        print("Venus common",lo,len(a),len(b),len(k),[np.mean([abs(z[t]) for t in k]) for z in (a,b)])
    a=shape(Me,swe.MERCURY,724,762);print("Mercury",len(a),np.mean(np.abs(list(a.values()))),np.sqrt(np.mean(np.square(list(a.values())))))
