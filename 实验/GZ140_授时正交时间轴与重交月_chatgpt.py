# GZ140. Source-conditioned Shoushi nodal chronology; not official historical dates.
import math,json
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
from collections import Counter
from decimal import Decimal as D
Y=365.2425; S=29.530593; J=27.212224; T=27.5546; M=13.36875; C=365.2575
epoch=2188925.56-116.5/360
def p(x):return x*(11110000-(325*x+28100)*x)/1e8
def q(g):return .11081575-.0005815*g-.00000975*g*(g-1)
def lunar(u):
    u%=T; h=T/2
    return -p(u/.082) if u<6.888 else -p((h-u)/.082) if u<h else p((u-h)/.082) if u<h+6.888 else p((T-u)/.082)
def v(u):
    u%=T
    return 1.0962+q(u/.082) if u<=6.642 else 1.0962 if u<=7.052 else 1.0962-q(abs(T/2-u)/.082) if u<=20.4193 else 1.0962 if u<=20.8293 else 1.0962+q((T-u)/.082)
def ps(x):return x*(5133200-(31*x+24600)*x)/1e8
def ns(x):return x*(4870600-(27*x+22100)*x)/1e8
def solar(t):
    t%=Y; h=Y/2
    return ps(t) if t<=88.909225 else ns(h-t) if t<h else -ns(t-h) if t<=h+93.712025 else -ps(Y-t)
def moon(t):return swe.calc_ut(epoch+t,swe.MOON,swe.FLG_MOSEPH)[0]
def lat(t):return moon(t)[1]
def roots(a,b):
    xs=np.arange(a-15,b+16,.5); ans=[]
    for l,r in zip(xs,xs[1:]):
        if lat(l)*lat(r)<0:
            t=brentq(lat,l,r,xtol=1e-8)
            ans.append((t,1 if lat(r)>lat(l) else -1,moon(t)[0]))
    return ans
def cir(x):return (x+180)%360-180
def run(N,R,U,E):
    mid=N*(Y-math.floor(N/100)*.0001); r=(mid+R)%S
    start=mid-r; modern=roots(mid,mid+Y)
    def trueS(k):
        t=start+k*S; u=(t+U)%T
        return t+.082*(solar(t-mid)+lunar(u))/v(u)
    events=[]
    for j in range(math.ceil((mid+E)/J),math.ceil((mid+Y+E)/J)):
        t=j*J-E; k=math.floor((t-start)/S); s=start+k*S; dt=t-s
        u=(t+U)%T; corr=.082*lunar(u)/v(u)
        lam=(270+(s-mid+M*dt)*360/C)%360
        tt,d,ll=min(modern,key=lambda x:abs(x[0]-t))
        x=brentq(lambda x:M*x-lunar(t+x+U),-1,1)
        km=k
        while t+corr<trueS(km):km-=1
        while t+corr>=trueS(km+1):km+=1
        events.append(dict(j=j,k=k,t=t,dt=dt,u=u,corr=corr,lam=lam,actual_t=tt,direction=d,actual_lam=ll,raw_min=(t-tt)*1440,corrected_min=(t+corr-tt)*1440,implicit_min=(t+x-tt)*1440,lon_error=cir(lam-ll),corrected_month_index=km,mean_julian_local=swe.revjul(2188925.56+t,swe.JUL_CAL)))
    def metrics(key):
        a=np.array([e[key] for e in events])
        return dict(mae=float(np.mean(abs(a))),bias=float(np.mean(a)),max=float(max(abs(a))))
    cc=Counter(e['k'] for e in events); dc=Counter(e['corrected_month_index'] for e in events)
    return dict(N=N,mid=mid,version=[R,U,E],count=len(events),double={k:n for k,n in cc.items() if n>1},corrected_double={k:n for k,n in dc.items() if n>1},changed=sum(e['k']!=e['corrected_month_index'] for e in events),directions=dict(Counter(e["direction"] for e in events)),raw=metrics("raw_min"),corrected=metrics("corrected_min"),implicit=metrics("implicit_min"),longitude=metrics("lon_error"),events=events)
if __name__=="__main__":
    s,j,m,c=map(D,["29.530593","27.212224","13.36875","365.2575"])
    print(json.dumps({"normal_step_old":str(s-m*(s-j)),"double_step_old":str(m*j-c),"windows":[run(N,*z) for N in (0,19,313) for z in [(20.185,13.1904,26.018786),(20.205,13.0205,26.0388)]]},ensure_ascii=False,indent=2))
