# F2cc — actual Python core executed; saved assembly not separately executed.
from pathlib import Path
import runpy
import numpy as np
from scipy.optimize import brentq
globals().update({k:v for k,v in runpy.run_path(str(Path(__file__).with_name("历推P481L8F2bq_民日进退与晨昏双锚_chatgpt.py"))).items() if not k.startswith("__")})
import swisseph as swe
Y=Ytick; P=Ptick; A=Atick; J=2285826512*4
fac=360/float(Z);lon=113+8/60+44/3600;off=2021279-N*Y//DAY
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
def pos(t):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    return (m[0]-s[0])%360-180,m,s
def vstep(t):
    p=t%A;side=int(p>=A//2);i=min(13,(p-side*(A//2))//DAY)
    return (V1,V2)[side][i]/84*fac
weights=np.array(([1]*13+[A/2/DAY-13])*2);vv=np.array(V1+V2)/84*fac
vmean=np.average(vv,weights=weights);norm=np.average(np.sqrt(vmean/vv),weights=weights)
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
def buildcc(w):
    lo=(N+71*w)*Y//P;hi=(N+71*(w+1))*Y//P
    ns=list(range(4*lo-4,4*hi+5));ts=[pt(n) for n in ns]
    ms=[(sunc(t)+F(n,4)*Z)*84 for n,t in zip(ns,ts)]
    bs=[Mc(t) for t in ts]
    cs=[(ms[i+1]-ms[i]-bs[i+1]+bs[i])*DAY/(ts[i+1]-ts[i]) for i in range(len(ts)-1)]
    def cum(t):
        i=bisect_right(ts,t)-1
        return ms[i]+Mc(t)-bs[i]+cs[i]*F(t-ts[i],DAY)
    assert all(cum(t)==m for t,m in zip(ts[:-1],ms[:-1]))
    out=[]
    for i in range(4,len(ns)-5):
        n=ns[i];t=n*P//4;dt=ts[i];u=dt/DAY+off-.5-lon/360
        phase=n%4
        fn=lambda j:(pos(j)[0]+180-phase*90+180)%360-180
        g=brentq(fn,u-2,u+2,xtol=1e-9)
        _,m,s=pos(g)
        orig=vstep(dt);left=float(cs[i-1])*fac/84;right=float(cs[i])*fac/84
        avg=float(cum(dt+DAY//2)-cum(dt-DAY//2))*fac/84
        rawavg=float(Mc(dt+DAY//2)-Mc(dt-DAY//2))*fac/84
        m0=swe.calc_ut(g-.5,swe.MOON,swe.FLG_MOSEPH)[0][0];m1=swe.calc_ut(g+.5,swe.MOON,swe.FLG_MOSEPH)[0][0]
        modernavg=(m1-m0)%360
        out.append([phase,m[3],modernavg,m[2]*149597870.7,vstep(t),orig,orig+left,orig+right,orig+(left+right)/2,avg,rawavg,left,right])
    return np.array(out)
def sumcc(a):
    out={}
    for p in range(4):
        q=a[a[:,0]==p];out[p]={'n':len(q),'mean':float(q[:,1].mean()),'bias':np.mean(q[:,4:11]-q[:,1,None],axis=0).tolist(),'mae':np.mean(abs(q[:,4:11]-q[:,1,None]),axis=0).tolist(),'mean24mae':np.mean(abs(q[:,9:11]-q[:,2,None]),axis=0).tolist(),'c':q[:,11:13].mean(axis=0).tolist()}
    return out
def distcc(a):
    out={}
    for p in range(4):
        q=a[a[:,0]==p];out[p]={}
        for k,j in [('mean_step',4),('true_step',5),('corrected_mid',8),('corrected24',9),('raw24',10)]:
            pred=384400*np.sqrt(vmean/q[:,j])/norm
            out[p][k]=[float(np.mean(abs(pred-q[:,3]))),float(np.mean(pred-q[:,3])),float(np.corrcoef(pred,q[:,3])[0,1])]
    return out
if __name__=='__main__':
    old=np.concatenate([buildcc(w) for w in [-1,0,1,2]]);new=buildcc(3)
    assert old.shape==(14052,13) and new.shape==(3512,13)
    print(json.dumps(dict(old=sumcc(old),new=sumcc(new),old_dist=distcc(old),new_dist=distcc(new),new_c_range=[float(new[:,11:].min()),float(new[:,11:].max())],new_c_absmean=float(np.mean(abs(new[:,11:])))),indent=2))
