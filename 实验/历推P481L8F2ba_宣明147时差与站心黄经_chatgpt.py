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

from scipy.optimize import brentq, minimize_scalar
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

def pos(t,topo=False):
    fl=swe.FLG_MOSEPH|swe.FLG_SPEED|(swe.FLG_TOPOCTR if topo else 0)
    m=swe.calc_ut(t,swe.MOON,fl)[0];s=swe.calc_ut(t,swe.SUN,fl)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1],m[3]-s[3],m[4]-s[4]
def sep(t):
    fl=swe.FLG_MOSEPH|swe.FLG_TOPOCTR
    m=swe.calc_ut(t,swe.MOON,fl)[0];s=swe.calc_ut(t,swe.SUN,fl)[0]
    a,b,c,d=np.radians([m[0],m[1],s[0],s[1]])
    return np.sin((b-d)/2)**2+np.cos(b)*np.cos(d)*np.sin((a-c)/2)**2
def met(e):
    return [round(float(np.mean(abs(e))),6),round(float(np.mean(e)),6),round(float(np.max(abs(e))),6)]
def calc(w,data):
    es,ut,cats,ids=data;rows=[]
    for i,(flag,ts,at) in zip(ids,cats):
        a=ut[i];g=brentq(lambda t:pos(t)[0],a-2,a+2,xtol=1e-9);l=ts[0]
        pg=pos(g);pt=pos(g,True);pa=pos(a);pat=pos(a,True)
        rt=brentq(lambda t:pos(t,True)[0],g-.2,g+.2,xtol=1e-9)
        opt=minimize_scalar(lambda x:sep(g+x),bounds=(-.2,.2),method='bounded',options={'xatol':1e-10})
        mn=g+opt.x
        dp=pt[0]-pg[0];da=pat[0]-pa[0]
        x=(es[i][0]%DAY)/DAY*100-50
        nominal=math.degrees(math.asin(6378.137/384400)-math.asin(6378.137/149597870.7))*math.cos(math.radians(lat))
        simple=nominal*math.sin(2*math.pi*x/100)/(360/(P/DAY))
        pred={'none':a,'anc_mean':a-da/(360/(P/DAY)),'anc_geo_speed':a-da/pa[2],'anc_topo_speed':a-da/pat[2],
              'anc_reverse':a+da/pa[2],'geo_none':g,'geo_linear':g-dp/pg[2],'geo_topo_derivative':g-dp/pt[2],
              'geo_lon_root':rt,'geo_sep_min':mn,'anc_sinusoid':a+simple}
        rows.append((bool(flag&swe.ECL_MAX_VISIBLE),l,mn,rt,g,a,pred,x))
    truth=np.array([r[1] for r in rows]);phys=np.array([r[2] for r in rows]);vis=np.array([r[0] for r in rows])
    results={}
    for name in rows[0][6]:
        p=np.array([r[6][name] for r in rows])
        results[name]={'all':met((p-truth)*1440),'visible':met((p[vis]-truth[vis])*1440),'unconstrained':met((p-phys)*1440)}
    return results,rows
def ancient_shifts(dt):
    x,h,_,_=qf(dt);r=dt%DAY/S-4200;v=r if r<=0 else 2*r;T=147/h
    return {'none':0,'text_cont':T*v/84,'text_floor':math.floor(T)*v/84,
            'reverse':-T*v/84,'no_double':T*r/84,'inverse_ratio':(h/147)*v/84,
            'time_unit_control':T*v/84/84}
def ancient_experiment(data,rows):
    es,ut,cats,ids=data
    obs=np.zeros(len(es));truth=np.zeros(len(es),bool);vis=np.zeros(len(es),bool)
    for i,(flag,ts,at) in zip(ids,cats):
        truth[i]=True;obs[i]=np.clip(at[0],0,1);vis[i]=bool(flag&swe.ECL_MAX_VISIBLE)
    native=np.array([z>=J//2 and d<=(F("9737.1744") if after else F("8937.1744")) for dt,z,d,after in es])
    symmetric=np.array([d<=F("9737.1744") for dt,z,d,after in es])
    sg=np.array([float(d)*(1 if z>=J//2 else -1) for dt,z,d,after in es])
    dt=np.array([e[0] for e in es],dtype=np.int64)
    sh=[ancient_shifts(e[0]) for e in es];result={}
    def cf(p):return [int(sum(p&truth)),int(sum(p&~truth)),int(sum(~p&truth))]
    for name in sh[0]:
        shift=np.array([s[name] for s in sh]);t=ut[ids]+shift[ids]/8400
        ref=np.array([r[1] for r in rows]);phy=np.array([r[2] for r in rows]);e=(t-ref)*1440
        v=np.array([qf(int(round(z+s*S))) for z,s in zip(dt,shift)])
        x,h,g,c=v.T;day=abs(x)<=h;z=sg+g+c
        mag=np.clip(np.where(z<=2640,z/2640,(8700-z)/6060),0,1)
        p=np.where(native&day,mag,0);p2=np.where(symmetric&day,mag,0)
        result[name]={'time_all':met(e),'time_visible':met(e[vis[ids]]),'time_unconstrained':met((t-phy)*1440),
                      'shift_range_minutes':[round(float(shift[ids].min()*1440/8400),6),round(float(shift[ids].max()*1440/8400),6)],
                      'native_gate':cf(native&day),'native_mag':cf(p>0),'native_mag_mae':round(float(np.mean(abs(p[truth]-obs[truth]))),8),
                      'sym_mag':cf(p2>0),'sym_mag_mae':round(float(np.mean(abs(p2[truth]-obs[truth]))),8)}
    return result
catsall=[catalog(w) for w in [-1,0,1]]
assert [len(a[2]) for a in catsall]==[27,26,31]
res=[calc(w,a) for w,a in zip([-1,0,1],catsall)]
ares=[ancient_experiment(a,r) for a,(_,r) in zip(catsall,res)]
assert [sum(x[0] for x in r) for _,r in res]==[21,21,21]
print(json.dumps(dict(modern=[x[0] for x in res],ancient=ares),indent=2))
