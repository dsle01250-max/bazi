# P481L8F2ah: Python notebook core executed, saved CLI NOT_RUN.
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
        j,f=divmod(dt,DAY);f=f/DAY
        dawn=lerp(Ltab,j*DAY%Y)/DAY
        v=rate(j*DAY);lam=sun(dt)+((k-start)*4+q)*Q/4
        anchors.append(dict(k=k,q=q,j=j,f=f,dawn=dawn,v=v,lam=lam,mid=lam-f*v,morning=lam+(dawn-f)*v,evening=lam+(1-dawn-f)*v))
assert len(anchors)==3513
j0=anchors[0]["j"];j1=anchors[-1]["j"]
n=j1-j0
assert n==25928
base=np.array([rate(j*DAY) for j in range(j0,j1+1)])
dawn=np.array([lerp(Ltab,j*DAY%Y)/DAY for j in range(j0,j1+1)])
mid=np.empty(n+1); mixed=np.empty(n+1); plain=np.empty(n+1); corrected=np.empty(n)
jumps=[];anchor_recover=[];instant_err=[];rate_fix=[]
for a,b in zip(anchors,anchors[1:]):
    i=a["j"]-j0;h=b["j"]-j0;days=h-i;rs=base[i:h]
    field="evening" if a["q"]<2 else "morning"
    clocks=1-dawn[i:h+1] if field=="evening" else dawn[i:h+1]
    D=b[field]-a[field];c=(D-rs.sum())/days
    v=np.r_[a[field],a[field]+np.cumsum(rs+c)]
    bm=v-clocks*base[i:h+1]
    if i: jumps.append((a["q"],bm[0]-mixed[i]))
    mixed[i:h+1]=bm
    plain[i:h+1]=a["mid"]+np.r_[0,np.cumsum(rs)]
    d=b["mid"]-a["mid"];c2=(d-rs.sum())/days
    corrected[i:h]=rs+c2
    mid[i:h+1]=a["mid"]+np.r_[0,np.cumsum(rs+c2)]
    rate_fix.append(c2)
    anchor_recover.append(abs(mid[h]-b["mid"]))
    instant_err.append(abs(mid[i]+a["f"]*corrected[i]-a["lam"]))
prefix=np.r_[0,np.cumsum(base)]
def B(t):
    i=min(math.floor(t),n)
    return prefix[i]+(t-i)*base[i]
times=np.array([a["j"]-j0+a["f"] for a in anchors])
lams=np.array([a["lam"] for a in anchors])
Bt=np.array([B(t) for t in times])
ca=np.diff(lams-Bt)/np.diff(times)
def actual(t):
    i=max(0,min(len(ca)-1,np.searchsorted(times,t,side="right")-1))
    return lams[i]+B(t)-Bt[i]+ca[i]*(t-times[i])
trueclock=np.array([actual(t) for t in range(n+1)])
actual_anchor=max(abs(actual(t)-l) for t,l in zip(times,lams))
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
lon=113+8/60+44/3600
ut=np.array([j+off-.5-lon/360 for j in range(j0,j1+1)])
modern=np.array([swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0] for t in ut])
msun=np.array([swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0] for t in ut])
def wrap(x):return (x+180)%360-180
def deg(v):return v*360/Q+270
def stat(x):
    x=np.array(x)
    return dict(n=len(x),mae=float(np.mean(abs(x))),bias=float(np.mean(x)),rmse=float(np.sqrt(np.mean(x*x))),max=float(np.max(abs(x))))
sel=slice(1,-1)
models={"base_reset":plain,"mixed_base_bridge":mixed,"midpoint_uniform":mid,"actual_time_uniform":trueclock}
metrics={k:stat(wrap(deg(v[sel])-modern[sel])) for k,v in models.items()}
daily_metrics={k:stat(wrap(np.diff(deg(v))-wrap(np.diff(modern)))) for k,v in models.items()}
sunerr=stat(wrap(np.array([deg(sun(j*DAY)) for j in range(j0+1,j1)])-msun[sel]))
anchor_ut=np.array([a["j"]+off-.5-lon/360+a["f"] for a in anchors])
amoon=np.array([swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0] for t in anchor_ut])
asun=np.array([swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0] for t in anchor_ut])
anchor_stat=stat(wrap(deg(lams)-amoon))
phase_stat=stat(wrap(amoon-asun-np.array([a["q"]*90 for a in anchors])))
anchor_sun=stat(wrap(deg(lams)-np.array([a["q"]*90 for a in anchors])-asun))
summary=dict(anchors=len(anchors),days=n,first_jdn=j0+off,last_jdn=j1+off,bridge_jumps=stat([x[1] for x in jumps]),bridge_jumps_switch=stat([x[1] for x in jumps if x[0] in (0,2)]),mid_endpoint_max=max(anchor_recover),mid_anchor_instant=stat(instant_err),actual_endpoint_max=actual_anchor,rate_correction=stat(rate_fix),actual_rate_correction=stat(ca),metrics=metrics,daily_metrics=daily_metrics,sun_midnight=sunerr,phase_anchor_moon=anchor_stat,phase_anchor_sun=anchor_sun,phase_anchor_elongation=phase_stat,series_min_speed={k:float(np.min(np.diff(v))) for k,v in models.items()})
def phase_error(t,q):
    return float(wrap(swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]-90*q))
phase_errs=[]
for a,t in zip(anchors,anchor_ut):
    root=brentq(lambda x:phase_error(x,a["q"]),t-1,t+1,xtol=1e-9)
    phase_errs.append((t-root)*1440)
phase_errs=np.array(phase_errs)
qs=np.array([a["q"] for a in anchors])
qstats={q:dict(time_minutes=stat(phase_errs[qs==q]),longitude_deg=stat(wrap(deg(lams[qs==q])-amoon[qs==q])),elongation_deg=stat(wrap(amoon[qs==q]-asun[qs==q]-q*90))) for q in range(4)}
aps=np.array([((a["k"]*P+a["q"]*P//4)%A)/A for a in anchors])
elong=wrap(amoon-asun-qs*90)
evection={}
for q in range(4):
    mask=qs==q
    v=np.sin(2*np.pi*aps[mask])
    evection[q]=dict(corr=float(np.corrcoef(v,elong[mask])[0,1]),minus=stat(elong[mask]-2*1.274*v),plus=stat(elong[mask]+2*1.274*v))
assert len(phase_errs)==3513 and abs(metrics["actual_time_uniform"]["mae"]-1.1807907378898372)<1e-8
print(json.dumps(dict(summary=summary,phase=qstats,evection=evection),ensure_ascii=False,indent=2))
