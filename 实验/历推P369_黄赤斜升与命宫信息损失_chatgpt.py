import swisseph as swe, numpy as np, collections
from math import *
def err(a,b):return abs((a-b+180)%360-180)
def asc_geom(theta,phi,eps):
    t,p,e=map(radians,(theta,phi,eps))
    return degrees(atan2(cos(t),-sin(t)*cos(e)-tan(p)*sin(e)))%360
def ra(s,e):
    s,e=map(radians,(s,e))
    return degrees(atan2(sin(s)*cos(e),cos(s)))%360
def oa(s,p,e):
    s,p,e=map(radians,(s,p,e))
    delta=asin(sin(s)*sin(e))
    return degrees(atan2(sin(s)*cos(e),cos(s))-asin(tan(p)*tan(delta)))%360
def stats(v):
    return round(float(np.mean([x[0] for x in v])),8),round(max(x[0] for x in v),8),sum(x[1] for x in v)
def run():
    out={}
    for p in [0,20,40,55]:
        data=collections.defaultdict(list); states=collections.defaultdict(set); closure=[]
        for month in range(1,13):
            jd=swe.julday(2025,month,5,0)-120/360
            for k in range(96):
                u=(k+.5)/4;t=jd+u/24
                a=swe.houses_ex(t,p,120,b'P')[1][0]
                e=swe.calc_ut(t,swe.ECL_NUT)[0][0]
                theta=(swe.sidtime(t)*15+120)%360
                s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
                sr=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
                v=u+24*swe.time_equ(t); h=floor((v+1)/2)%12
                H=15*(v-12); H0=30*h-180
                s0=30*floor(s/30)+15
                closure.append(err(theta,(oa(a,p,e)-90)%360))
                models={'geom':asc_geom(theta,p,e),'solarRA_LAT':asc_geom(sr+H,p,e),'solarLon_LAT':asc_geom(ra(s,e)+H,p,e),'no_lat':asc_geom(sr+H,0,e),'sun_mid':asc_geom(ra(s0,e)+H,p,e),'hour_mid':asc_geom(sr+H0,p,e),'both_mid':asc_geom(ra(s0,e)+H0,p,e),'uniform':(s+15*(v-6))%360,'yuan':((int(s//30)+h-3)%12)*30+15}
                for name,b in models.items():
                    data[name].append((err(a,b),int(a//30)==int(b//30)))
                states[(int(s//30),h)].add(int(a//30))
        out[p]={n:stats(v) for n,v in data.items()}
        out[p]['oa_residual']=max(closure)
        out[p]['ambiguous']=(len(states),sum(len(v)>1 for v in states.values()),max(map(len,states.values())))
    return out
def synthetic():
    e=23.4392911;out={}
    for p in [0,20,40,55]:
        d=collections.defaultdict(list);groups=collections.defaultdict(collections.Counter)
        for s in np.arange(.5,360,1):
            for h in range(12):
                for off in [-.875,-.625,-.375,-.125,.125,.375,.625,.875]:
                    H=30*h-180+15*off
                    a=asc_geom(ra(s,e)+H,p,e)
                    key=(int(s//30),h);groups[key][int(a//30)]+=1
                    sm=30*key[0]+15
                    models={'sun_mid':asc_geom(ra(sm,e)+H,p,e),'hour_mid':asc_geom(ra(s,e)+30*h-180,p,e),'both_mid':asc_geom(ra(sm,e)+30*h-180,p,e),'yuan':((key[0]+h-3)%12)*30+15}
                    for n,b in models.items():d[n].append((err(a,b),int(a//30)==int(b//30)))
        bounds=[(oa(i*30,p,e)-90)%360 for i in range(12)]
        lengths=[(bounds[(i+1)%12]-bounds[i])%360*4 for i in range(12)]
        out[p]={'n':sum(sum(v.values()) for v in groups.values()),'ambiguous':sum(len(v)>1 for v in groups.values()),'max_states':max(map(len,groups.values())),'oracle':sum(max(v.values()) for v in groups.values()),'duration':(min(lengths),max(lengths)), 'models':{n:stats(v) for n,v in d.items()}}
    return out
if __name__=='__main__':
    print(swe.version,run(),synthetic())
