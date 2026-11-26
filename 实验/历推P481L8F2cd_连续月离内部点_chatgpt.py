# P481L8F2cd: core executed in Python; this saved entry not independently run.
from pathlib import Path
import runpy, numpy as np, swisseph as swe, math, json
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P481L8F2bq_民日进退与晨昏双锚_chatgpt.py"))).items() if not k.startswith("__")})
Y=Ytick; P=Ptick; A=Atick
fac=360/float(Z);lon=113+8/60+44/3600;off=2021279-N*Y//DAY
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
def pt(n):
    t=n*P//4
    return t+lerp(solar,t%Y)+lerp(mt,t%A)
def sunc(t):
    n,p=divmod(t,Y);i=min(23,bisect_right(K,p)-1)
    return Z*(n+F(i,24)+F(p-K[i],24*(K[i+1]-K[i])))
hal=A//2
halfs=[sum(ar[:13])+ar[13]*F(hal-13*DAY,DAY) for ar in [V1,V2]]
def Mc(t):
    n,p=divmod(t,A);s=int(p>=hal);q=p-s*hal;i=min(13,q//DAY);ar=[V1,V2][s]
    return n*sum(halfs)+(halfs[0] if s else 0)+sum(ar[:i])+ar[i]*F(q-i*DAY,DAY)
def wrap(x):return (x+180)%360-180
def obs(t):
    u=float(t/DAY)+off-.5-lon/360
    m=swe.calc_ut(u,swe.MOON,swe.FLG_MOSEPH)[0][0]
    s=swe.calc_ut(u,swe.SUN,swe.FLG_MOSEPH)[0][0]
    return m,s
def runwin(w):
    lo=(N+71*w)*Y//P;hi=(N+71*(w+1))*Y//P
    ns=range(4*lo,4*hi+1);ts=[pt(n) for n in ns]
    ms=[(sunc(t)+F(n,4)*Z)*84 for n,t in zip(ns,ts)]
    bs=[Mc(t) for t in ts]
    ends=np.array([obs(t) for t in ts]);rows=[]
    for i in range(len(ts)-1):
        n=4*lo+i;a,b=ts[i:i+2];da=ms[i+1]-ms[i]-bs[i+1]+bs[i]
        e0=wrap((n%4)*90-(ends[i,0]-ends[i,1]))
        e1=wrap(((n+1)%4)*90-(ends[i+1,0]-ends[i+1,1]))
        for k in [1,2,3]:
            f=F(k,4);t=a+(b-a)*f
            sun=sunc(t);raw=ms[i]+Mc(t)-bs[i];corr=raw+f*da
            preds=np.array([float((raw/84-sun)%Z)*fac,float((corr/84-sun)%Z)*fac,(n%4)*90+90*float(f)])
            m,s=obs(t);err=wrap(preds-(m-s));shape=wrap(err-(float(1-f)*e0+float(f)*e1))
            abs_err=wrap(np.array([270+float((raw/84)%Z)*fac,270+float((corr/84)%Z)*fac,270+float(sun%Z)*fac+preds[2]])-m)
            rows.append([n%4,k,*err,*shape,*abs_err])
    return np.array(rows)
def summarize(a):
    return {"n":len(a),"all":np.mean(abs(a[:,2:]),axis=0).tolist(),"phase":{str(p):np.mean(abs(a[a[:,0]==p,2:]),axis=0).tolist() for p in range(4)},"interior":{str(k):np.mean(abs(a[a[:,1]==k,2:]),axis=0).tolist() for k in [1,2,3]}}
if __name__=='__main__':
    old=np.concatenate([runwin(w) for w in [-1,0,1,2]]);new=runwin(3)
    assert old.shape==(42156,11) and new.shape==(10536,11)
    print(json.dumps({"old":summarize(old),"new":summarize(new)},indent=2))
    for i in [5.145,5.930080439]:
        c=math.cos(math.radians(i));print(i,math.degrees(math.asin((1-c)/(1+c))))
