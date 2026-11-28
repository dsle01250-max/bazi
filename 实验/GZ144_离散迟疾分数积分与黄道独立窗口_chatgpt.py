# GZ144 conditional yellow-longitude test; no modern lunar input in historical model.
import math,json
import numpy as np
import swisseph as swe
Y,S,T,C=365.2425,29.530593,27.5546,365.2575
Q=C/4; M=13.36875; scale=360/C
V=np.array([14.6764,14.5573,14.4029,14.213,13.9877,13.7271,13.4446,13.2353,12.9475,12.6948,12.4777,12.296,12.1496,12.0462,12.0852,12.2122,12.3752,12.573,12.8063,13.0753,13.3377,13.5712,13.8511,14.0955,14.3046,14.4782,14.6163,14.7154])
def p(x):return x*(11110000-(325*x+28100)*x)/1e8
def q(g):return .11081575-.0005815*g-.00000975*g*(g-1)
def lunar(u):
    u%=T; h=T/2
    return -p(u/.082) if u<6.888 else -p((h-u)/.082) if u<h else p((u-h)/.082) if u<h+6.888 else p((T-u)/.082)
def v(u):
    u%=T
    return 1.0962+q(u/.082) if u<=6.642 else 1.0962 if u<=7.052 else 1.0962-q(abs(T/2-u)/.082) if u<=20.4193 else 1.0962 if u<=20.8293 else 1.0962+q((T-u)/.082)
def solar(t):
    t%=Y;h=Y/2
    ps=lambda x:x*(5133200-(31*x+24600)*x)/1e8
    ns=lambda x:x*(4870600-(27*x+22100)*x)/1e8
    return ps(t) if t<=88.909225 else ns(h-t) if t<h else -ns(t-h) if t<=h+93.712025 else -ps(Y-t)
def day(t):return math.floor(t+.06)-.06
def idx(t):return math.floor(t%T)
def frac(d,mid,dusk):
    e=math.radians(23.9*scale)
    decl=math.degrees(math.asin(-math.sin(e)*math.cos(math.radians((d-mid+solar(d-mid))*scale))))
    dawn=.225-.059204*decl/(23.9*scale)
    return 1-dawn if dusk else dawn
cum=np.r_[0,np.cumsum(V[:27])]
arc=cum[-1]+V[27]*(T-27)
def primitive(u):
    k=math.floor(u/T); a=u-k*T;i=min(27,math.floor(a))
    return k*arc+cum[i]+V[i]*(a-i)
def wrap(x):return (x+180)%360-180
def run(N,R,U):
    mid=N*(Y-math.floor(N/100)*.0001); start=mid-(mid+R)%S
    anchors=[]
    for i in range(-8,65):
        t=start+i*S/4;tt=t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)
        anchors.append((i,tt,tt-mid+solar(tt-mid)+i*Q))
    out=[]; anomalies=[]
    for a,b in zip(anchors,anchors[1:]):
        i,t,ya=a;j,tb,yb=b
        if not mid<=t<mid+Y:continue
        dusk=i%4<2;d=day(t);db=day(tb);n=round(db-d)
        if n<2:continue
        ts=[d+l+frac(d+l,mid,dusk) for l in range(n+1)]
        ya=ya+(ts[0]-t)*V[idx(d+U)]
        yb=yb+(ts[-1]-tb)*V[idx(db+U)]
        daily=[idx(x+U) for x in ts[:-1]]
        midnight=[idx(d+l+U) for l in range(n)]
        seq=[(daily[0]+l)%28 for l in range(n)]
        m=(idx(ts[-1]+U)-daily[0])%28
        incs={"twilight_index":V[daily], "midnight_index":V[midnight], "naive_seq":V[seq], "piecewise_integral":np.diff([primitive(x+U) for x in ts]), "continuous_lunar":np.diff([M*x-lunar(x+U) for x in ts]),"linear":np.ones(n)}
        if m!=n and not(m==n+1 and 27 in [(daily[0]+l)%28 for l in range(m)]):
            anomalies.append(dict(i=i,n=n,m=m,daily=daily,midnight=midnight,integral=float(sum(incs["piecewise_integral"])),daily_sum=float(sum(incs["twilight_index"]))))
        for name,inc in incs.items():
            inc=np.array(inc,float)
            if name=="linear":inc=inc*(yb-ya)/n
            else:inc=inc+(yb-ya-inc.sum())/n
            pred=ya+np.cumsum(inc)
            for l,x in enumerate(ts[1:-1]):
                actual=swe.calc_ut(2188925.56-116.5/360+x,swe.MOON,swe.FLG_MOSEPH)[0][0]
                out.append((name,wrap(270+pred[l]*scale-actual)))
    stats={}
    for name in sorted(set(x[0] for x in out)):
        z=np.array([e for m,e in out if m==name])
        stats[name]=dict(n=len(z),mae=float(np.mean(abs(z))),rmse=float(np.sqrt(np.mean(z*z))),max=float(max(abs(z))))
    return dict(N=N,R=R,U=U,stats=stats,anomalies=anomalies)
if __name__=="__main__":
    results=[run(N,R,U) for N in [0,19,313,166,319,95,241] for R,U in [(20.185,13.1904),(20.205,13.0205)]]
    aggregates={}
    for key,subset in [("prior",[0,19,313,166,319]),("new",[95,241]),("all",[0,19,313,166,319,95,241])]:
        group=[r for r in results if r["N"] in subset]
        aggregates[key]={m:{"n":sum(r["stats"][m]["n"] for r in group),"rmse":float(np.sqrt(sum(r["stats"][m]["n"]*r["stats"][m]["rmse"]**2 for r in group)/sum(r["stats"][m]["n"] for r in group))),"mae":sum(r["stats"][m]["n"]*r["stats"][m]["mae"] for r in group)/sum(r["stats"][m]["n"] for r in group),"max":max(r["stats"][m]["max"] for r in group)} for m in group[0]["stats"]}
    print(json.dumps({"windows":results,"aggregates":aggregates},ensure_ascii=False,indent=2))
