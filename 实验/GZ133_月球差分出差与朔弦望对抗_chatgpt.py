# GZ133 actual Python core replay. No fitting; historical inputs inherited GZ131/132.
# Requires numpy, scipy, pyswisseph. Modern physical terms are controls, not ancient reconstruction.
import numpy as np, swisseph as swe, json, runpy
from pathlib import Path
from scipy.optimize import brentq
g=runpy.run_path(str(Path(__file__).with_name("GZ131_定朔真实合朔外验_chatgpt.py")))
A,B,T=g["A"],g["B"],g["T"];C=365.2575
solar,lunar,v,phase=g["solar"],g["lunar"],g["v"],g["phase"]
def wrap(x):return (x+180)%360-180
def correction(D,m,kind):
    e=1.274*(np.sin(2*D-m)+np.sin(m))
    return [0.,e,e+.658*np.sin(2*D),1.274*np.sin(2*D-m),.658*np.sin(2*D)][kind]
names=["D1","implicit","implicit_diff","implicit_diff_var","implicit_raw_evection","implicit_var","D1_diff","D1_diff_var","D1_raw_evection","D1_var","D1_Indian_amp_proxy","D1_Ptolemy_amp_proxy"]
def run(N,R,U):
    mid=N*(A-(N//100)*.0001);r=(mid+R)%B;st=2188925.56+mid-116.5/360
    rows=[]
    for k in range(-4,64):
        t=-r+k*B/4;u=(mid+U+t)%T;d=.082*(solar(t)+lunar(u))/v(u)
        if not 0<=t+d<A:continue
        target=90*(k%4);x0=t+d
        truth=brentq(lambda z:wrap(phase(z)-target),st+t-2,st+t+2,xtol=1e-9)-st
        def base(x):return (x-t)*360/B-(solar(x)+lunar(mid+U+x))*360/C
        def args(x):return 2*np.pi*(x+r)/B,2*np.pi*(mid+U+x)/T
        def fun(x,i,anchor):return base(x)-anchor+correction(*args(x),i)
        roots=[brentq(lambda x:fun(x,i,0),t-2,t+2,xtol=1e-10) for i in range(5)]
        roots += [brentq(lambda x:fun(x,i,base(x0)),t-2,t+2,xtol=1e-10) for i in [1,2,3,4]]
        def f(x,amp):
            D,m=args(x)
            return base(x)-base(x0)+amp*np.sin(D)*np.cos(D-m)
        roots += [brentq(lambda x:f(x,amp),t-2,t+2,xtol=1e-10) for amp in [2+29/60,2+40/60]]
        pred=[x0]+roots
        rows.append(dict(k=k,t=t,u=u,truth=truth,pred=pred,err=[(z-truth)*1440 for z in pred]))
    return rows
def sumr(rows):
    a=np.array([x["err"] for x in rows]);ph=np.array([x["k"]%4 for x in rows])
    return {"n":len(rows),"counts":[int(sum(ph==i)) for i in range(4)],"phaseMAE":np.round(np.array([np.mean(abs(a[ph==p]),axis=0) for p in range(4)]),6).tolist(),"MAE":np.round(np.mean(abs(a),axis=0),6).tolist(),"RMSE":np.round(np.sqrt(np.mean(a*a,axis=0)),6).tolist()}
if __name__=="__main__":
    sets={str(n):run(n,r,u) for n,r,u in [(0,20.185,13.1904),(19,20.205,13.0205),(313,20.205,13.0205)]}
    print(json.dumps(dict(version=swe.version,names=names,summary={n:sumr(rows) for n,rows in [*sets.items(),("pooled",sum(sets.values(),[]))]},events=sets),ensure_ascii=False,indent=2))
