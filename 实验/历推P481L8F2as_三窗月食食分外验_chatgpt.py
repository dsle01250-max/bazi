# P481L8F2as: core executed in Python notebook, assembled CLI not separately executed.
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
def mag(d,H,T,s):
    return F(15) if d<=T else min(F(15),max(F(0),(H-d)/s))
def stat(w):
    es=events(w);cat=catalog(es)
    ix=[min(range(len(es)),key=lambda i:abs(es[i][1]-e[0])) for e in cat]
    assert len(set(ix))==len(ix) and max(abs(es[i][1]-e[0]) for i,e in zip(ix,cat))<2
    obs=np.zeros(len(es));true=np.zeros(len(es),dtype=bool);total=true.copy();pen=true.copy()
    for i,(t,flag,m) in zip(ix,cat):
        obs[i]=max(0,min(1,m))
        true[i]=bool(flag&(swe.ECL_TOTAL|swe.ECL_PARTIAL))
        total[i]=bool(flag&swe.ECL_TOTAL)
        pen[i]=bool(flag&swe.ECL_PENUMBRAL)
    d=[e[2] for e in es]; H=F(97371744,10000)
    pred=np.array([float(mag(x,H,2147,506)/15) for x in d])
    pred0=np.array([x<=H for x in d]);ptotal=np.array([x<=2147 for x in d])
    old=np.array([float(mag(x*F(38,105),F(35239339,10000),779,183)/15) for x in d])
    def confusion(a,b):return [int(sum(a&b)),int(sum(a&~b)),int(sum(~a&b)),int(sum(~a&~b))]
    def mae(a,b,mask):return float(np.mean(abs(a[mask]-b[mask])))
    both=pred0&true;union=pred0|true
    return dict(w=w,n=len(es),catalog=len(cat),pen=int(sum(pen)),umb=int(sum(true)),total=int(sum(total)),pred=int(sum(pred0)),pred_total=int(sum(ptotal)),conf=confusion(pred0,true),total_conf=confusion(ptotal,total),mae_all=mae(pred,obs,np.ones(len(es),bool)),mae_union=mae(pred,obs,union),mae_both=mae(pred,obs,both),mae_true=mae(pred,obs,true),old_diff=float(np.max(abs(old-pred))),old_mae=mae(old,obs,union),mean_time_diff_min=float(np.mean([abs(es[i][1]-e[0])*1440 for i,e in zip(ix,cat)])),false_positive_pen=int(sum(pred0&pen)),max_time_diff_min=max(abs(es[i][1]-e[0])*1440 for i,e in zip(ix,cat)),cases=[(es[i][0],float(d[i]),float(pred[i]),float(obs[i]),int(true[i]),int(pen[i])) for i in np.where(pred0!=true)[0]])
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
res=[stat(w) for w in [-1,0,1]]
for H,T,s in [(F(35239339,10000),779,183),(F(97371744,10000),2147,506)]:
    assert mag(F(0),H,T,s)==15 and mag(H,H,T,s)==0
    assert all(mag(H-s*(F(k)+F(1,2)),H,T,s)==F(k)+F(1,2) for k in range(15))
assert [r["conf"] for r in res]==[[108,43,0,727],[106,45,0,727],[108,44,0,726]]
print(json.dumps(res,indent=2))
