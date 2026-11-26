# P481L8F2at: core actually run in Python notebook; assembled CLI not separately run.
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
        es.append((k,dt/DAY+off-.5-lon/360,d,z))
    return es
def catalog(es):
    t=es[0][1]-3; end=es[-1][1]+3; cat=[]
    while True:
        flag,ts=swe.lun_eclipse_when(t,swe.FLG_MOSEPH,0)
        t=ts[0]
        if t>end:break
        fl,attr=swe.lun_eclipse_how(t,(0,0,0),swe.FLG_MOSEPH)
        cat.append((t,flag,attr[0]));t+=2
    return cat

from math import asin, acos, degrees
AU=149597870.7; RE=6378.137; RM=1737.4; RS=695700
H=9737.1744; T=2147; s=506
Q=365+(2153+299/300)/8400
flags=swe.FLG_MOSEPH|swe.FLG_TRUEPOS|swe.FLG_NONUT|swe.FLG_XYZ
def geom(t):
    m=np.array(swe.calc_ut(t,swe.MOON,flags)[0][:3])
    su=np.array(swe.calc_ut(t,swe.SUN,flags)[0][:3])
    Dm=np.linalg.norm(m)*AU; Ds=np.linalg.norm(su)*AU
    b=degrees(acos(np.clip(-np.dot(m,su)/np.linalg.norm(m)/np.linalg.norm(su),-1,1)))
    pm=degrees(asin(RE/Dm)); ps=degrees(asin(RE/Ds)); ss=degrees(asin(RS/Ds)); r=degrees(asin(RM/Dm))
    return b,1.01*pm-ss+ps,1.01*pm+ss+ps,r
def phase(d):return np.asarray(d)*360*S/J
def beta(d):return np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(np.radians(phase(d)))))
def beta_alt(d):return np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(np.radians(np.asarray(d)*11/7303*360/Q))))
def nominal():
    pm=degrees(asin(RE/384400)); ps=degrees(asin(RE/AU)); ss=degrees(asin(RS/AU)); r=degrees(asin(RM/384400))
    return 1.01*pm-ss+ps,1.01*pm+ss+ps,r
ru0,rp0,r0=nominal()
def cf(a,b):return [int(np.sum(a&b)),int(np.sum(a&~b)),int(np.sum(~a&b))]
def mae(x):return float(np.mean(abs(x)))
def stat(w):
    es=events(w); cat=catalog(es)
    ix=[min(range(len(es)),key=lambda i:abs(es[i][1]-e[0])) for e in cat]
    assert len(set(ix))==len(ix) and max(abs(es[i][1]-e[0]) for i,e in zip(ix,cat))<2
    d=np.array([float(e[2]) for e in es]); flag=np.zeros(len(es),int); obs=np.zeros(len(es))
    for i,(_,flg,ma) in zip(ix,cat):flag[i]=flg;obs[i]=np.clip(ma,0,1)
    um=(flag&(swe.ECL_TOTAL|swe.ECL_PARTIAL))!=0; tot=(flag&swe.ECL_TOTAL)!=0; anyec=flag!=0
    b=beta(d); common=(d<=H)|um
    def metrics(pred,pt,pp,mag):
        return dict(umb=cf(pred,um),total=cf(pt,tot),any=cf(pp,anyec),mae_union=mae(mag[pred|um]-obs[pred|um]),mae_umb=mae(mag[um]-obs[um]),mae_common=mae(mag[common]-obs[common]))
    old=metrics(d<=H,d<=T,d<=H,np.clip((H-d)/(s*15),0,1))
    g=np.array([geom(e[1]) for e in es]);_,ru,rp,r=g.T
    branches={}
    for name,rru,rrp,rr in [('fixed',ru0,rp0,r0),('variable_at_ancient_time',ru,rp,r)]:
        branches[name]=metrics(b<=rru+rr,b<=rru-rr,b<=rrp+rr,np.clip((rru+rr-b)/(2*rr),0,1))
    ge=np.array([geom(t) for t,_,_ in cat]);be,rue,rpe,re=ge.T
    de=d[ix];oe=obs[ix];ue=um[ix];te=tot[ix]
    db=np.degrees(np.arcsin(np.sin(np.radians(be))/np.sin(np.radians(5.145))))/(360*S/J)
    oracle=dict(umb=cf(db<=H,ue),total=cf(db<=T,te),mae_catalog=mae(np.clip((H-db)/(506*15),0,1)-oe))
    diag=dict(n=len(cat),axis_mae=mae(beta(de)-be),axis_bias=float(np.mean(beta(de)-be)),alt_axis_mae=mae(beta_alt(de)-be),modern_geom_mae=mae(np.clip((rue+re-be)/(2*re),0,1)-oe),oracle=oracle)
    return dict(w=w,n=len(es),old=old,**branches,diagnostic=diag),ge
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
res=[]; gs=[]
for w in [-1,0,1]:
    a,b=stat(w);res.append(a);gs.append(b)
assert [x['old']['umb'] for x in res]==[[108,43,0],[106,45,0],[108,44,0]]
assert [x['diagnostic']['n'] for x in res]==[167,161,161]
b,ru,rp,r=np.vstack(gs).T
def ranges(x):return list(map(float,[x.min(),x.mean(),x.max()]))
thresholds=dict(phase=[float(phase(T)),float(phase(H))],axis=[float(beta(T)),float(beta(H))],alt_axis=[float(beta_alt(T)),float(beta_alt(H))],nominal=[ru0,rp0,r0],effective_moon=float((beta(H)-beta(T))/2),effective_umbra=float((beta(H)+beta(T))/2))
print(json.dumps(dict(thresholds=thresholds,ranges={k:ranges(v) for k,v in [('r',r),('ru',ru),('rp',rp),('total',ru-r),('umb',ru+r),('pen',rp+r)]},results=res),indent=2))
