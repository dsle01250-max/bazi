# GZ145: same GZ144 samples, paired ablation; modern anchors diagnostic only.
from pathlib import Path
import runpy
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("GZ144_离散迟疾分数积分与黄道独立窗口_chatgpt.py"))).items() if not k.startswith("__")})
from scipy.optimize import brentq
from collections import defaultdict
base=2188925.56-116.5/360
def moon(t):return swe.calc_ut(base+t,swe.MOON,swe.FLG_MOSEPH)[0][0]
def sun(t):return swe.calc_ut(base+t,swe.SUN,swe.FLG_MOSEPH)[0][0]
def delta(t,start,U):
    D=2*math.pi*(t-start)/S; A=2*math.pi*(t+U)/T
    return 2.548*math.sin(D)*math.cos(D-A)
def unroll(angle,target):return target+wrap(angle-target)
def run145(N,R,U):
    mid=N*(Y-math.floor(N/100)*.0001);start=mid-(mid+R)%S
    anchors=[]
    for i in range(-8,65):
        t=start+i*S/4;tt=t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)
        F=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*scale
        tc=brentq(lambda x:F(x)-F(tt)+delta(x,start,U),tt-.5,tt+.5)
        tr=brentq(lambda x:wrap(moon(x)-sun(x)-90*i),tt-.6,tt+.6)
        anchors.append((i,tt,tc,tr))
    out=[];event=[]
    for i,tt,tc,tr in anchors:
        if mid<=tt<mid+Y:event.append((i%4,(tt-tr)*1440,(tc-tr)*1440))
    for a,b in zip(anchors,anchors[1:]):
        i,t,*_=a;j,tb,*_=b
        if not mid<=t<mid+Y:continue
        dusk=i%4<2;d=day(t);db=day(tb);n=round(db-d)
        if n<2:continue
        ts=np.array([d+l+frac(d+l,mid,dusk) for l in range(n+1)])
        ref=np.array([moon(x) for x in ts])
        shapes={"continuous":np.diff([M*x-lunar(x+U) for x in ts]),"integral":np.diff([primitive(x+U) for x in ts])}
        shcorr=np.diff([delta(x,start,U)/scale for x in ts])
        def emit(tm,lm,ys):
            for sm,inc in shapes.items():
                for sc in [0,1]:
                    inc2=inc+sc*shcorr;inc2=inc2+(ys[1]-ys[0]-inc2.sum())/n
                    pred=270+(ys[0]+np.cumsum(inc2)[:-1])*scale
                    out.extend((tm,lm,sm,sc,float(e)) for e in wrap(pred-ref[1:-1]))
        for tm,k in [('old',1),('delta',2),('true',3)]:
            for lm in ['old','true']:
                ys=[]
                for anc,ts0,dd in [(a,ts[0],d),(b,ts[-1],db)]:
                    ii=anc[0];x=anc[k];y=x-mid+solar(x-mid)+ii*Q
                    if lm=='true':y=(unroll(moon(x),270+y*scale)-270)/scale
                    ys.append(y+(ts0-x)*V[idx(dd+U)])
                emit(tm,lm,ys)
        ys=[]
        for anc,ts0 in [(a,ts[0]),(b,ts[-1])]:
            ii,x=anc[:2];y=x-mid+solar(x-mid)+ii*Q
            ys.append((unroll(moon(ts0),270+y*scale)-270)/scale)
        emit('oracle','oracle',ys)
    return out,event
if __name__=="__main__":
    res=[run145(N,R,U) for N in [0,19,313,166,319,95,241] for R,U in [(20.185,13.1904),(20.205,13.0205)]]
    g=defaultdict(list)
    for out,ev in res:
        for *k,e in out:g[tuple(k)].append(e)
    ev=np.array([e for _,ev in res for e in ev])
    assert all(len(z)==4454 for z in g.values())
    assert abs(np.sqrt(np.mean(np.square(g[('old','old','continuous',0)])))-1.3612796243059986)<1e-9
    print(json.dumps({"models":[{"key":k,"n":len(z),"rmse":float(np.sqrt(np.mean(np.square(z))))} for k,z in g.items()],"events":[{"phase":i,"n":len(ev[ev[:,0]==i]),"mae_minutes":np.mean(abs(ev[ev[:,0]==i,1:]),axis=0).tolist()} for i in range(4)]},indent=2))
