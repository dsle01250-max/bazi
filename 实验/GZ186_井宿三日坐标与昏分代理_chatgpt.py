# GZ186 actual Python cell formulas collected into a standalone reproducer.
# Swiss Ephemeris 2.10.03 Moshier; this archive wrapper itself not independently run.
import math
import numpy as np
import swisseph as swe
C=365.2575
obs=np.array([1.,16.,30.])
days=np.array([9,10,11])
def pos(t,kind):
    p=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0]
    if kind=="ecl":return p[0]*C/360
    if kind=="ra":return swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]*C/360
    eps=math.radians(swe.calc_ut(t,swe.ECL_NUT)[0][0])
    l=math.radians(p[0])
    return math.degrees(math.atan2(math.cos(eps)*math.sin(l),math.cos(l)))%360*C/360
def tt(d,h):return 2280303+d-1-.5-116.5/360+h/24
def arc(t0,t1,n=96):
    vec=[]
    for t in np.linspace(t0,t1,n+1):
        l,b=np.radians(swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][:2])
        vec.append([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])
    v=np.array(vec)
    return np.sum(np.arctan2(np.linalg.norm(np.cross(v[:-1],v[1:]),axis=1),np.sum(v[:-1]*v[1:],axis=1)))*C/(2*np.pi)
def result(times,path=False):
    pp={k:np.array([pos(t,k) for t in times]) for k in ['ecl','ra0','ra']}
    if path:pp['arc']=np.r_[0,np.cumsum([arc(a,b) for a,b in zip(times[:-1],times[1:])])]
    for k,p in pp.items():
        r=p-p[0];lo,hi=max(obs-r),min(obs+1-r)
        print(k,np.round(np.diff(p),6),round(np.sqrt(np.mean((r-(obs-obs[0]))**2)),6),round(lo,6),round(hi,6),round(hi-lo,6))
for h in [0,6,12,18,19,20]:
    print('hour',h);result([tt(d,h) for d in days],h==19)
for lat in [32.1,34.8,39.9]:
    ts=[]
    for d in days:
        md=tt(d,0)
        t=swe.rise_trans(md,swe.SUN,swe.CALC_SET|swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION,(116.5,lat,0),0,15,swe.FLG_MOSEPH)[1][0]+.025
        ts.append(t)
    print('lat',lat,'hours',np.round([(t-tt(d,0))*24 for t,d in zip(ts,days)],6))
    result(ts,True)
