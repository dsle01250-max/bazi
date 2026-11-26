# P481L8F2ba — executed Python notebook core; assembled CLI not independently run.
from fractions import Fraction as F
import math,json
import numpy as np
import swisseph as swe
U=8400; S=40000; Y=3068055*S; P=248057*S; J=2285826512*4; A=23145819*400; N=7070138; DAY=U*S
off=2021279-N*Y//DAY
K=[0]
for r in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]: K.append(K[-1]+Y//24-r*100*S)
Csol=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):return abs(a)//abs(b)*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=0
    while i<len(tab)-2 and x>=tab[i+1][0]: i+=1
    l,a=tab[i];h,b=tab[i+1]
    return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*A//2
    for i,v in enumerate(ar): mt.append((h+i*DAY,v*S*(-1 if side else 1)))
    mt.append((h+A//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(A,0)]);solar=list(zip(K,[x*S for x in Csol]))
L=[(27,40),(27,29),(26,74),(26,10),(25,9),(23,74),(22,42),(21,10),(19,75),(18,74),(18,10),(17,55),(17,44),(17,55),(18,10),(18,74),(19,75),(21,10),(22,42),(23,74),(25,9),(26,10),(26,74),(27,29)]
Hday=np.array([47.5-a-b/84 for a,b in L]+[47.5-L[0][0]-L[0][1]/84])
lon=113+8/60+44/3600;lat=34+23/60+52/3600
swe.set_topo(lon,lat,0)
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
def mag(z):
    if z<0 or z>8700:return F(0)
    return F(z,176) if z<=2640 else 15-F(z-2640,404)
assert [mag(F(x)) for x in [0,880,1760,2640,4660,6680,8700]]==[0,5,10,15,10,5,0]
for x in range(-1000,10001):assert 0<=mag(F(x))<=15
def ev(w):
    for k in range((N+71*w)*Y//P,(N+71*(w+1))*Y//P):
        t=k*P;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J;p=z%(J//2);after=p<=J//4;d=F(p if after else J//2-p,S)
        yield dt,z,d,after
def qf(dt):
    ss=dt%Y; x=100*(dt%DAY)/DAY-50
    h=np.interp(ss,K,Hday);g=np.interp(ss,[K[i] for i in [0,6,12,18,24]],[-2350,0,2350,0,-2350])
    c=np.interp(ss,[K[i] for i in [0,3,9,12,15,21,24]],[0,94.5,94.5,0,-94.5,-94.5,0])
    return x,h,g*(1-abs(x)/h),c*x
def wrapped(a):return (a+180)%360-180
def positions(t,topo=False):
    flags=swe.FLG_MOSEPH | (swe.FLG_TOPOCTR if topo else 0)
    m=swe.calc_ut(t,swe.MOON,flags)[0];s=swe.calc_ut(t,swe.SUN,flags)[0]
    return wrapped(m[0]-s[0]),m[1]-s[1]
def geom(t):
    g=positions(t);p=positions(t,True)
    sun=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[0]
    alt=swe.azalt(t,swe.EQU2HOR,(lon,lat,0),0,0,sun[:3])[1]
    return wrapped(p[0]-g[0]),p[1]-g[1],alt
def bs(d):return np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(np.radians(np.asarray(d)*360*S/J))))
H=F("9737.1744"); pre=F(J,2*S)-(12*8400+4554+F(1512,10000));pre_tang=F(J,2*S)-(12*8400+3754+F(1744,10000))
baseline=-math.degrees(math.asin(6378.137/384400)-math.asin(6378.137/149597870.7))*math.sin(math.radians(lat))*math.cos(math.radians(23.44))


# F2bb: isolated winter, pre-limit and visible-interval controls.
# Notebook core executed; this assembled entry not independently executed.
from bisect import bisect_right
import json
def winter(ss,variant):
    a=[51,34,17]+[0]*19+[17,34,51]
    if variant=="linear":return np.interp(ss,K,a)
    return a[bisect_right(K,ss)-1]
preA=F(J,2*S)-(12*8400+3754+F(1512,10000))
preB=F(J,2*S)-(12*8400+4554+F(1512,10000))
assert preA==F("9737.1744") and preB==F("8937.1744")
def catalog(w):
    es=list(ev(w));ut=np.array([e[0]/DAY+off-.5-lon/360 for e in es])
    t=ut[0]-3;end=ut[-1]+3;cats=[]
    while True:
        flag,ts,attr=swe.sol_eclipse_when_loc(float(t),(lon,lat,0),swe.FLG_MOSEPH)
        t=ts[0]
        if t>end:break
        cats.append((flag,ts,attr));t+=2
    ids=[int(np.argmin(abs(ut-e[1][0]))) for e in cats]
    assert len(set(ids))==len(ids)
    return es,ut,cats,ids
def magg(z):return np.clip(np.where(z<=2640,z/2640,(8700-z)/6060),0,1)
def evaluate(data,sgn=0,variant="step",tang=False,shift=True,horizon=False):
    es,ut,cats,ids=data
    truth=np.zeros(len(es),bool);obs=np.zeros(len(es));truth[ids]=True
    for i,(flag,ts,at) in zip(ids,cats):obs[i]=np.clip(at[0],0,1)
    scores=[];crossings=0;cases=[]
    for dt,z,d,after in es:
        x,h,g,c=qf(dt);r=dt%DAY/S-4200
        sh=147/h*(r if r<=0 else 2*r)/84 if shift else 0
        t=dt+int(round(sh*S))
        x,h,g,c=qf(t)
        a=winter(t%Y,variant)*max(x,0)*sgn
        sg=float(d)*(1 if z>=J//2 else -1)
        corrected=sg+g+c+a
        gate=z>=J//2 and d<=(preA if after or tang else preB)
        m=float(magg(corrected)) if gate else 0
        dur=9*m
        day=abs(x)<=h
        if horizon:
            dist=max(abs(x)-h,0)
            pred=m*max(0,1-dist/dur) if dur>0 else 0
        else:pred=m if day else 0
        if m>0 and not day and pred>0:crossings+=1
        scores.append(pred);cases.append((x,h,m,a))
    p=np.array(scores);flag=p>0
    return [int(sum(flag&truth)),int(sum(flag&~truth)),int(sum(~flag&truth)),round(float(np.mean(abs(p[truth]-obs[truth]))),8),crossings],p,cases
data=[catalog(w) for w in [-1,0,1]]
assert [(len(e),len(c),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in c)) for e,u,c,i in data]==[(878,27,21),(878,26,21),(878,31,21)]
branches=[('none',{}),('Tang_step',{'sgn':-1}),('Korea_step',{'sgn':1}),('Tang_linear',{'sgn':-1,'variant':'linear'}),('Tang_pre',{'sgn':-1,'tang':True}),('pre_only',{'tang':True}),('horizon_only',{'horizon':True}),('Tang_pre_horizon',{'sgn':-1,'tang':True,'horizon':True})]
print(json.dumps({name:[evaluate(d,**args)[0] for d in data] for name,args in branches},indent=2))
for w,d in zip([-1,0,1],data):
    _,p0,_=evaluate(d,sgn=-1,tang=True)
    _,p1,cases=evaluate(d,sgn=-1,tang=True,horizon=True)
    es,ut,cats,ids=d
    print(w,[(swe.revjul(ut[i],swe.JUL_CAL)[:3],i in ids,round(float(p1[i]),3),round(float(cases[i][0]),3),round(float(cases[i][1]),3)) for i in np.where((p1>0)&(p0==0))[0]])
