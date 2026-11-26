# P481L8F2au: actual Python notebook blocks, assembled CLI not independently executed.
import swisseph as swe
import numpy as np
from fractions import Fraction as F
import json, math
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

r1=[830,726,606,471,337,202,53,-82,-224,-366,-509,-643,-748,-646]
r2=[830,726,598,464,329,195,53,-82,-225,-366,-501,-628,-740,-646]
def rate(t):
    p=t%A;side=int(p>=A//2);q=p-side*(A//2);i=min(13,q//DAY)
    v=(r1,r2)[side][i]
    if i==6 and q>=A//4:v=-7
    return v*(-1 if side else 1)
def baseK(m,d):return 20*m/15+.5*(d<=1435)+.5*(d<=712)
def stats(e):
    return [float(np.mean(abs(e))),float(np.mean(e)),float(np.sqrt(np.mean(e*e))),float(np.max(abs(e)))]
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
out=[]
for w in [-1,0,1]:
    es=events(w);cat=catalog(es)
    ix=[min(range(len(es)),key=lambda i:abs(es[i][1]-e[0])) for e in cat]
    assert len(set(ix))==len(ix) and max(abs(es[i][1]-e[0]) for i,e in zip(ix,cat))<2
    rec=[]
    for i,(t,flag,m,ts) in zip(ix,cat):
        if not flag&(swe.ECL_TOTAL|swe.ECL_PARTIAL):continue
        k,anc,d,mean,dt=es[i];d=float(d)
        M=min(15,max(0,(9737.1744-d)/506))
        if d<=2147:M=15
        v=rate(mean)/U
        k0=baseK(M,d);obs=(ts[3]-ts[2])*1440
        ko=baseK(15*np.clip(m,0,1),d)
        rec.append([d,M,v,k0,obs,(anc-t)*1440,ko,(ts[2]-t)*1440,(ts[3]-t)*1440,flag,(ts[7]-ts[6])*1440,rate(dt)/U])
    a=np.array(rec);d,M,v,k0,obs,center,ko,begin,end,flag,pen,vs=a.T
    preds={'raw':k0*14.4,'corrected_mean':k0*(1+v)*14.4,'reverse':k0*(1-v)*14.4,'oracle_mag':ko*(1+v)*14.4,'sqrt_proxy':(21*14.4)*np.sqrt(np.clip(M/15,0,1))*(1+v),'corrected_dt':k0*(1+vs)*14.4}
    b=np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(np.radians(360*d/(J/S)))))
    speed=360/(P/DAY);edge=.955182475
    chord=2*np.sqrt(np.maximum(0,edge*edge-b*b))/speed*1440
    data=dict(window=w,n=len(a),all_hope=len(es),catalog=len(cat),pred_eligible=sum(e[2]<=F('9737.1744') for e in es),observed_range=[float(obs.min()),float(obs.mean()),float(obs.max())],corrected_range=[float(preds['corrected_mean'].min()),float(preds['corrected_mean'].mean()),float(preds['corrected_mean'].max())],metrics={k:stats(x-obs) for k,x in preds.items()},center=stats(center),contacts={k:[stats(center-x/2-begin),stats(center+x/2-end)] for k,x in preds.items()},asym=stats(begin+end),rate_diff=int(sum(v!=vs)),total=int(sum(flag.astype(int)&swe.ECL_TOTAL!=0)),pen_duration_range=[float(pen.min()),float(pen.mean()),float(pen.max())],pen_compare=stats(preds['corrected_dt']-pen),fixed_chord=stats(chord-obs),chord_miss=int(sum(b>edge)))
    out.append(data)
assert [x['n'] for x in out]==[108,106,108]
assert [x['catalog'] for x in out]==[167,161,161]
assert [x['pred_eligible'] for x in out]==[151,151,152]
print(json.dumps(out,indent=2))
