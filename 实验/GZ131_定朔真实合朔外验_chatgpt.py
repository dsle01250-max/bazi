# GZ131 actual Python core (2026-11-28). Swiss Moshier, scipy Brent.
import numpy as np, swisseph as swe
from scipy.optimize import brentq
A=365.2425;B=29.530593;T=27.5546
def solar(t):
    t=t%A;h=A/2
    if t<=88.909225: x=t;sg=1;c,b,a=5133200,24600,31
    elif t<h: x=h-t;sg=1;c,b,a=4870600,22100,27
    elif t<=h+93.712025: x=t-h;sg=-1;c,b,a=4870600,22100,27
    else:x=A-t;sg=-1;c,b,a=5133200,24600,31
    return sg*x*(c-(a*x+b)*x)/1e8
def p(x):return x*(11110000-(325*x+28100)*x)/1e8
def lunar(u):
    u=u%T;h=T/2
    if u<6.888:return -p(u/.082)
    if u<h:return -p((h-u)/.082)
    if u<h+6.888:return p((u-h)/.082)
    return p((T-u)/.082)
def q(g):return .11081575-.0005815*g-.00000975*g*(g-1)
def v(u):
    u=u%T
    if u<=6.642:return 1.0962+q(u/.082)
    if u<=7.052:return 1.0962
    if u<=20.4193:return 1.0962-q(abs(T/2-u)/.082)
    if u<=20.8293:return 1.0962
    return 1.0962+q((T-u)/.082)
def row(N,k,R,U):
    mid=N*(A-(N//100)*.0001);r=(mid+R)%B;t=-r+k*B;u=(mid+U+t)%T
    g=(mid+55.06+t)%60;s=solar(t);m=lunar(u);w=v(u);d1=.082*(s+m)/w;d2=.082*(s+m)/(w-.082)
    return g,d1,d2,2188925.56+mid+t
def phase(t):
    return (swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]+180)%360-180
def calc(N,n,R,U,offset):
    rows=np.array([row(N,k,R,U) for k in range(n)])
    base=rows[:,3]-offset/24
    truth=np.array([brentq(phase,t-2,t+2,xtol=1e-9) for t in base])
    es=np.array([(base-truth)*1440,(base+rows[:,1]-truth)*1440,(base+rows[:,2]-truth)*1440])
    stats=[[float(np.mean(x)),float(np.mean(abs(x))),float(np.sqrt(np.mean(x*x))),float(np.max(abs(x)))] for x in es]
    return stats,[int(np.sum(np.floor(base+offset/24+cor+.5)==np.floor(truth+offset/24+.5))) for cor in [0,rows[:,1],rows[:,2]]]
if __name__=="__main__":
    print(swe.version)
    for N,n in [(0,14),(19,28)]:
        for R,U in [(20.185,13.1904),(20.205,13.0205)]:
            print(N,R,U,calc(N,n,R,U,116.5/15))
