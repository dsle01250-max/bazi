# GZ132: executed core, consolidated replay. Conditional yellow longitude, NOT full historical white-road calculation.
import numpy as np, swisseph as swe, json
from scipy.optimize import brentq
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name("GZ131_定朔真实合朔外验_chatgpt.py")))
A,B,T=g["A"],g["B"],g["T"]
solar,lunar,v,p=g["solar"],g["lunar"],g["v"],g["p"]
C=365.2575; M=13.36875
W=np.array([12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75])
origin=(270-(W[:6].sum()+9.221738727895513)*360/C)%360
def wrap(x):return (x+180)%360-180
def stats(x):
    x=np.asarray(x)
    return dict(bias=float(x.mean()),mae=float(abs(x).mean()),rmse=float(np.sqrt(np.mean(x*x))),max=float(abs(x).max()))
def solar_abs(t):return (270+(t%A+solar(t))*360/C)%360
def correction(x):
    u=np.asarray(x)%T*336/T;z=u%168
    return np.where(u<168,1,-1)*p(np.minimum(z,168-z))
def model(N,R,U,den):
    mid=N*(A-(N//100)*.0001);r=(mid+R)%B;k=np.arange(-4,64)
    t=-r+k*B/4;u=(mid+U+t)%T
    d=np.array([.082*(solar(a)+lunar(b))/(v(b)-den) for a,b in zip(t,u)])
    at=t+d
    al=np.rad2deg(np.unwrap(np.deg2rad([(solar_abs(x)+90*(i%4))%360 for x,i in zip(at,k)])))
    st=2188925.56+mid-116.5/360
    grid=np.arange(365,dtype=float)+.5
    true=np.array([swe.calc_ut(st+x,swe.MOON,swe.FLG_MOSEPH)[0][0] for x in grid])
    sun=np.array([swe.calc_ut(st+x,swe.SUN,swe.FLG_MOSEPH)[0][0] for x in grid])
    ca=correction(mid+U+at)*360/C;cg=correction(mid+U+grid)*360/C;motion=M*360/C
    out={}
    for name,mask in [('quarter',np.ones(len(k),bool)),('newmoon',k%4==0)]:
        aa=at[mask];ll=al[mask];cc=ca[mask]
        i=np.searchsorted(aa,grid,side='right')-1;f=(grid-aa[i])/(aa[i+1]-aa[i])
        drift=ll[i+1]-ll[i]-motion*(aa[i+1]-aa[i])-(cc[i+1]-cc[i])
        reset=ll[i]+motion*(grid-aa[i])+cg-cc[i]
        bridged=reset+f*drift
        linear=ll[i]+f*(ll[i+1]-ll[i])
        out[name]=dict(reset=stats(wrap(reset-true)),bridged=stats(wrap(bridged-true)),linear=stats(wrap(linear-true)),drift=stats(drift),max_rate_adjust=float(np.max(abs(drift/(aa[i+1]-aa[i])))))
        if name=="quarter":pred=bridged
    i=np.searchsorted(at,0)-1
    out["free"]=stats(wrap(al[i]+motion*(grid-at[i])+cg-ca[i]-true))
    out["solar"]=stats(wrap(np.array([solar_abs(x) for x in grid])-sun))
    sel=(at>=0)&(at<A)
    actual_at=np.array([swe.calc_ut(st+x,swe.MOON,swe.FLG_MOSEPH)[0][0] for x in at[sel]])
    out["anchors"]=stats(wrap(al[sel]-actual_at));out["n_anchor"]=int(sum(sel))
    out["anchor_rows"]=[[int(i),float(t),float(dd),float(a),float(m%360),float(tr)] for i,t,dd,a,m,tr in zip(k[sel],t[sel],d[sel],at[sel],al[sel],actual_at)]
    def host(z):return np.searchsorted(np.cumsum(W)*360/C,(z-origin)%360,side='right')
    J=np.floor(2188925.56+mid+grid+.5).astype(int)
    phases=k[sel]%4
    truth=np.array([brentq(lambda z:wrap(g["phase"](z)-90*(i%4)),st+x-2,st+x+2,xtol=1e-9) for x,i in zip(t[sel],k[sel])])
    errors=(st+at[sel]-truth)*1440
    out["extra"]=dict(phase_time=[stats(errors[phases==i]) for i in range(4)],same_host=int(np.sum(host(pred)==host(true))),same_continuous=int(np.sum((J+11)%28==host(true))),same_pred_continuous=int(np.sum((J+11)%28==host(pred))))
    return out
if __name__=="__main__":
    result={}
    for N in (0,19,313):
        for label,R,U in [('initial',20.185,13.1904),('revised',20.205,13.0205)]:
            for den in (0,.082):
                result[f"{N}_{label}_{den}"]=model(N,R,U,den)
    print(json.dumps(result,ensure_ascii=False,indent=2))
