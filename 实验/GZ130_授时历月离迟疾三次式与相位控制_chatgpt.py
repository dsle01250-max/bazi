# GZ130 actual V8/Python core consolidated for replay, entry not separately run.
import json
from pathlib import Path
import numpy as np
import swisseph as swe
raw=json.loads(Path(__file__).with_name("GZ130_授时历迟疾原表及实跑证据_chatgpt.json").read_text(encoding="utf8"))
T,M,C,S=[raw[k] for k in ("T","M","C","S")]
v,a,e,l=[np.array(raw[k]) for k in ("V","A","E","L")]
def p(x):return x*(11110000-28100*x-325*x*x)/1e8
def signed(x,mode):
    x=np.asarray(x)%T
    sign=np.where(x<T/2,1,-1)
    if mode=="table":u=x*12.2%168
    elif mode=="literal":u=np.where(x<T/2,x,x-T/2)*12.2
    elif mode=="normalized":u=x*336/T%168
    else:raise ValueError(mode)
    return sign*p(np.minimum(u,168-u))
def rms(x):return float(np.sqrt(np.mean(np.asarray(x)**2)))
def wrap(x):return (x+180)%360-180
def moon(t):return swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][0]
def stats(x):return [float(np.mean(abs(x))),rms(x),float(np.max(abs(x)))]
if __name__=="__main__":
    print("Swiss",swe.version,"turn difference",S-T)
    assert np.array_equal(np.rint(np.diff(a)*10000).astype(int),np.rint(v[:-1]*10000).astype(int))
    print("A-M*n-E",rms(a-M*np.arange(28)-e),"tail residual",a[-1]+v[-1]*(T-27)-T*M)
    for mode in ("table","literal","normalized"):
        r=signed(np.arange(28),mode)-e
        print(mode,"RMSE",rms(r),"max",max(abs(r)))
    print("phase after12",[(13.1904+12*x)%T for x in [1.975993,.975993]])
    t0=2188925.56-8/24
    for n in [0,313]:
        mid=n*(365.2425-(n//100)*.0001)
        d=np.arange(366,dtype=float)
        truth=np.array([moon(t) for t in t0+mid+d])
        base=M*d*360/C
        print("year offset",n,"mean",stats(wrap(truth-truth[0]-base)))
        for turn in [13.1904,13.0205]:
            for mode in ["table","literal","normalized"]:
                corr=(signed(mid+d+turn,mode)-signed(mid+turn,mode))*360/C
                print(turn,mode,stats(wrap(truth-truth[0]-base-corr)))
    x=T*np.arange(275546)/275546
    for k in [28,420]:
        z=wrap((M*k+signed(x+k,"normalized")-signed(x,"normalized"))*360/C)
        print("lag",k,min(z),max(z),np.mean(z))
