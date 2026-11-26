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
        yield dt,z,d,after,t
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



# P481L8F2bc: independently executed notebook core, assembled CLI not separately executed.
from bisect import bisect_right
preA=F(J,2*S)-(12*8400+3754+F(1512,10000))
def winter(ss):return ([51,34,17]+[0]*19+[17,34,51])[bisect_right(K,ss)-1]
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

rates1=[830,726,606,471,337,202,46,-82,-224,-366,-509,-643,-748,-646]
rates2=[830,726,598,464,329,195,46,-82,-225,-366,-501,-628,-740,-646]
for a,r in [(a1,rates1),(a2,rates2)]:
    assert all(a[i+1]-a[i]==r[i] for i in range(13))
def rate(t,mode="split"):
    phase=t%A;side=int(phase>=A//2);p=phase-side*(A//2);i=min(13,p//DAY)
    r=(rates1,rates2)[side][i]
    if i==6 and mode=="split":r=53 if p<A//4 else -7
    if mode=="slope":
        j=bisect_right([z[0] for z in mt],phase)-1
        l,a=mt[j];h,b=mt[j+1]
        return (b-a)/(h-l)*U
    return r*(1-2*side)
def calcrows(d):
    es,ut,cats,ids=d;mapping=dict(zip(ids,cats));rows=[]
    for i,(dt,z,di,after,t) in enumerate(es):
        x,h,g,c=qf(dt);r=dt%DAY/S-4200;sh=147/h*(r if r<=0 else 2*r)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt)
        a=-winter(tt%Y)*max(x,0);sg=float(di)*(1 if z>=J//2 else -1)
        v=sg+g+c+a;gate=z>=J//2 and di<=preA
        m=float(np.clip(v/2640 if v<=2640 else (8700-v)/6060,0,1)) if gate else 0
        cat=mapping.get(i);obs=np.clip(cat[2][0],0,1) if cat else 0
        rows.append(dict(i=i,m=m,x=x,h=h,dt=dt,t=t,tt=tt,ut=ut[i]+sh/8400,cat=cat,obs=obs,rate=rate(t),rate_net=rate(t,"net"),rate_slope=rate(t,"slope"),rate_solar=rate(t+lerp(solar,t%Y)),rate_dt=rate(dt)))
    return rows
def duration(r,mode):
    s=r["rate"] if mode=="split" else r["rate_net"] if mode=="net" else r["rate_slope"] if mode=="slope" else r["rate_solar"] if mode=="solar" else r["rate_dt"] if mode=="dt" else -r["rate"] if mode=="reverse" else 0
    return 18*r["m"]*(1+s/U)
HT=Hday.copy();HT[7]-=1
def hb(r,mode):
    tt=r['tt']
    if mode=="instant":return r['h']
    if mode=="tang_table":return np.interp(tt%Y,K,HT)
    if mode=="midnight":return np.interp((tt//DAY*DAY)%Y,K,Hday)
    if mode=="noon":return np.interp((tt//DAY*DAY+DAY//2)%Y,K,Hday)
    if mode=="tick_floor":return 47.5-math.floor((47.5-r['h'])*84)/84
    raise ValueError(mode)
def score(r,hm="instant",dm="split",div=1):
    H=hb(r,hm);B=duration(r,dm)/2;d=max(abs(r['x'])-H,0)
    if not B or d>=B:return 0
    if d==0:return r['m']
    return r['m']*(1-d/B)/div
def cf(rows,hm,dm,div=1):
    p=np.array([score(r,hm,dm,div) for r in rows]);truth=np.array([r['cat'] is not None for r in rows]);o=np.array([r['obs'] for r in rows])
    return [int(sum((p>0)&truth)),int(sum((p>0)&~truth)),int(sum((p==0)&truth)),round(float(np.mean(abs(p[truth]-o[truth]))),8)]
def metric(v):
    return [len(v),round(float(np.mean(np.abs(v))),6),round(float(np.mean(v)),6),round(float(np.max(np.abs(v))),6)] if len(v) else []
def durmetrics(rs,mode,oracle=False,visible=None):
    ss=[r for r in rs if r["cat"] is not None and (oracle or r["m"]>0) and (visible is None or bool(r["cat"][0]&swe.ECL_MAX_VISIBLE)==visible)]
    errs=[[],[],[]];sh=[]
    for r in ss:
        f,ts,a=r["cat"];rr=dict(r);rr["m"]=r["obs"] if oracle else r["m"]
        D=duration(rr,mode);B=D/200
        if ts[1] and ts[4]:
            errs[0].append((2*B-(ts[4]-ts[1]))*1440)
            errs[1].append((r["ut"]-B-ts[1])*1440)
            errs[2].append((r["ut"]+B-ts[4])*1440)
            sh.append((duration(rr,mode)-duration(rr,"none"))*14.4)
    return [metric(np.array(e)) for e in errs],(float(min(sh)),float(max(sh))) if sh else None
data=[catalog(w) for w in [-1,0,1]]
assert [(len(d[0]),len(d[2]),sum(bool(f&swe.ECL_MAX_VISIBLE) for f,t,a in d[2])) for d in data]==[(878,27,21),(878,26,21),(878,31,21)]
rows=[calcrows(d) for d in data];flat=sum(rows,[])
modes=["none","split","net","slope","solar","dt","reverse"]
res={mode:{"classification":[cf(r,"instant",mode) for r in rows],"actual":[durmetrics(r,mode) for r in rows],"oracle":[durmetrics(r,mode,True) for r in rows],"combined":durmetrics(flat,mode),"combined_oracle":durmetrics(flat,mode,True),"geohorizon":durmetrics(flat,mode,False,False),"max_visible":durmetrics(flat,mode,False,True)} for mode in modes}
res["horizon"]={h:{"classification":[cf(r,h,"split") for r in rows],"max_shift_min":float(max(abs(hb(r,h)-r["h"]) for r in flat)*14.4)} for h in ["instant","midnight","noon","tang_table","tick_floor"]}
res["full_denominator_control"]=[cf(r,"instant","split",2) for r in rows]
res["cases"]=[dict(date=list(swe.revjul(r["ut"],swe.JUL_CAL)[:3]),truth=r["cat"] is not None,m=r["m"],dist=max(abs(r["x"])-r["h"],0),rate=r["rate"],base=score(r,"instant","none"),split=score(r,"instant","split"),reverse=score(r,"instant","reverse")) for r in flat if (r["cat"] and score(r,"instant","none")==0) or (abs(r["x"])>r["h"] and score(r,"instant","none")>0)]
print(json.dumps(res,indent=2))
