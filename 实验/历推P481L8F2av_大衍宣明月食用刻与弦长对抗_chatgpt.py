# P481L8F2av: Python notebook core actually executed; assembled CLI not separately executed.
import swisseph as swe
import numpy as np
from fractions import Fraction as F
import json
assert swe.version=="2.10.03"
U=8400; S=40000; Y=3068055*S; P=248057*S; J=2285826512*4; A=23145819*400; N=7070138; DAY=U*S
off=2021279-N*Y//DAY
K=[0]
for r in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]: K.append(K[-1]+Y//24-r*100*S)
C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b): return abs(a)//abs(b)*(1 if a*b>=0 else -1)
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
mt=sorted(mt+[(A,0)])
solar=list(zip(K,[v*S for v in C]))
lon=113+8/60+44/3600
def events(w):
    es=[]
    for k in range((N+71*w)*Y//P,(N+71*(w+1))*Y//P):
        t=k*P+P//2;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J; p=z%(J//2)
        d=F(min(p,J//2-p),S)
        es.append((k,dt/DAY+off-.5-lon/360,d,t,dt))
    return es
def catalog(es):
    t=es[0][1]-3; end=es[-1][1]+3; cat=[]
    while True:
        flag,ts=swe.lun_eclipse_when(t,swe.FLG_MOSEPH,0)
        t=ts[0]
        if t>end:break
        fl,attr=swe.lun_eclipse_how(t,(0,0,0),swe.FLG_MOSEPH)
        cat.append((t,flag,attr[0],ts));t+=2
    return cat

Q=365+(2153+299/300)/8400
AU=149597870.7; RE=6378.137; RM=1737.4; RS=695700
flags=swe.FLG_MOSEPH|swe.FLG_TRUEPOS|swe.FLG_NONUT|swe.FLG_XYZ|swe.FLG_SPEED
def geom(t):
    moon=np.array(swe.calc_ut(float(t),swe.MOON,flags)[0])
    sun=np.array(swe.calc_ut(float(t),swe.SUN,flags)[0])
    def unit_der(x):
        r=x[:3];v=x[3:];n=np.linalg.norm(r);u=r/n
        return u,(v-u*np.dot(u,v))/n,n*AU
    mu,mv,dm=unit_der(moon);su,sv,ds=unit_der(sun)
    b=np.degrees(np.arccos(np.clip(-np.dot(mu,su),-1,1)))
    vel=np.degrees(np.linalg.norm(mv+sv))
    pm=np.degrees(np.arcsin(RE/dm));ps=np.degrees(np.arcsin(RE/ds))
    ss=np.degrees(np.arcsin(RS/ds));rm=np.degrees(np.arcsin(RM/dm))
    return b,1.01*pm-ss+ps+rm,vel
R=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234,1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
def ancient_vel(dt):
    return (np.array(R)[np.minimum(27,((dt.astype(np.int64)%A)//DAY).astype(int))]/84)*360/Q-360/(Y/DAY)
def chord(b,r,v):return 2880*np.sqrt(np.maximum(0,r*r-b*b))/v
def stats(a,obs):
    e=a-obs
    return [float(np.mean(abs(e))),float(np.mean(e)),float(np.max(abs(e))),int(np.sum(a==0))]
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
out=[]
for w in [-1,0,1]:
    es=events(w);cat=catalog(es)
    ix=[min(range(len(es)),key=lambda i:abs(es[i][1]-e[0])) for e in cat]
    rec=[(*es[i],t,m,ts[2],ts[3],flag) for i,(t,flag,m,ts) in zip(ix,cat) if flag&(swe.ECL_TOTAL|swe.ECL_PARTIAL)]
    a=np.array(rec,dtype=float)
    k,anc,d,mean,dt,t,m,u1,u4,flag=a.T
    obs=(u4-u1)*1440
    d0=d*38/105
    md=np.where(d0<=779,15,np.clip((3523.9339-d0)/183,0,15))
    mx=np.where(d<=2147,15,np.clip((9737.1744-d)/506,0,15))
    kd=lambda x,ten_high:x+np.where(x<=5,3,np.where(x<10 if ten_high else x<=10,4,5))+.5*(d0<=520)+.5*(d0<=260)
    kx=20*mx/15+.5*(d<=1435)+.5*(d<=712)
    b=np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(np.radians(360*d/(J/S)))))
    r0=.955182475;v0=360/(P/DAY);ra=1.3589832970144342
    va=ancient_vel(dt)
    b1,r1,v1=np.array([geom(x) for x in anc]).T
    b2,r2,v2=np.array([geom(x) for x in t]).T
    preds={'xuan_raw':kx*14.4,'dayan_cont':kd(md,False)*14.4,'dayan_floor':kd(np.floor(md),False)*14.4,'dayan_nearest':kd(np.floor(md+.5),False)*14.4,'dayan_floor_10high':kd(np.floor(md),True)*14.4,'old_radius_mean_speed':chord(b,ra,v0),'fixed_mean_speed':chord(b,r0,v0),'fixed_ancient_speed':chord(b,r0,va),'variable_radius_ancient_speed':chord(b,r1,va),'variable_radius_modern_speed':chord(b,r1,v1),'oracle_at_max':chord(b2,r2,v2)}
    rr={n:stats(v,obs) for n,v in preds.items()}
    rr['n']=len(obs);rr['old_diff_mae']=float(np.mean(abs(preds['dayan_cont']-preds['xuan_raw'])));rr['old_diff_max']=float(np.max(abs(preds['dayan_cont']-preds['xuan_raw'])));rr['half_threshold_diffs']=[int(sum((d0<=520)!=(d<=1435))),int(sum((d0<=260)!=(d<=712)))];rr['vel_range']=[float(va.min()),float(va.max())]
    rr['n_hope']=len(es);rr['n_catalog']=len(cat)
    out.append(rr)
assert [x['n'] for x in out]==[108,106,108]
assert [x['n_catalog'] for x in out]==[167,161,161]
print(json.dumps(out,indent=2))
