# P481L8F2am: Python notebook core actually executed, assembled CLI not separately run.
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
start=N*Y//P;end=(N+71)*Y//P
def rate(t):
    p=t%A;h=int(p>=A//2)
    return R[14*h+min(13,(p-h*(A//2))//DAY)]/84
def sun(t):
    p=t%Y;i=min(np.searchsorted(K,p,side="right")-1,23)
    return (t//Y-(start*P)//Y)*Q+(i+(p-K[i])/(K[i+1]-K[i]))*Q/24
anchors=[]
for k in range(start,end+1):
    for q in range(1 if k==end else 4):
        t=k*P+q*P//4;dt=t+lerp(solar,t%Y)+lerp(mt,t%A)
        j,f=divmod(dt,DAY)
        anchors.append((k,q,t,dt,j,f/DAY))
j0=anchors[0][4];j1=anchors[-1][4];n=j1-j0
base=np.array([rate(j*DAY) for j in range(j0,j1+1)])
prefix=np.r_[0,np.cumsum(base)]
def B(t):
    i=min(math.floor(t),n)
    return prefix[i]+(t-i)*base[i]
times0=np.array([j-j0+f for _,q,t,dt,j,f in anchors])
qarr=np.array([q for _,q,t,dt,j,f in anchors])
a0=np.array([t%A/A*2*np.pi for _,q,t,dt,j,f in anchors])
vmean=360/(P/DAY)
shift=np.where(qarr%2==1,2.548*np.sin(a0)/vmean,0)
def trajectory(sh):
    times=times0+sh
    lams=np.array([sun(dt+int(round(d*DAY)))+((k-start)*4+q)*Q/4 for (k,q,t,dt,j,f),d in zip(anchors,sh)])
    Bt=np.array([B(t) for t in times])
    ca=np.diff(lams-Bt)/np.diff(times)
    ix=np.clip(np.searchsorted(times,np.arange(n+1),side="right")-1,0,len(ca)-1)
    track=lams[ix]+prefix[:n+1]-Bt[ix]+ca[ix]*(np.arange(n+1)-times[ix])
    return track*360/Q+270,times,lams*360/Q+270
orig,ta,la=trajectory(np.zeros(len(anchors)))
fixed,tb,lb=trajectory(shift)
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
lon=113+8/60+44/3600
night_ut=np.arange(j0,j1+1)+off-.5-lon/360
modern=np.array([swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][0] for t in night_ut])
def wrap(x):return (x+180)%360-180
def metrics(pred):
    er=wrap(pred[1:-1]-modern[1:-1]); dr=wrap(np.diff(pred)-wrap(np.diff(modern)))
    return dict(pos=float(np.mean(abs(er))),daily=float(np.mean(abs(dr))),bias=float(np.mean(er)),max=float(np.max(abs(er))),minDaily=float(np.min(np.diff(pred))))
def phases(t):
    u=np.array([int(round(float(v)*DAY)) for v in np.atleast_1d(t)],dtype=np.int64)
    a=((j0*DAY%A+u)%A)/A*2*np.pi
    d=((j0*DAY%P+u)%P)/P*2*np.pi
    return a,d
def correction(t,mode):
    a,d=phases(t)
    if mode=="modern":return -2.548*np.cos(a-d)*np.sin(d)
    if mode=="india":return -(2+29/60)*np.cos(a-d)*np.sin(d)
    e=10+19/60;R=60-e;r=5.25;c=2*d
    rho=np.sqrt(R*R-(e*np.sin(c))**2)+e*np.cos(c)
    b=a+np.arctan2(e*np.sin(c),rho+e*np.cos(c))
    E=lambda x,z:np.degrees(np.arctan2(r*np.sin(x),z+r*np.cos(x)))
    return -(E(b,rho)-E(a,60))
days=np.arange(n+1)
out={"original":metrics(orig),"quarter_anchor":metrics(fixed)}
anchor_checks={}
for mode in ["modern","india","ptolemy"]:
    c=correction(days,mode)
    ca=correction(tb,mode)
    ix=np.clip(np.searchsorted(tb,days,side="right")-1,0,len(tb)-2)
    interp=ca[ix]+(ca[ix+1]-ca[ix])*(days-tb[ix])/(tb[ix+1]-tb[ix])
    out[mode+"_direct"]=metrics(orig+c)
    out[mode+"_double"]=metrics(fixed+c)
    out[mode+"_dedup"]=metrics(fixed+c-interp)
    anchor_checks[mode]={"correction_abs_max":float(np.max(abs(c))),"anchor_abs_max":float(np.max(abs(ca))),"dedup_anchor_max":float(np.max(abs(ca-np.interp(tb,tb,ca))))}
def make_eval(sh):
    ts=times0+sh
    lam=np.array([sun(dt+int(round(d*DAY)))+((k-start)*4+q)*Q/4 for (k,q,t,dt,j,f),d in zip(anchors,sh)])
    bt=np.array([B(t) for t in ts]); c=np.diff(lam-bt)/np.diff(ts)
    def evaluate(t):
        i=int(np.clip(np.searchsorted(ts,t,side="right")-1,0,len(c)-1))
        return (lam[i]+B(t)-bt[i]+c[i]*(t-ts[i]))*360/Q+270
    return evaluate
f0=make_eval(np.zeros(len(anchors)));f1=make_eval(shift)
def corr_scalar(t,mode):
    u=int(round(t*DAY));a=(j0*DAY%A+u)%A/A*2*math.pi;d=(j0*DAY%P+u)%P/P*2*math.pi
    if mode=="modern":return -2.548*math.cos(a-d)*math.sin(d)
    if mode=="india":return -(2+29/60)*math.cos(a-d)*math.sin(d)
    e=10+19/60;R=60-e;r=5.25;c=2*d
    rho=math.sqrt(R*R-(e*math.sin(c))**2)+e*math.cos(c)
    b=a+math.atan2(e*math.sin(c),rho+e*math.cos(c))
    E=lambda x,z:math.degrees(math.atan2(r*math.sin(x),z+r*math.cos(x)))
    return -(E(b,rho)-E(a,60))
def real_ut(t):return j0+off-.5-lon/360+t
def real_phase(t,q):
    u=real_ut(t)
    return wrap(swe.calc_ut(u,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(u,swe.SUN,swe.FLG_MOSEPH)[0][0]-q*90)
def ancient_sun(t):return sun(j0*DAY+int(round(t*DAY)))*360/Q+270
def func(t,mode):
    if mode=="original":return f0(t)
    if mode=="quarter_anchor":return f1(t)
    m,kind=mode.split("_")
    c=corr_scalar(t,m)
    if kind=="direct":return f0(t)+c
    if kind=="double":return f1(t)+c
    return f1(t)+c-float(np.interp(t,tb,ca_map[m]))
ca_map={m:correction(tb,m) for m in ["modern","india","ptolemy"]}
roots=np.array([brentq(lambda v:real_phase(v,int(q)),t-1,t+1,xtol=1e-9) for t,q in zip(ta[1:-1],qarr[1:-1])])
rs={}
for mode in out:
    pred=np.array([brentq(lambda v:wrap(func(v,mode)-ancient_sun(v)-q*90),t-1,t+1,xtol=1e-9) for t,q in zip(ta[1:-1],qarr[1:-1])])
    err=(pred-roots)*1440
    rs[mode]=[float(np.mean(abs(err[qarr[1:-1]==q]))) for q in range(4)]
assert n==25928 and len(anchors)==3513 and len(roots)==3511
assert abs(out["original"]["pos"]-1.1807907378898372)<1e-8
assert abs(out["modern_direct"]["pos"]-.4967000029802478)<1e-8
print(json.dumps(dict(out=out,checks=anchor_checks,counts=[int(np.sum(qarr[1:-1]==q)) for q in range(4)],rootMAE=rs),indent=2))
