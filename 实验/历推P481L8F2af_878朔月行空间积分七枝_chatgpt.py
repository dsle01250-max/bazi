# P481L8F2af. Python notebook core executed. Saved CLI not independently run.
import math,json,numpy as np,swisseph as swe
from scipy.optimize import brentq
assert swe.version=="2.10.03"
U=8400; S=40000; Y=3068055*S; P=248057*S; J=2285826512*4; A=23145819*400; N=7070138; DAY=U*S
off=2021279-N*Y//DAY
K=[0]
for r in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]: K.append(K[-1]+Y//24-r*100*S)
C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646]
a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b): return (abs(a)//abs(b))*(1 if a*b>=0 else -1)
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
events=[]
for k in range(N*Y//P,(N+71)*Y//P):
    t=k*P;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm;z=(t+sm+trunc(lm*202,2573))%J
    p=z%(J//2)
    events.append(dict(k=k,j=dt//DAY+off,z=z,dt=dt,t=t,near=min(p,J//2-p)<=(P-J)//2))
assert len(events)==878 and sum(e["near"] for e in events)==151
rates1=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234]
rates2=[1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
period=A/DAY; jperiod=J/DAY; half=period/2
nodes=np.array([*range(14),*(half+np.arange(14)),period])
rate=np.array(rates1+rates2)/84
cumulative=np.r_[0,np.cumsum(np.diff(nodes)*rate)]
def cum(t):
    n=math.floor(t/period);p=t-n*period
    i=min(np.searchsorted(nodes,p,side="right")-1,27)
    return n*cumulative[-1]+cumulative[i]+(p-nodes[i])*rate[i]
def dist(end,z):
    a=(end%A)/DAY
    return cum(a)-cum(a-z/DAY)
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
def diff(t):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0];s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0]
    return (m[0]-s[0]+180)%360-180
for e in events:
    j=e['j'];root=brentq(diff,j-2,j+1,xtol=1e-9)
    e['beta']=swe.calc_ut(root,swe.MOON,swe.FLG_MOSEPH)[0][1]
    e['gc']=root
cross=363+66/84
def lat_sine(p): return math.degrees(math.asin(-math.sin(math.radians(5.145))*math.sin(2*math.pi*p)))
cumtab=[0,187,358,505,620,695,722]; bnd=[193,181,161,133,97,53,1]
def tablat(p,amp):
    p=p%1;x=min(p%0.5,0.5-p%0.5)*24
    i=min(int(x),5);f=x-i
    v=cumtab[i]+bnd[i]*f+(bnd[i+1]-bnd[i])*f*f/2
    return (1 if p>.5 else -1)*v/722*amp
amp=722/120*360/365.256
for e in events:
    z=e["z"]
    for name,end in [('mean',e['t']),('def',e['dt'])]:
        a=(end%A)/DAY;d=dist(end,z);total=cum(a-z/DAY+jperiod)-cum(a-z/DAY)
        e[name+"_raw"]=d/cross
        e[name+"_closed"]=d/total
    e["time"]=z/J
    a=(e['dt']%A)/DAY-z/DAY
    d0=cum(a+jperiod/2)-cum(a);d1=cum(a+jperiod)-cum(a+jperiod/2);d=dist(e['dt'],z)
    e["halfclosed"]=.5*d/d0 if z<=J/2 else .5+.5*(d-d0)/d1
    p=e["def_raw"]%1;angle=p*cross;small=cross/2-90
    h=int(angle>=cross/2);q=angle-h*cross/2
    e["unequal"]=h*.5+(q/small*.25 if q<=small else .25+(q-small)/90*.25)
missj=[int(swe.julday(y,m,d,0,swe.JUL_CAL)+.5) for y,m,d in [(839,6,15),(850,5,15),(857,6,25),(868,5,25),(886,6,6)]]
missks={min(events,key=lambda e:abs(e["j"]-j))["k"] for j in missj}
sel=[e for e in events if e["near"] or e["k"] in missks]
assert len(sel)==156
def metrics(es,key,fn):
    pred=np.array([fn(e[key]) for e in es]);real=np.array([e['beta'] for e in es]);err=pred-real
    return [len(es),float(np.mean(abs(err))),float(np.mean(err)),float(np.max(abs(err))),int(np.sum(pred*real>0))]
keys=["time","mean_raw","mean_closed","def_raw","def_closed","halfclosed","unequal"]
res={}
for key in keys:
    res[key]={'all_sin':metrics(events,key,lat_sine),'global_sin':metrics(sel,key,lat_sine),'all_table':metrics(events,key,lambda p:tablat(p,amp)),'all_norm':metrics(events,key,lambda p:tablat(p,5.145)),'global_norm':metrics(sel,key,lambda p:tablat(p,5.145))}
printed1=[0,12*84+4,24*84+22,36*84+56,49*84+24,62*84+10,75*84+14,88*84+37,101*84+79,115*84+56,129*84+52,143*84+67,158*84+16,172*84+63]
printed2=[187*84+37,202*84+11,216*84+55,230*84+83,245*84+7,258*84+82,272*84+55,286*84+10,299*84+30,312*84+31,325*84+13,337*84+60,350*84+8,362*84+24]
r1=[printed1[i+1]-printed1[i]-rates1[i] for i in range(13)]
r2=[printed2[i+1]-printed2[i]-rates2[i] for i in range(13)]
join=printed2[0]-printed1[-1]-rates1[-1]
whole=[cum((e['dt']%A)/DAY-e['z']/DAY+jperiod)-cum((e['dt']%A)/DAY-e['z']/DAY) for e in events]
halves=[cum((e['dt']%A)/DAY-e['z']/DAY+jperiod/2)-cum((e['dt']%A)/DAY-e['z']/DAY) for e in events]
assert res['time']['all_sin'][4]==877 and abs(res['time']['all_sin'][1]-.09485754712716045)<1e-8
assert abs(res['def_raw']['all_sin'][1]-.254171)<1e-6
print(json.dumps(dict(period=period,jperiod=jperiod,cross=cross,cycle=float(cumulative[-1]),metrics=res,r1=r1,r2=r2,join=join,wholeRange=[float(min(whole)),float(max(whole))],halfRange=[float(min(halves)),float(max(halves))],events=events),ensure_ascii=False,indent=2))
