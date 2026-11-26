# P481L8F2ao: Python notebook core executed; assembled CLI not separately run.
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
def mae(x): return float(np.mean(abs(x)))
def nodecheck(window):
    ut,mm,u,o,f,d=oldtracks(window)
    ut,mm,u,o,f,d=[x[1:-1] for x in [ut,mm,u,o,f,d]]
    obs=np.array([swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][:2] for t in ut])
    mean=np.array([swe.calc_ut(float(t),swe.MEAN_NODE,swe.FLG_MOSEPH)[0][0] for t in ut])
    true=np.array([swe.calc_ut(float(t),swe.TRUE_NODE,swe.FLG_MOSEPH)[0][0] for t in ut])
    flags=swe.FLG_MOSEPH|swe.FLG_TRUEPOS|swe.FLG_NONUT|swe.FLG_XYZ|swe.FLG_SPEED
    xyz=np.array([swe.calc_ut(float(t),swe.MOON,flags)[0] for t in ut])
    h=np.cross(xyz[:,:3],xyz[:,3:]);hn=h/np.linalg.norm(h,axis=1)[:,None]
    incl=np.degrees(np.arccos(hn[:,2]));osc=np.degrees(np.arctan2(hn[:,0],-hn[:,1]))%360
    geo_lon=np.degrees(np.arctan2(xyz[:,1],xyz[:,0]))%360
    geo_lat=np.degrees(np.arctan2(xyz[:,2],np.hypot(xyz[:,0],xyz[:,1])))
    ancient=(mm-u+180)%360
    def plane(lam,node,i=5.145):
        return np.degrees(np.arctan(np.tan(np.radians(i))*np.sin(np.radians(lam-node))))
    rows={}
    for name,lam in [('original',o),('quarter_anchor',f),('modern_direct',d),('obs_oracle',obs[:,0])]:
        rows[name]={"longitude":mae(wrap(lam-obs[:,0])),
                    "ancient_sine":mae(lat(u+wrap(lam-mm))-obs[:,1]),
                    "ancient_plane":mae(plane(lam,ancient)-obs[:,1]),
                    "mean_plane":mae(plane(lam,mean)-obs[:,1]),
                    "true_plane":mae(plane(lam,true)-obs[:,1])}
    ne=wrap(ancient-mean)
    return dict(window=window,n=len(ut),node_bias=float(np.mean(ne)),node_mae=mae(ne),node_max=float(np.max(abs(ne))),node_drift=float(ne[-1]-ne[0]),true_mean_mae=mae(wrap(true-mean)),true_mean_max=float(np.max(abs(wrap(true-mean)))),incl_range=[float(incl.min()),float(incl.max())],incl_mean=float(incl.mean()),geo_fixed_mae=mae(plane(geo_lon,osc)-geo_lat),geo_exact_mae=mae(plane(geo_lon,osc,incl)-geo_lat),geo_exact_max=float(np.max(abs(plane(geo_lon,osc,incl)-geo_lat))),rows=rows)
qd=365+F(2153*300+299,8400*300)
p=F(P,DAY);j=F(J,DAY);y=F(Y,DAY)
v=(1/p+1/y)*360;vn=v-360/j
cross=F(363)+F(66,84)
def crossingcheck(w):
    ut,mm,u,o,f,d=oldtracks(w)
    rel=np.unwrap(np.radians(u+wrap(f-mm)))*180/np.pi
    t=np.arange(len(ut),dtype=float)
    levels=np.arange(np.ceil(rel[0]/360),np.floor(rel[-1]/360)+1)*360
    times=np.interp(levels,rel,t);lam=np.interp(times,t,f)
    ar=np.diff(lam)*float(qd)/360
    return dict(window=w,cycles=len(ar),interval=[float(np.min(np.diff(times))),float(np.max(np.diff(times)))],arc=[float(np.min(ar)),float(np.mean(ar)),float(np.max(ar))],mae_cross=mae(ar-float(cross)),closure_error=float(np.max(abs(np.diff(lam)-float(vn)*np.diff(times)-360))))
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
nodes=[nodecheck(w) for w in [-1,0,1]]
cycles=[crossingcheck(w) for w in [-1,0,1]]
assert [r["n"] for r in nodes]==[25926,25927,25927]
assert abs(nodes[1]["rows"]["original"]["longitude"]-1.1807907378898372)<1e-8
assert abs(nodes[1]["rows"]["quarter_anchor"]["ancient_sine"]-.11541126905344377)<1e-8
assert max(x["geo_exact_max"] for x in nodes)<1e-10
print(json.dumps(dict(nodes=nodes,cycles=cycles,mean_node_rate=float(vn),node_period=float(-360/vn),cross_mean=float(qd*j*(1/p+1/y)),cross_print=float(cross),cross_residual=float(qd*j*(1/p+1/y)-cross)),indent=2))
