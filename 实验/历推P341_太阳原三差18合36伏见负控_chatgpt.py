# P341 core actually executed in Python; saved script not independently rerun.
import numpy as np
import swisseph as s
from scipy.optimize import brentq
Y=365.2425; C=365.2575; H=Y/2; a=88.90925; b=H-a
def es(t):
    t=t%Y; half=t<H; u=t if half else t-H
    winter=(half and u<=a) or (not half and u>b)
    z=u if u<=(a if half else b) else H-u
    v=z*(5133200-24600*z-31*z*z)/1e8 if winter else z*(4870600-22100*z-27*z*z)/1e8
    return v if half else -v
def E(q):
    u=q%C; z=min(u%(C/2),C/2-u%(C/2))
    return (1 if u<C/2 else -1)*z*(10897000-25912*z-236*z*z)/1e8
print(s.version,a,b,es(a),es(a+1e-8))
rr=[]
for k in range(20,40):
    D=k*Y; t=398.88-(D+117.9726)%398.88
    if t>=Y: continue
    q=(D+1899.9481+t)%4331.2964865/11.8582; tg=t+E(q)
    j0=2188925.56+D-116.4/360
    jm=np.floor(2188925.56+D+tg-.5)+.5-116.4/360
    phase=jm-j0; solar=es(phase); v=1+es(phase+1)-es(phase)
    td=tg-solar/(v-.23)
    sun=s.calc_ut(jm,s.SUN,s.FLG_MOSEPH|s.FLG_SPEED)[0]
    mean=(270+phase*360/C)%360
    em=((sun[0]-mean+180)%360-180)*C/360
    tm=tg-em/(sun[3]*C/360-.23)
    def f(j):
        return np.sin(np.deg2rad(s.calc_ut(j,s.JUPITER,s.FLG_MOSEPH)[0][0]-s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]))
    root=brentq(f,j0+t-25,j0+t+25)-j0
    rr.append([k+1281,t,tg,td,tm,root,solar,v])
r=np.array(rr); print(r)
assert len(r)==18
for i in range(1,5):
    err=r[:,i]-r[:,5]
    print(i,len(err),np.mean(abs(err)),max(abs(err)),np.mean(err),sum(err>0))
def fold(t):
    u=t%Y
    return min(u,Y-u)
vis=[]
for year,t,tg,td,tm,root,solar,v in r:
    D=(year-1281)*Y; j0=2188925.56+D-116.4/360
    q=(D+1899.9481+t)%4331.2964865/11.8582
    for sign in [-1,1]:
        u=t+sign*16.86+E(q+sign*2.93)
        phase=(u+sign*91.3106)%Y
        delta=fold(phase)**2/7500*(13/15)/.77
        pred=u+sign*delta
        def g(x):
            j=j0+x
            p=s.calc_ut(j,s.JUPITER,s.FLG_MOSEPH)[0][0]
            sol=s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]
            return (p-sol+180)%360-180+sign*13*360/C
        true=brentq(g,root+sign*45,root) if sign<0 else brentq(g,root,root+45)
        vis.append([year,sign,u,pred,true,delta])
v=np.array(vis); assert len(v)==36
for sign in [-1,1,0]:
    x=v if sign==0 else v[v[:,1]==sign]
    print(sign,len(x),[(np.mean(abs(x[:,i]-x[:,4])),np.max(abs(x[:,i]-x[:,4])),np.mean(x[:,i]-x[:,4])) for i in [2,3]],np.min(x[:,5]),np.max(x[:,5]))
w={9:(44183601,4657399,1046573),10:(48841000,4606339,1046063),20:(92576000,4085509,1040855),25:(122470625,3818119,1038181),32:(128056192,3435961,1034359),40:(163984000,2988049,1029880)}
su={10:(46469000,4397563,956025),20:(88356000,3930453,960696),30:(125499000,3447143,965529),40:(157736000,2947633,970524),50:(184905000,2431923,975681),60:(206844000,1900013,981000)}
def fraw(n,winter):
    return n*(5133200-24600*n-31*n*n) if winter else n*(4870600-22100*n-27*n*n)
for winter,table in [(True,w),(False,su)]:
    for n,(acc,inc,rate) in table.items():
        a0=fraw(n,winter); d=fraw(n+1,winter)-a0
        print(winter,n,a0-acc,d-inc,(1+(1 if winter else -1)*d/1e8)*1e6-rate)
