# P481L8F2ae: independent reconstruction of frozen F2x plus modern ephemeris.
# Calculation core executed in Python notebook; saved standalone entry not separately run.
import math,json
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
assert swe.version=="2.10.03"
U=8400; S=40000; Y=3068055*S; P=248057*S; J=2285826512*4; A=23145819*400; N=7070138; D=(P-J)//2; DAY=U*S
offset=2021279-N*Y//DAY
K=[0]
for r in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]:
    K.append(K[-1]+Y//24-r*100*S)
C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):
    return (abs(a)//abs(b))*(1 if a*b>=0 else -1)
def lerp(tab,x):
    i=0
    while i<len(tab)-2 and x>=tab[i+1][0]: i+=1
    l,a=tab[i]; h,b=tab[i+1]
    return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
    h=side*A//2
    for i,v in enumerate(ar): mt.append((h+i*DAY,v*S*(-1 if side else 1)))
    mt.append((h+A//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(A,0)])
solar=list(zip(K,[v*S for v in C]))
def event(k):
    t=k*P; sm=lerp(solar,t%Y); lm=lerp(mt,t%A); dt=t+sm+lm
    z=(t+sm+trunc(lm*202,2573))%J
    p=z%(J//2); x=min(p,J//2-p)/S
    return dict(k=k,jdn=dt//DAY+offset,phase=z/J,x=x,side=1 if z>J//2 else -1,near=(p<=D or p>=J//2-D),u=dt%DAY/DAY*100-50,mean_z=t%J/J,solar_z=(t+sm)%J/J,dt_z=dt%J/J)
events=[event(k) for k in range(N*Y//P,(N+71)*Y//P)]
assert len(events)==878 and sum(e["near"] for e in events)==151
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
flag=swe.FLG_MOSEPH
lon=113+8/60+44/3600; lat=34+23/60+52/3600
def pos(t,f=flag): return swe.calc_ut(t,swe.MOON,f)[0],swe.calc_ut(t,swe.SUN,f)[0]
def diff(t,f=flag):
    m,s=pos(t,f);return (m[0]-s[0]+180)%360-180
def root(a,b,f):
    assert diff(a,f)<0<diff(b,f)
    return brentq(lambda t:diff(t,f),a,b,xtol=1e-9)
miss_dates=[(839,6,15),(850,5,15),(857,6,25),(868,5,25),(886,6,6)]
miss_j=[int(swe.julday(*d,0,swe.JUL_CAL)+.5) for d in miss_dates]
miss_k=[min(events,key=lambda e:abs(e["jdn"]-j))["k"] for j in miss_j]
sel=[e for e in events if e["near"] or e["k"] in miss_k]
assert len(sel)==156
for e in sel:
    j=e["jdn"]; gc=root(j-2,j+1,flag); m,s=pos(gc)
    swe.set_topo(lon,lat,0); ft=flag|swe.FLG_TOPOCTR
    tc=root(gc-.65,gc+.65,ft); mtp,stp=pos(tc,ft); mg,sg=pos(tc)
    e.update(gc=gc,tc=tc,beta=m[1]-s[1],moonbeta=m[1],geo_at_tc=mg[1]-sg[1],topo_at_tc=mtp[1]-stp[1],topo_at_gc=pos(gc,ft)[0][1]-pos(gc,ft)[1][1])
    e["dbeta"]=(pos(gc+.005)[0][1]-pos(gc-.005)[0][1])/.01
for e in events:
    if "gc" not in e:
        gc=root(e["jdn"]-2,e["jdn"]+1,flag);m,s=pos(gc)
        e.update(gc=gc,moonbeta=m[1],beta=m[1]-s[1],dbeta=(pos(gc+.005)[0][1]-pos(gc-.005)[0][1])/.01)
def lat_sine(p,amp=5.145):
    return math.degrees(math.asin(-math.sin(math.radians(amp))*math.sin(2*math.pi*p)))
cum=[0,187,358,505,620,695,722]; boundaries=[193,181,161,133,97,53,1]
def tablat(p,quad=False,scale=360/365.256):
    x=min(p%0.5,0.5-p%0.5)*24
    i=min(int(x),5); f=x-i
    v=cum[i]+(boundaries[i]*f+(boundaries[i+1]-boundaries[i])*f*f/2 if quad else (cum[i+1]-cum[i])*f)
    return (1 if p>.5 else -1)*v/120*scale
def metric(a,b):
    x=np.asarray(a)-np.asarray(b)
    return dict(n=len(x),mae=float(np.mean(abs(x))),bias=float(np.mean(x)),rmse=float(np.sqrt(np.mean(x*x))),max=float(np.max(abs(x))))
def summarize(es):
    return {name:metric([fn(e["phase"]) for e in es],[e["moonbeta"] for e in es]) for name,fn in [("sin",lat_sine),("table_linear",tablat),("table_quadratic",lambda p:tablat(p,True)),("table_norm",lambda p:tablat(p,True,5.145/(722/120)))]}
near=[e for e in sel if e["near"]];miss=[e for e in sel if not e["near"]]
def direction(e):return (e["dbeta"]>0)==(.25<e["phase"]<.75)
groups={}
for lab,es in [("all",events),("global",sel),("near",near),("miss",miss)]:
    groups[lab]={"models":summarize(es),"sign":sum(e["side"]*e["moonbeta"]>0 for e in es),"node":sum(direction(e) for e in es)}
phase={}
for key in ["mean_z","solar_z","phase","dt_z"]:
    phase[key]={"metric":metric([lat_sine(e[key]) for e in sel],[e["moonbeta"] for e in sel]),"sign":sum(lat_sine(e[key])*e["moonbeta"]>0 for e in sel)}
rawL=[[27,40],[27,29],[26,74],[26,10],[25,9],[23,74],[22,42],[22,10],[19,75],[18,74],[18,10],[17,55],[17,44],[17,55],[18,10],[18,74],[19,75],[21,10],[22,42],[23,74],[25,9],[26,10],[26,74],[27,29],[27,40]]
Ltab=list(zip(K,[(a*84+b)*S for a,b in rawL]))
def corrections(e):
    d=(e["jdn"]-offset)*DAY%Y/DAY
    kd=[k/DAY for k in K]; yd=Y/DAY
    i=min(np.searchsorted(kd,d,side="right")-1,23)
    q=i//6; a,b=kd[q*6],kd[(q+1)*6]; r=(d-a)/(b-a)
    G=2350*(r if q%2 else 1-r)
    d0=kd[0] if i<12 else kd[12]; d1=kd[12] if i<12 else yd
    B=min(94.5,2.1*(d-d0)) if i<3 or 12<=i<15 else min(94.5,2.1*(d1-d)) if 9<=i<12 or i>=21 else 94.5
    add=[51,34,17][i] if i<3 else (i-21)*17 if i>=22 else 0
    L=47.5-lerp(Ltab,(e["jdn"]-offset)*DAY%Y)/DAY*100
    u=e["u"]; peak=u+(u if u<0 else 2*u)*147/L/84
    gas=(1 if 6<=i<18 else -1)*G*(1-abs(peak)/L)
    ke=(1 if i<12 else -1)*B*peak
    ad=-add*max(0,peak)
    y=e["side"]*e["x"]+gas+ke+ad
    return dict(L=L,peak=peak,gas=gas,ke=ke,add=ad,y=y)
for e in sel:e.update(corrections(e))
def fromx(x,amp=5.145):
    return math.degrees(math.asin(math.sin(math.radians(amp))*math.sin(2*math.pi*x/(J/S))))
spatial={}
for lab,es in [("global",sel),("near",near)]:
    spatial[lab]={name:metric([fn(e) for e in es],[e["topo_at_tc"] for e in es]) for name,fn in [("raw",lambda e:fromx(e["side"]*e["x"])),("uncentered",lambda e:fromx(e["y"])),("centered",lambda e:fromx(e["y"]-2640)),("center_only",lambda e:fromx(e["side"]*e["x"]-2640))]}
anc_delta=[fromx(e["y"])-fromx(e["side"]*e["x"]) for e in sel]
delta={}
for lab,v in [("same_gc",[e["topo_at_gc"]-e["beta"] for e in sel]),("same_tc",[e["topo_at_tc"]-e["geo_at_tc"] for e in sel]),("total",[e["topo_at_tc"]-e["beta"] for e in sel])]:
    delta[lab]={"metric":metric(anc_delta,v),"corr":float(np.corrcoef(anc_delta,v)[0,1]),"sign":sum(a*b>0 for a,b in zip(anc_delta,v))}
assert groups["all"]["sign"]==877 and groups["all"]["node"]==872 and groups["global"]["sign"]==155 and groups["global"]["node"]==156
assert abs(groups["all"]["models"]["table_norm"]["mae"]-.07780267436341178)<1e-8
print(json.dumps(dict(groups=groups,phase=phase,spatial=spatial,delta=delta,events=events),ensure_ascii=False,indent=2))
