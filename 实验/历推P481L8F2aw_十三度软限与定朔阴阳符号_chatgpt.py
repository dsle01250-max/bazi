# P481L8F2aw: notebook core actually executed; assembled CLI not independently run.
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
def events(w,q=2):
    es=[]
    for k in range((N+71*w)*Y//P,(N+71*(w+1))*Y//P):
        t=k*P+q*P//4;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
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
        cat.append((t,flag));t+=2
    return cat

from scipy.optimize import brentq
def test(w):
    es=events(w);cat=catalog(es)
    ix=[min(range(len(es)),key=lambda i:abs(es[i][1]-e[0])) for e in cat]
    assert len(set(ix))==len(ix) and max(abs(es[i][1]-e[0]) for i,e in zip(ix,cat))<2
    flag=np.zeros(len(es),int)
    for i,(t,flg) in zip(ix,cat):flag[i]=flg
    umb=(flag&(swe.ECL_TOTAL|swe.ECL_PARTIAL))!=0
    pen=(flag&swe.ECL_PENUMBRAL)!=0
    d=np.array([float(e[2]) for e in es]);H=9737.1744
    def conf(pred):return [int(sum(pred&umb)),int(sum(pred&~umb)),int(sum(~pred&umb)),int(sum(pred&pen))]
    gate=d<=H;Q=365+(2153+299/300)/8400
    rules={"original":gate,"xuan13":gate&(d*11/7303<13),"dayan13_same_input":gate&(d*38/105*11/2643<13),"phase13_modern_deg":gate&(360*d/(J/S)<13),"phase13_ancient_deg":gate&(Q*d/(J/S)<13)}
    return dict(w=w,n=len(es),catalog=len(cat),results={k:conf(v) for k,v in rules.items()},excluded={k:int(sum(gate&~v)) for k,v in rules.items()},d_range_excluded=[float(min(d[gate&~rules["xuan13"]])),float(max(d[gate&~rules["xuan13"]]))])
def dif(t):return (swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]+180)%360-180
def signed(z):
    h=z//(J//2);p=z%(J//2);after=p<=J//4
    return int(h),bool(after),F(p if after else J//2-p,S)
def signs(w):
    es=events(w,0);cnt=np.zeros((2,2),int);cang=np.zeros((2,2),int);sign_ok=0;sign_gate=0
    for k,t,d,z in es:
        h,after,dd=signed(z);assert d==dd
        cnt[h,int(after)]+=1
        gate=d<=F("9737.1744");cang[h,int(after)]+=gate
        root=brentq(dif,t-2,t+2,xtol=1e-9)
        beta=swe.calc_ut(root,swe.MOON,swe.FLG_MOSEPH)[0][1]
        match=(beta>0)==bool(h)
        sign_ok+=match;sign_gate+=match and gate
    return dict(w=w,all=cnt.tolist(),symmetric_gate=cang.tolist(),sign_ok=sign_ok,sign_gate=sign_gate,gate=int(cang.sum()))
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
res=[test(w) for w in [-1,0,1]]
sr=[signs(w) for w in [-1,0,1]]
a=F(343,20*4369);b=F(202,20*2573)
assert [x["results"]["original"] for x in res]==[[108,43,0,43],[106,45,0,45],[108,44,0,44]]
assert [x["sign_ok"] for x in sr]==[876,877,876]
print(json.dumps(dict(soft_limit=res,signs=sr,coefficient=[str(a),str(b),str(b-a),float((b/a-1)*10**6)],threshold=[str(F(13*7303,11)),str(F(13*2643,11)*F(105,38))]),indent=2))
