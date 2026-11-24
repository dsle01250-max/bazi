"""P418: exact arithmetic-series checks and frozen P417 within-stage alternatives.
Uses P417 conditional events/segments unchanged. Modern Moshier positions only for scoring.
"""
from pathlib import Path
import runpy, math
g=runpy.run_path(str(Path(__file__).with_name("历推P417_金水绝对黄经与共同取样_chatgpt.py")))
globals().update({k:v for k,v in g.items() if not k.startswith("__")})
dv=[F(16,3*760),-F(9,5*760),F(0),-F(10,760),F(0),-F(9,760),-F(15,760)]
dm=[F(22,760),-F(50,760),F(0),-F(76,760),F(0),-F(31,760)]
TABLES=[("Venus",base,dv,"raw"),("Venus",alt7,dv,"7"),("Venus",alt43,dv,"43"),("Mercury",water,dm,"M")]
def full(rows,ds):return list(zip(rows+rows[::-1],ds+[-x for x in ds[::-1]]))
def dayindex(t):
    n=t//1;return F(n*(n-1),2)+(t-n)*n
def poly(t,D,V,d):return V*t/D+d*t*(t-D)/2
def discrete(t,D,V,d):return V*t/D+d*(dayindex(t)-t*dayindex(D)/D)
def sqrtF(q):
    a,b=math.isqrt(q.numerator),math.isqrt(q.denominator)
    assert a*a==q.numerator and b*b==q.denominator
    return F(a,b)
def exact(rows,ds):
    residual=[];n=0;inv=0;large=0;endpoints=[]
    for (D,V),d in full(rows,ds):
        v0=V/D-d*(D-1)/2;v1=V/D+d*(D-1)/2
        error=D*v0+d*(D-1)/D*D*(D-1)/2-V
        assert error==-d*(D-1)/2
        assert poly(D,D,V,d)==V and discrete(D,D,V,d)==V
        residual.append(abs(error));endpoints.append((v0,v1))
        for k in range(int(D)+1):
            assert poly(F(k),D,V,d)==sum((v0+i*d for i in range(k)),F(0))
            n+=1
            if V==0 or d==0:continue
            sgn=1 if V>0 else -1;a=sgn*v0;acc=sgn*d;s=sgn*poly(F(k),D,V,d)
            q=2*a-acc;root=sqrtF(q*q+8*acc*s)
            assert (-q+root)/(2*acc)==k
            inv+=1
            if acc<0:
                assert (-q-root)/(2*acc)>D
                large+=1
    print("exact",n,inv,large,"literal residual",float(max(residual)),"endpoints",[(float(a),float(b)) for a,b in endpoints])
def dayindex_float(t):
    n=np.floor(t);return n*(n-1)/2+(t-n)*n
def errors_model(name,half,ds,kind,lo,hi):
    grid=np.arange(swe.julday(lo,1,1,0,swe.JUL_CAL),swe.julday(hi+1,1,1,0,swe.JUL_CAL),5)
    ys=np.array([swe.calc_ut(t,PARS[name][-1],swe.FLG_MOSEPH)[0][0] for t in grid])
    ev=events(name,"ind");out={m:{} for m in ["uniform","quadratic","daily","daily_new_centered"]}
    fail={m:0 for m in out};n=0;z=0
    for (t,typ,xx),(nextt,_,_) in zip(ev,ev[1:]):
        if nextt<=grid[0] or t>grid[-1]:continue
        D,V,_=segments(name,half,typ,xx,kind);d=ds if typ==0 else [-x for x in ds[::-1]]
        n+=1;z+=sum(a==0 for a in D)
        if any(a<0 or (a==0 and v!=0) for a,v in zip(D,V)):
            for k in fail:fail[k]+=1
            continue
        dd=np.array(D,dtype=float);vv=np.array(V,dtype=float);aa=np.array(d,dtype=float)
        bounds=np.r_[0,np.cumsum(dd)];arcs=np.r_[0,np.cumsum(vv)]
        ix=np.where((grid>=t)&(grid<nextt)&(grid-t<bounds[-1]))[0]
        for shape in out:
            valid=True
            for duration,arc,acc in zip(D,V,d):
                if duration==0:continue
                if shape=="quadratic":a,b=arc/duration-acc*duration/2,arc/duration+acc*duration/2
                elif shape.startswith("daily"):
                    if shape=="daily_new_centered":acc*= (duration-1)/duration
                    mu=dayindex(duration)/duration
                    a,b=arc/duration-acc*mu,arc/duration+acc*(math.ceil(duration)-1-mu)
                else:a=b=arc/duration
                if arc*a<0 or arc*b<0:valid=False;break
            if not valid:fail[shape]+=1;continue
            for j in ix:
                k=np.searchsorted(bounds,grid[j]-t,side="right")-1
                if k>=len(dd):continue
                u=grid[j]-t-bounds[k];Dk,Vk,ak=dd[k],vv[k],aa[k]
                if shape=="uniform":p=Vk*u/Dk
                elif shape=="quadratic":p=Vk*u/Dk+ak*u*(u-Dk)/2
                else:
                    if shape=="daily_new_centered":ak*=(Dk-1)/Dk
                    p=Vk*u/Dk+ak*(dayindex_float(u)-u*dayindex_float(Dk)/Dk)
                out[shape][int(j)]=wrap(sun(t)+(arcs[k]+p)*360/float(C)-ys[j])
    common=set.intersection(*(set(e) for e in out.values()))
    print(name,kind,lo,hi,len(grid),n,z,fail,len(common),{k:(len(e),float(np.mean([abs(e[j]) for j in common]))) for k,e in out.items()})
    return out
if __name__=="__main__":
    for _,r,d,tag in TABLES:print(tag);exact(r,d)
    for lo,hi in [(724,762),(763,779),(780,799)]:
        es=[]
        for name,r,d,tag in TABLES:
            print(tag)
            out=errors_model(name,r,d,"raw",lo,hi)
            if name=="Venus":es.append(out)
            errors_model(name,r,d,"leave" if name=="Venus" else "special",lo,hi)
        common=set.intersection(*(set(x[k]) for x in es for k in x))
        print("Venus all raw common",lo,len(common),[[float(np.mean([abs(e[k][j]) for j in common])) for k in ["uniform","daily","daily_new_centered"]] for e in es])
