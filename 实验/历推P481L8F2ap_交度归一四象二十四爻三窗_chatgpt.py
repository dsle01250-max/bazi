# P481L8F2ap: actual notebook core executed; assembled CLI not independently executed.
import math,json
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
U=8400; S=40000; Y=3068055*S; P=248057*S; J=2285826512*4; A=23145819*400; N=7070138; DAY=U*S
off=2021279-N*Y//DAY
Q=365+(2153+299/300)/8400
K=[0]
for r in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]: K.append(K[-1]+Y//24-r*100*S)
C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):return (abs(a)//abs(b))*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=0
    while i<len(tab)-2 and x>=tab[i+1][0]:i+=1
    l,a=tab[i];h,b=tab[i+1]
    return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*A//2
    for i,v in enumerate(ar):mt.append((h+i*DAY,v*S*(-1 if side else 1)))
    mt.append((h+A//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(A,0)])
solar=list(zip(K,[v*S for v in C]))
rawL=[[27,40],[27,29],[26,74],[26,10],[25,9],[23,74],[22,42],[22,10],[19,75],[18,74],[18,10],[17,55],[17,44],[17,55],[18,10],[18,74],[19,75],[21,10],[22,42],[23,74],[25,9],[26,10],[26,74],[27,29],[27,40]]
Ltab=list(zip(K,[(a*84+b)*S for a,b in rawL]))
R=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234,1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]

def wrap(x): return (x+180)%360-180
def lat(u): return np.degrees(np.arcsin(-np.sin(np.radians(5.145))*np.sin(np.radians(u))))
def oldtracks(window):
    start=(N+71*window)*Y//P; end=(N+71*(window+1))*Y//P
    def rate(t):
        p=t%A;h=int(p>=A//2)
        return R[14*h+min(13,(p-h*(A//2))//DAY)]/84
    def sun(t):
        p=t%Y;i=min(np.searchsorted(K,p,side="right")-1,23)
        return (t//Y-(start*P)//Y)*Q+(i+(p-K[i])/(K[i+1]-K[i]))*Q/24
    anchors=[];events=[]
    for k in range(start,end+1):
        for q in range(1 if k==end else 4):
            t=k*P+q*P//4;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm;j,f=divmod(dt,DAY)
            anchors.append((k,q,t,dt,j,f/DAY))
            if q==0 and k<end: events.append((t,dt,(t+sm+trunc(lm*202,2573))%J,sm,lm))
    j0=anchors[0][4];j1=anchors[-1][4];n=j1-j0
    base=np.array([rate(j*DAY) for j in range(j0,j1+1)]);prefix=np.r_[0,np.cumsum(base)]
    def B(t):
        i=min(math.floor(t),n)
        return prefix[i]+(t-i)*base[i]
    times0=np.array([j-j0+f for _,q,t,dt,j,f in anchors]);qarr=np.array([q for _,q,t,dt,j,f in anchors]);a0=np.array([t%A/A*2*np.pi for _,q,t,dt,j,f in anchors])
    shift=np.where(qarr%2==1,2.548*np.sin(a0)/(360/(P/DAY)),0)
    def trajectory(sh):
        times=times0+sh
        lams=np.array([sun(dt+int(round(d*DAY)))+((k-start)*4+q)*Q/4 for (k,q,t,dt,j,f),d in zip(anchors,sh)])
        Bt=np.array([B(t) for t in times]);ca=np.diff(lams-Bt)/np.diff(times)
        ix=np.clip(np.searchsorted(times,np.arange(n+1),side="right")-1,0,len(ca)-1)
        track=lams[ix]+prefix[:n+1]-Bt[ix]+ca[ix]*(np.arange(n+1)-times[ix])
        return track*360/Q+270,times,lams*360/Q+270
    orig,ta,la=trajectory(np.zeros(len(anchors)));fixed,tb,lb=trajectory(shift)
    days=np.arange(n+1);absday=j0*DAY+days.astype(np.int64)*DAY
    meanmoon=270+360*((absday%Y)/Y+(absday%P)/P);umean=(absday%J)/J*360
    a=(absday%A)/A*2*np.pi;d=(absday%P)/P*2*np.pi;c=-2.548*np.cos(a-d)*np.sin(d)
    lon=113+8/60+44/3600;ut=days+j0+off-.5-lon/360
    return ut,meanmoon,umean,orig,fixed,orig+c

from fractions import Fraction as F
Qexact=365+F(2153*300+299,8400*300)
Q=float(Qexact)
C=363+F(66,84)
small=C/2-90
vn=float(360*(F(DAY,Y)+F(DAY,P)-F(DAY,J)))
def mapf(x,s):
    h=x//(C/2);y=x-h*(C/2)
    return h*180+(90*y/s if y<s else 90+90*(y-s)/(C/2-s))
checks=[]
for s in [small,F(90),C/4]:
    b=[]
    for h in range(2):
        for start,width in [(h*C/2,s),(h*C/2+s,C/2-s)]:
            b.extend(start+width*F(i,6) for i in range(6))
    b.append(C);eps=F(1,10**9)
    assert all(mapf(x,s)==15*i for i,x in enumerate(b))
    assert all(mapf(x-eps,s)<mapf(x,s)<mapf(x+eps,s) for x in b)
    checks.append(dict(s=str(s),boundaries=len(b),widths=sorted(set(str(b[i+1]-b[i]) for i in range(24)))))
def lat_sin(u):
    return np.degrees(np.arcsin(-np.sin(np.radians(5.145))*np.sin(np.radians(u))))
def tablat(u,amp=5.145):
    p=(u%360)/360
    x=np.minimum(p%.5,.5-p%.5)*24
    i=np.minimum(x.astype(int),5);f=x-i
    cum=np.array([0,187,358,505,620,695,722])
    bnd=np.array([193,181,161,133,97,53,1])
    v=cum[i]+bnd[i]*f+(bnd[i+1]-bnd[i])*f*f/2
    return np.where(p>.5,1,-1)*v/722*amp
def unequal_arc(x,reverse=False):
    z=x%float(C);h=np.floor(z/(float(C)/2));y=z-h*float(C)/2
    s=90 if reverse else float(small)
    return 180*h+np.where(y<s,90*y/s,90+90*(y-s)/(float(C)/2-s))
def test(w):
    ut,mm,u,o,f,direct=oldtracks(w);n=len(ut)
    obs=np.array([swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][:2] for t in ut])
    rel=np.unwrap(np.radians(u+wrap(f-mm)))*180/np.pi
    days=np.arange(n,dtype=float)
    levels=np.arange(np.ceil(rel[0]/360),np.floor(rel[-1]/360)+1)*360
    ts=np.interp(levels,rel,days);ls=np.interp(ts,days,f)
    ids=np.searchsorted(ts,days,side='right')-1
    mask=(ids>=0)&(ids<len(ts)-1);ids=ids[mask];d=days[mask]-ts[ids]
    arc=(f[mask]-ls[ids])*float(Q)/360
    ref=rel[mask]%360;explicit=arc*360/float(Q)-vn*d
    modes={'explicit':explicit,'uniform_C':arc*360/float(C),'small_first':unequal_arc(arc),'large_first':unequal_arc(arc,True),'raw_degree':arc*360/float(Q),'reverse_node':arc*360/float(Q)+vn*d,'double_node':arc*360/float(C)-vn*d}
    result={}
    for name,val in modes.items():
        pe=wrap(val-ref);si=lat_sin(val)-obs[mask,1];ta=tablat(val)-obs[mask,1]
        result[name]=[float(np.mean(abs(pe))),float(np.max(abs(pe))),float(np.mean(abs(si))),float(np.mean(abs(ta)))]
    base=float(np.mean(abs(lat_sin(rel[1:-1])-obs[1:-1,1])))
    return dict(w=w,n=int(mask.sum()),cycles=len(ts)-1,base=base,metrics=result,overshoot=int(np.sum(arc>=float(C))),max_arc=float(arc.max()))
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
results=[test(w) for w in [-1,0,1]]
assert all(r["n"]==25906 and r["cycles"]==952 for r in results)
assert abs(results[1]["metrics"]["uniform_C"][0]-.020084404967509295)<1e-7
print(json.dumps(dict(checks=checks,results=results),indent=2))
