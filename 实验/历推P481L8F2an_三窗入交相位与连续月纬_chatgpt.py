# P481L8F2an: notebook core actually run; assembled CLI not independently run.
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
def run(window):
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
    ab=np.array([int(round(v*DAY))+j0*DAY for v in tb],dtype=np.int64)
    aa=(ab%A)/A*2*np.pi;dd=(ab%P)/P*2*np.pi;ca=-2.548*np.cos(aa-dd)*np.sin(dd)
    ix=np.clip(np.searchsorted(tb,days,side="right")-1,0,len(tb)-2)
    interp=ca[ix]+(ca[ix+1]-ca[ix])*(days-tb[ix])/(tb[ix+1]-tb[ix])
    lon=113+8/60+44/3600;ut=days+j0+off-.5-lon/360
    obs=np.array([swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][:2] for t in ut])
    tracks={"original":orig,"quarter_anchor":fixed,"modern_direct":orig+c,"modern_dedup":fixed+c-interp,"modern_double":fixed+c}
    res={}
    def met(p,r):
        e=p-r
        return [len(e),float(np.mean(abs(e))),float(np.mean(e)),float(np.max(abs(e))),int(np.sum(p*r>0))]
    res["mean_time"]=met(lat(umean[1:-1]),obs[1:-1,1])
    for name,tr in tracks.items():
        delta=wrap(tr-meanmoon);u=umean+delta
        res[name]=met(lat(u[1:-1]),obs[1:-1,1])
    res["reverse_delta"]=met(lat((umean-wrap(orig-meanmoon))[1:-1]),obs[1:-1,1])
    res["modern_longitude_oracle"]=met(lat((umean+wrap(obs[:,0]-meanmoon))[1:-1]),obs[1:-1,1])
    roots=[];z0=[];z1=[];z2=[];z3=[];phaseerr=[]
    for t,dt,z,sm,lm in events:
        j=dt//DAY+off
        def diff(v):
            return wrap(swe.calc_ut(v,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(v,swe.SUN,swe.FLG_MOSEPH)[0][0])
        root=brentq(diff,j-2,j+1,xtol=1e-9)
        roots.append(swe.calc_ut(root,swe.MOON,swe.FLG_MOSEPH)[0][1])
        lunar=sun(dt)*360/Q+270;mm=270+360*((dt%Y)/Y+(dt%P)/P);delta=wrap(lunar-mm)
        z0.append(z/J*360);z1.append(dt%J/J*360+delta);z2.append(z/J*360+delta);z3.append(dt%J/J*360)
        phaseerr.append(wrap(z1[-1]-z0[-1]))
    roots=np.array(roots)
    syz={name:met(lat(np.array(val)),roots) for name,val in zip(["encoded","absolute_minus_mean","double","time_dt"],[z0,z1,z2,z3])}
    return dict(window=window,days=n,events=len(events),daily=res,syzygy=syz,phase_delta_mae=float(np.mean(abs(np.array(phaseerr)))),phase_delta_max=float(np.max(abs(np.array(phaseerr)))),longitude={name:float(np.mean(abs(wrap(tr[1:-1]-obs[1:-1,0])))) for name,tr in tracks.items()})
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
out=[run(w) for w in [-1,0,1]]
assert [x["days"] for x in out]==[25927,25928,25928]
assert all(x["events"]==878 for x in out)
assert abs(out[1]["syzygy"]["encoded"][1]-.09485754712716042)<1e-8
assert abs(out[1]["longitude"]["modern_direct"]-.4967000029802478)<1e-8
print(json.dumps(out,indent=2))
