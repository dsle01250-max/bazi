# GZ187 actually executed numerical kernel, archival standalone not separately run.
import math
import numpy as np
import swisseph as swe
from collections import defaultdict
C=365.2575
segments=[("二月",2280303,9,[1,16,30],"set"),("五月",2280391,3,[1,16,30],"set"),("七月",2280479,25,[1,16,30],"rise"),("十月",2280568,18,[2,16,30],"rise")]
pairs=[("二月斗",2280303,24,[6,18],"rise"),("七月斗",2280479,11,[3,15],"set"),("九月斗",2280538,7,[8,20],"set"),("十月斗",2280568,4,[3,16],"set")]
wrong_pairs=[pairs[0],("七月斗错列",2280479,12,[3,15],"set"),*pairs[2:]]
def tt(start,d,h=0):return start+d-1-.5-116.5/360+h/24
def pos(t,kind):
    p=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0]
    if kind=="ecl":return p[0]
    if kind=="ra":return swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
    e,l=np.radians([swe.calc_ut(t,swe.ECL_NUT)[0][0],p[0]])
    return np.degrees(np.arctan2(np.cos(e)*np.sin(l),np.cos(l)))%360
def arc(a,b):
    p=np.array([swe.calc_ut(float(t),swe.MOON,swe.FLG_MOSEPH)[0][:2] for t in np.linspace(a,b,97)])
    l,bt=np.radians(p).T
    v=np.array([np.cos(bt)*np.cos(l),np.cos(bt)*np.sin(l),np.sin(bt)]).T
    return np.sum(np.arctan2(np.linalg.norm(np.cross(v[:-1],v[1:]),axis=1),np.sum(v[:-1]*v[1:],axis=1)))*C/(2*np.pi)
def times(seg,lat):
    name,start,d,obs,phase=seg
    ts=[]
    for k in range(d,d+len(obs)):
        md=tt(start,k)
        flags=(swe.CALC_SET if phase=="set" else swe.CALC_RISE)|swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION
        t=swe.rise_trans(md,swe.SUN,flags,(116.5,lat,0),0,15,swe.FLG_MOSEPH)[1][0]+(.025 if phase=="set" else -.025)
        ts.append(t)
    return ts
def run(seg,lat):
    ts=times(seg,lat);obs=np.array(seg[3]);pp={}
    for k in ['ecl','ra0','ra']:
        v=np.unwrap(np.radians([pos(t,k) for t in ts]))*C/(2*np.pi);pp[k]=v-v[0]
    pp['arc']=np.r_[0,np.cumsum([arc(a,b) for a,b in zip(ts[:-1],ts[1:])])]
    return ts,{k:(r,np.sqrt(np.mean((r-(obs-obs[0]))**2)),min(obs+1-r)-max(obs-r)) for k,r in pp.items()}
for lat in [32.1,34.8,39.9]:
    acc=defaultdict(list)
    for s in segments+pairs:
        ts,rs=run(s,lat);d=np.array(s[3])
        for k,(r,err,w) in rs.items():
            variants=[]
            for i in range(len(d)):
                for sign in [-1,1]:
                    dd=d.copy();dd[i]+=sign;variants.append(min(dd+1-r)-max(dd-r))
            acc[k].append((s[0],err,w,max([w]+variants)))
            print(lat,s[0],k,r,err,w,max([w]+variants))
    print(lat,[(k,sum(a[2]>0 for a in aa),sum(a[3]>0 for a in aa),np.sqrt(np.mean([a[1]**2 for a in aa]))) for k,aa in acc.items()])
for host,ss in [('井',segments),('斗',pairs),('斗错列',wrong_pairs)]:
    for k in ['ecl','ra0','ra']:
        a=[]
        for s in ss:
            for t,d in zip(times(s,39.9),s[3]):
                u=pos(t,k)*C/360-d
                if a:u+=C*round((a[0]-u)/C)
                a.append(u)
        print('shared',host,k,max(a)-min(a),1-(max(a)-min(a)))
