# P332 physical phase test and conditional prior-node longitude
import numpy as np, math, swisseph as swe
from scipy.optimize import brentq
F=720000;Y=262976040;M=21262028;L=19839309;A=72698457*Y;P=A-A%M
J0=2072048;origin=J0-A//F;base=origin+P//F+P%F/F
JJ=1959279756;C=JJ/72000000;Cdeg=365.25;rate=254/19
start=swe.julday(957,1,1,0,swe.JUL_CAL);end=swe.julday(963,1,1,0,swe.JUL_CAL)
def local(t):return t+.5+114.3/360
def ph(t):return ((P*100%JJ)/72000000+local(t)-base)%C
def moon(t):return swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
def circ(x,t,p=C):return (x-t+p/2)%p-p/2
roots=[]
for t in np.arange(start,end,.5):
    a,b=moon(t)[1],moon(t+.5)[1]
    if a*b<0:
        z=brentq(lambda x:moon(x)[1],t,t+.5,xtol=1e-9)
        if z<end:roots.append((1 if a<0 else -1,z,ph(z),moon(z)[0]))
assert len(roots)==161
for typ in [1,-1]:
    r=[x for x in roots if x[0]==typ]
    print(typ,len(r),[(target,np.mean([abs(circ(x[2],target)) for x in r]),max(abs(circ(x[2],target)) for x in r)) for target in [0,C/2]])
tp=[0,1319,2469,3447,4246,4863,5294,5480,5195,4724,4074,3234,2217,1032,-293,-1577,-2687,-3628,-4385,-4963,-5349,-5429,-5105,-4589,-3892,-3013,-1960,-737]
Lc=371986.97/13500;Lq=L/F;Yq=Y/F
tn=sorted(list(enumerate(tp))+[(6+11996.75/13500,5507),(13+10493.5/13500,0),(20+8990.25/13500,-5509),(Lc,0)])
sn=[0,782,1395,1857,2185,2385,2452,2385,2185,1857,1395,782,0]
def corr(p):
    u=(p-A)%Y*24/Y
    s=(1 if u<12 else -1)*np.interp(u%12,range(13),sn)/13500
    l=((p%L)/F+s)%Lq
    m=np.interp(((l+Lq/2)%Lq)*Lc/Lq,*zip(*tn))/13500
    return s,m
def beta(c):
    h=c%(C/2);x=h*72
    return (-1 if c<C/2 else 1)*x*(980-x)/(556*72)*360/Cdeg
rows=[]
for k in range(-65,28):
    for typ in [0,180]:
        p=P+k*M+(M//2 if typ else 0)
        t=origin+p//F+(p%F)/F-.5-114.3/360
        def fn(t):return (moon(t)[0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]-typ+180)%360-180
        if not start-2<t<end+2:continue
        z=brentq(fn,t-1,t+1)
        if not start<=z<end:continue
        s,m=corr(p);g=(p*100%JJ)/72000000
        variants=[g,(g+s+m)%C,(g+s+m*72/963)%C]
        obs=moon(z)
        prev=[r for r in roots if r[0]==-1 and r[1]<=z]
        if not prev:continue
        actual=prev[-1][3]
        pred=[(obs[0]-v*rate*360/Cdeg)%360 for v in variants]
        rows.append((k,typ,obs[1],variants,[beta(v) for v in variants],[circ(x,actual,360) for x in pred],z,actual))
assert len(rows)==148
for i in range(3):
    er=np.array([r[4][i]-r[2] for r in rows]);ne=np.array([r[5][i] for r in rows])
    print(i,np.abs(er).mean(),np.abs(er).max(),sum(np.sign(r[4][i])==np.sign(r[2]) for r in rows),np.abs(ne).mean(),np.abs(ne).max())
print("period",C,C/2,M/F-C,"arc",C*rate,"gap",Cdeg-C*rate)
print("max beta",980**2/(4*556*72),"half seam",980-72*C/2)
print("node drift",360*(1/C-1/(1/(1/(M/F)+1/Yq)))*Yq)
