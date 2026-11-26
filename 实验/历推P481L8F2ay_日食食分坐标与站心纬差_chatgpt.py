# P481L8F2ay — notebook core actually run in Python; assembled entry not independently run.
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
def run(w):
    rows=[]
    for dt,z,d,after in ev(w):
        x,h,g,c=qf(dt);yin=z>=J//2
        gate=d<=H;native=d<=(H if after else pre);tang=d<=(H if after else pre_tang)
        dtut=dt/DAY+off-.5-lon/360
        if not (gate and abs(x)<=h):
            rows.append((yin,after,gate,native,tang,abs(x)<=h,0,0,0,0,0,0,0,0));continue
        d=float(d);signed=d if yin else -d
        b0=bs(signed);bd=bs(signed+g+c)-b0
        dlon,dbeta,alt=geom(dtut);y=signed+g+c
        rows.append((yin,after,gate,native,tang,True,g,c,bd,dbeta,dlon,alt,y,signed))
    a=np.array(rows,float)
    yin=a[:,0].astype(bool);gate=a[:,2].astype(bool);nat=a[:,3].astype(bool);tang=a[:,4].astype(bool);day=a[:,5].astype(bool);sel=gate&day
    native_yin=nat&yin
    z=a[sel,12];sg=a[sel,13];dlat=a[sel,9];pred=a[sel,8];g=a[sel,6];c=a[sel,7]
    def metric(v,truth):
        return [float(np.mean(abs(v-truth))),float(np.mean(v-truth)),float(np.corrcoef(v,truth)[0,1])]
    e=pred-dlat;peak=bs(2640)
    return {"window":w,"n":len(a),"symmetric":int(gate.sum()),"native_before_after_both_halves":int(nat.sum()),"tang_before_after_both_halves":int(tang.sum()),"native_yin":int(native_yin.sum()),"native_yin_day":int((native_yin&day).sum()),"day":int(day.sum()),"daynear":int(sel.sum()),"flip":int(sum((z<0)!=(sg<0))),"alt_below0":int(sum(a[sel,11]<0)),"lat_mae":metric(pred,dlat),"lat_reverse":metric(-pred,dlat),"zero_lat":float(np.mean(abs(dlat))),"g_only":metric(bs(sg+g)-bs(sg),dlat),"c_only":metric(bs(sg+c)-bs(sg),dlat),"topo_lon_abs_mean":float(np.mean(abs(a[sel,10]))),"topo_lat_range":[float(dlat.min()),float(dlat.max())],"positive_coordinate_counts":[int(sum(z<0)),int(sum((z>=0)&(z<=2640))),int(sum((z>2640)&(z<=8700))),int(sum(z>8700))],"centered_mae":float(np.mean(abs(e-e.mean()))),"centered_rmse":float(np.std(e)),"fixed_reference_mae":float(np.mean(abs(e+baseline))),"fixed_reference_bias":float(np.mean(e+baseline)),"constant_only_mae":float(np.mean(abs(baseline-dlat))),"peak_offset_candidate_mae":float(np.mean(abs(e-peak)))}
res=[run(w) for w in [-1,0,1]]
assert [r["symmetric"] for r in res]==[151,151,152]
assert [r["daynear"] for r in res]==[74,73,83]
assert [r["flip"] for r in res]==[6,2,3]
print(json.dumps(dict(version=swe.version,pre=str(pre),pre_tang=str(pre_tang),baseline=baseline,peak_angle=float(bs(2640)),results=res),indent=2))
