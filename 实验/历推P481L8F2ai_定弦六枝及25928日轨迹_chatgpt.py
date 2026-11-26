# P481L8F2ai: independent Python notebook cells executed; assembled saved standalone CLI not independently run.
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
assert len(anchors)==3513
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
lon=113+8/60+44/3600
def wrap(x):return (x+180)%360-180
def phase_error(t,q):
    return wrap(swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]-90*q)
ut=np.array([j+off-.5-lon/360+f for k,q,t,dt,j,f in anchors])
qs=np.array([q for k,q,t,dt,j,f in anchors])
roots=np.array([brentq(lambda x:phase_error(x,q),u-1,u+1,xtol=1e-9) for u,q in zip(ut,qs)])
def metrics(x):
    return [len(x),float(np.mean(abs(x))),float(np.mean(x)),float(np.max(abs(x)))]
aps=np.array([t%A/A for _,q,t,dt,j,f in anchors])
sine=np.sin(2*np.pi*aps)
vmean=360/(P/DAY)
def sr(t):
    p=t%Y;i=min(np.searchsorted(K,p,side="right")-1,23)
    return Q/24/((K[i+1]-K[i])/DAY)
vlocal=np.array([(rate(dt)-sr(dt))*360/Q for _,q,t,dt,j,f in anchors])
mask=qs%2==1
mean_shift=np.where(mask,2.548*sine/vmean,0)
local_shift=np.where(mask,2.548*sine/vlocal,0)
implicit=np.array([brentq(lambda d:v*d-2.548*math.sin(2*math.pi*(p+d/(A/DAY))),-.6,.6) if q%2 else 0 for v,p,q in zip(vlocal,aps,qs)])
candidates={"base":np.zeros(len(qs)),"mean":mean_shift,"local":local_shift,"implicit":implicit,"reverse":-mean_shift,"all_phases":2.548*sine/vmean}
res={}
for name,shift in candidates.items():
    pred=ut+shift
    res[name]={"time":[metrics((pred-roots)[qs==q]*1440) for q in range(4)],"elong":[metrics(np.array([phase_error(u,q) for u in pred[qs==q]])) for q in range(4)],"cross_day":int(np.sum(np.floor(ut+.5+lon/360)!=np.floor(pred+.5+lon/360))),"max_shift_min":float(max(abs(shift))*1440),"min_phase_gap_days":float(min(np.diff(pred)))}
j0=anchors[0][4];j1=anchors[-1][4];n=j1-j0
base=np.array([rate(j*DAY) for j in range(j0,j1+1)])
prefix=np.r_[0,np.cumsum(base)]
def B(t):
    i=min(math.floor(t),n)
    return prefix[i]+(t-i)*base[i]
def trajectory(shift):
    times=np.array([j-j0+f for _,q,t,dt,j,f in anchors])+shift
    lams=np.array([sun(dt+int(round(d*DAY)))+((k-start)*4+q)*Q/4 for (k,q,t,dt,j,f),d in zip(anchors,shift)])
    Bt=np.array([B(t) for t in times])
    ca=np.diff(lams-Bt)/np.diff(times)
    ix=np.clip(np.searchsorted(times,np.arange(n+1),side="right")-1,0,len(ca)-1)
    track=lams[ix]+prefix[:n+1]-Bt[ix]+ca[ix]*(np.arange(n+1)-times[ix])
    return track,ca
night_ut=np.arange(j0,j1+1)+off-.5-lon/360
modern=np.array([swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0] for t in night_ut])
tracks={}
for name,shift in candidates.items():
    v,c=trajectory(shift)
    pred=v*360/Q+270
    tracks[name]={"position":metrics(wrap(pred[1:-1]-modern[1:-1])),"daily":metrics(wrap(np.diff(pred)-wrap(np.diff(modern)))),"minDaily":float(np.min(np.diff(pred))),"maxRateCorrection":float(np.max(abs(c))),"meanAbsRateCorrection":float(np.mean(abs(c)))}
assert n==25928 and abs(res["base"]["time"][1][1]-215.98577190067508)<1e-8
assert abs(tracks["base"]["position"][1]-1.1807907378898372)<1e-8
assert res["local"]["cross_day"]==243
assert abs(tracks["mean"]["position"][1]-.5317623875780024)<1e-8
print(json.dumps(dict(time=res,trajectory=tracks,relative_rate=[vmean,float(min(vlocal)),float(max(vlocal))]),ensure_ascii=False,indent=2))
