"""P419: frozen P418 holdout and exact continuous-speed compatibility.
The piecewise polynomial profiles are existence witnesses, not historical algorithms.
"""
from pathlib import Path
import inspect,runpy
import sympy as sp
g=runpy.run_path(str(Path(__file__).with_name("历推P418_每日渐差与开方根及金水星位_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
# Extend only the event enumeration horizon, without changing the old file.
src=inspect.getsource(events)
assert src.count("range(N0-3,N0+80)")==1
ns=dict(events.__globals__)
exec(compile(src.replace("range(N0-3,N0+80)","range(N0-3,N0+102)"),"<extended P417 events>","exec"),ns)
extended=ns["events"]
errors_model.__globals__["events"]=extended
x=sp.symbols("x")
def rat(v):return sp.Rational(v.numerator,v.denominator)
def profiles(name,rows):
    m=[rat(V/D) for D,V in rows]
    if name=="Venus":
        faststart=2*m[1]-1;start=2*m[0]-faststart;w=12*m[3]-8
        mid=-sp.Rational(2,3);end=2*m[6]-mid
        return [start+(faststart-start)*x,faststart+(1-faststart)*x,sp.Integer(1),1-(1-w)*x**2-w*x**3,sp.Integer(0),mid*(1-(1-x)**3),mid+(end-mid)*x]
    fs=sp.Rational(9,4);start=2*m[0]-fs
    return [start+(fs-start)*x,1+(fs-1)*(1-x)**2,sp.Integer(1),1-x**2,sp.Integer(0),2*m[5]*x]
def compatibility(name,rows,ds):
    m=[V/D for D,V in rows]
    u=[None]*(len(rows)+1);u[2]=u[3]=F(1)
    for i in [1,0]:u[i]=2*m[i]-u[i+1]
    u[4]=u[5]=F(0)
    for i in range(5,len(rows)):u[i+1]=2*m[i]-u[i]
    print("linear conflict",2*m[3]-1,rows[3][1]-rows[3][0]/2)
    print("local slopes",[(float((u[i+1]-u[i])*760/D),float(d*760)) for i,((D,V),d) in enumerate(zip(rows,ds))])
    p=profiles(name,rows)
    full=p+[v.subs(x,1-x) for v in p[::-1]]
    for v,(D,V) in zip(full,rows+rows[::-1]):
        assert sp.integrate(v,(x,0,1))*rat(D)==rat(V)
    assert all(a.subs(x,1)==b.subs(x,0) for a,b in zip(full,full[1:]+full[:1]))
    print("polynomials",p)
    print("derivatives",[sp.factor(sp.diff(v,x)) for v in p])
    print("boundaries",[(v.subs(x,0),v.subs(x,1)) for v in p])
if __name__=="__main__":
    for lo,hi in [(724,762),(800,819)]:
        es=[]
        for name,r,d,tag in TABLES:
            print(tag)
            out=errors_model(name,r,d,"raw",lo,hi)
            if name=="Venus":es.append(out)
            errors_model(name,r,d,"leave" if name=="Venus" else "special",lo,hi)
        common=set.intersection(*(set(e[k]) for e in es for k in e))
        print("Venus common",lo,len(common),[[np.mean([abs(e[k][j]) for j in common]) for k in ["uniform","daily","daily_new_centered"]] for e in es])
        grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
        for name,r,d,tag in TABLES:
            for kind in ("raw","leave" if name=="Venus" else "special"):
                ev=extended(name,"ind");gaps=[]
                for (t,typ,xx),(nextt,_,_) in zip(ev,ev[1:]):
                    if nextt<=grid[0] or t>grid[-1]:continue
                    D,V,_=segments(name,r,typ,xx,kind)
                    gaps.append(nextt-t-float(sum(D)))
                print("gaps",tag,kind,max(gaps),min(gaps))
    for name,r,d,tag in TABLES:
        print(tag);compatibility(name,r,d)
