# GZ146: independent quarter roots with old syzygy or newmoon anchors.
from pathlib import Path
import runpy,re,json
from scipy.optimize import brentq
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("GZ144_离散迟疾分数积分与黄道独立窗口_chatgpt.py"))).items() if not k.startswith("__")})
base=2188925.56-116.5/360
def moon(t):return swe.calc_ut(base+t,swe.MOON,swe.FLG_MOSEPH)[0][0]
def sun(t):return swe.calc_ut(base+t,swe.SUN,swe.FLG_MOSEPH)[0][0]
src=Path(__file__).with_name("GZ135_托勒密原表插值与比数取整_chatgpt.js").read_text(encoding="utf-8")
raw=json.loads(re.search(r'const raw=(".*?");',src).group(1))
rr=np.array([[float(x) for x in l.split()] for l in raw.splitlines()])
rows=np.column_stack((rr[:,0],rr[:,1::2]+rr[:,2::2]/60))
def sign(x):return -1 if x%360>180 else 1
def tab(a,k):
    a=a%360;return np.interp(min(a,360-a),rows[:,0],rows[:,k])
def pt(A,D):
    c=(2*D)%360;b=(A+sign(c)*tab(c,1))%360
    return -sign(b)*(tab(b,2)+tab(b,3)*tab(c,4)/60)
assert abs(pt(262+20/60,78+13/60)-7.424166768480416)<1e-10
def correction(x,start,U,model):
    D=360*(x-start)/S; A=360*(x+U)/T+180
    if model=="none":return 0.
    if model=="ptolemy":return pt(A,D)-pt(A,0)
    amp={"india":2+29/60,"modern":2.548}[model]
    return -amp*math.sin(math.radians(D))*math.cos(math.radians(A-D))
def run146(N,R,U):
    mid=N*(Y-math.floor(N/100)*.0001);start=mid-(mid+R)%S
    ss=lambda x:(x-mid+solar(x-mid))*scale
    ts0=lambda i:start+i*S/4
    def d1(i):
        t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)
    ia=np.arange(-8,65)
    aa=np.array([d1(i) for i in ia])
    def newroot(i,model):
        t=ts0(i);tt=d1(i)
        F=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*scale
        return brentq(lambda x:F(x)-F(tt)+correction(x,start,U,model),tt-.6,tt+.6)
    xref=[]
    for i,t,tb in zip(ia[:-1],aa[:-1],aa[1:]):
        if not mid<=t<mid+Y:continue
        d,db=day(t),day(tb);n=round(db-d)
        xref.extend(d+l+frac(d+l,mid,i%4<2) for l in range(1,n))
    actual=np.array([moon(x) for x in xref])
    quarters=[i for i,t in zip(ia,aa) if i%2 and mid<=t<mid+Y]
    true={i:brentq(lambda x:wrap(moon(x)-sun(x)-90*i),ts0(i)-.9,ts0(i)+.9) for i in quarters}
    out={}
    out[("direct","old")]=([(d1(i)-true[i])*1440 for i in quarters],None)
    for model in ["none","india","modern","ptolemy"]:
        out[("direct",model)]=([(newroot(i,model)-true[i])*1440 for i in quarters],None)
        shape=lambda x:(M*x-lunar(x+U))*scale+correction(x,start,U,model)
        for mode,step in [("syzygy",2),("newmoon",4),("all",1)]:
            inds=ia[ia%step==0];times=np.array([d1(i) for i in inds])
            anchors=np.array([ss(x)+90*i for i,x in zip(inds,times)])
            offsets=anchors-np.array([shape(x) for x in times])
            def L(x):return shape(x)+np.interp(x,times,offsets)
            roots={i:brentq(lambda x:L(x)-ss(x)-90*i,ts0(i)-.9,ts0(i)+.9) for i in quarters}
            pred=np.array([270+L(x) for x in xref])
            out[(mode,model)]=([(roots[i]-true[i])*1440 for i in quarters],wrap(pred-actual).tolist())
    return {"N":N,"R":R,"n":len(xref),"quarter":len(quarters),"qphase":[int(i%4) for i in quarters],"out":out}
def aggregate(sub):
    g={}
    for k in sub[0]["out"]:
        ev=np.array([z for r in sub for z in r["out"][k][0]])
        phases=np.array([i for r in sub for i in r["qphase"]])
        vals=[z for r in sub for z in (r["out"][k][1] or [])]
        g["/".join(k)]={"nq":len(ev),"mae":float(np.mean(abs(ev))),"upper":float(np.mean(abs(ev[phases==1]))),"lower":float(np.mean(abs(ev[phases==3]))),"maxmin":float(max(abs(ev))),"n":len(vals),"rmse":float(np.sqrt(np.mean(np.square(vals)))) if vals else None}
    return g
if __name__=="__main__":
    Ns=[0,19,313,166,319,95,241,47,287]
    res=[run146(N,R,U) for N in Ns for R,U in [(20.185,13.1904),(20.205,13.0205)]]
    assert sum(r["n"] for r in res)==5720 and sum(r["quarter"] for r in res)==446
    print(json.dumps({"prior":aggregate(res[:14]),"new":aggregate(res[14:]),"all":aggregate(res)},indent=2))
