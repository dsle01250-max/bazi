# P481L8F2az — core executed in Python notebook; assembled CLI not independently executed.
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

from scipy.optimize import brentq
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
    assert max(abs(ut[i]-e[1][0]) for i,e in zip(ids,cats))<2
    return es,ut,cats,ids
def m15(z):
    z=np.asarray(z)
    return np.clip(np.where(z<=2640,z/2640,(8700-z)/6060),0,1)
def stats(w,data):
    es,ut,cats,ids=data
    a=np.array([[float(d),int(z>=J//2),int(after),*qf(dt)] for dt,z,d,after in es])
    d,yin,after,x,h,g,c=a.T
    yin=yin.astype(bool);after=after.astype(bool)
    day=abs(x)<=h
    native=d<=np.where(after,float(H),float(pre))
    tang=d<=np.where(after,float(H),float(pre_tang))
    sym=d<=float(H)
    sg=np.where(yin,d,-d)
    obs=np.zeros(len(es));truth=np.zeros(len(es),bool);maxvis=truth.copy()
    et=np.zeros(len(es));alt=np.zeros(len(es));types={}
    for i,(flag,ts,at) in zip(ids,cats):
        truth[i]=True;maxvis[i]=bool(flag&swe.ECL_MAX_VISIBLE)
        et[i]=(ut[i]-ts[0])*1440;alt[i]=at[5];obs[i]=np.clip(at[0],0,1)
        typ='total' if flag&swe.ECL_TOTAL else 'annular' if flag&swe.ECL_ANNULAR else 'partial'
        types[typ]=types.get(typ,0)+1
    def cf(p):return [int(sum(p&truth)),int(sum(p&~truth)),int(sum(~p&truth)),int(sum(p&maxvis))]
    masks={'sym':sym,'native_both':native,'native_yin':native&yin,'native_yin_day':native&yin&day,'tang_yin_day':tang&yin&day,'sym_day':sym&day,'native_both_day':native&day}
    z0=sg;z1=sg+g+c
    b1=bs(z1);b2=b1+baseline
    rs=math.degrees(math.asin(695700/149597870.7));rm=math.degrees(math.asin(1737.4/384400))
    geo=lambda b:np.clip((rs+rm-abs(b))/(2*rs),0,1)
    mm={'native_raw':np.where(native&yin&day,m15(z0),0),'native_corrected':np.where(native&yin&day,m15(z1),0),'native_corrected_reverse':np.where(native&yin&day,m15(sg-g-c),0),'symmetric_corrected':np.where(sym&day,m15(z1),0),'symmetric_fixed_geometry':np.where(sym&day,geo(b2),0),'native_fixed_geometry':np.where(native&yin&day,geo(b2),0)}
    def magstat(p):
        mask=(p>0)|truth;common=(p>0)&truth
        return {'conf':cf(p>0),'mae_truth':float(np.mean(abs(p[truth]-obs[truth]))),'mae_union':float(np.mean(abs(p[mask]-obs[mask]))),'mae_common':float(np.mean(abs(p[common]-obs[common]))) if sum(common) else None}
    return dict(w=w,n=len(es),cat=len(cats),types=types,maxvis=int(sum(maxvis)),gate={n:cf(p) for n,p in masks.items()},mag={n:magstat(p) for n,p in mm.items()},time_mae=float(np.mean(abs(et[truth]))),time_bias=float(np.mean(et[truth])),time_max=float(np.max(abs(et[truth]))),alt_range=[float(min(alt[truth])),float(max(alt[truth]))],native_misses=[dict(jd=float(ut[i]),d=float(d[i]),yin=bool(yin[i]),after=bool(after[i]),day=bool(day[i]),obs=float(obs[i]),maxvis=bool(maxvis[i])) for i in np.where(truth&~(native&yin&day))[0]],obs_range=[float(min(obs[truth])),float(max(obs[truth]))])
def elong(t):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]
    s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
    return (m-s+180)%360-180
def time_diag(data):
    es,ut,cats,ids=data;rows=[]
    for i,(flag,ts,attr) in zip(ids,cats):
        g=brentq(elong,ut[i]-2,ut[i]+2,xtol=1e-9)
        rows.append([(ut[i]-g)*1440,(ts[0]-g)*1440,(ut[i]-ts[0])*1440,bool(flag&swe.ECL_MAX_VISIBLE)])
    a=np.array(rows)
    def met(x):return [float(np.mean(abs(x))),float(np.mean(x)),float(np.min(x)),float(np.max(x))]
    return dict(ancient_minus_geo=met(a[:,0]),local_minus_geo=met(a[:,1]),ancient_minus_local=met(a[:,2]),local_minus_geo_flag_maxvis=met(a[a[:,3]==1,1]),decomp_max=float(np.max(abs(a[:,0]-a[:,1]-a[:,2]))))
catsall=[catalog(w) for w in [-1,0,1]]
res=[stats(w,a) for w,a in zip([-1,0,1],catsall)]
td=[time_diag(a) for a in catsall]
assert [x['cat'] for x in res]==[27,26,31]
assert [x['maxvis'] for x in res]==[21,21,21]
assert [x['gate']['native_yin_day'] for x in res]==[[23,15,4,17],[25,11,1,20],[28,11,3,20]]
print(json.dumps(dict(results=res,time_diag=td),indent=2))
