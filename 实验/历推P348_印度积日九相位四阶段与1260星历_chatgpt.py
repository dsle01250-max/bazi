# P348 numerical core executed in Python; this consolidated script not independently rerun.
import math
import numpy as np
import swisseph as s
T=1577917828
R={'Sun':4320000,'Mercury':17937060,'Venus':7022376,'Mars':2296832,'Jupiter':364220,'Saturn':146568,'Moon':57753336,'apsis':488203,'node':-232238}
def dms(z,d,m,sec=0):return z*30+d+m/60+sec/3600
def mean(k,n,adj=0):return (360*((n*(R[k]+adj))%T)/T+{'apsis':90,'node':180}.get(k,0))%360
j0=s.julday(-3101,2,18,0,s.JUL_CAL)
N=s.julday(1860,1,1,0,s.GREG_CAL)-j0
assert N==1811945
ref=[dms(*x) for x in [(8,17,48,7),(4,15,13,8),(10,21,8,59),(5,24,17,36),(2,26,0,7),(3,20,11,12),(11,15,23,24),(10,9,42,26),(9,24,26,4)]]
print('mean residual arcsec',[(k,(mean(k,N)-v)*3600) for k,v in zip(R,ref)])
aps={'Mercury':(dms(7,10,19,12),368),'Venus':(dms(2,19,39),535),'Mars':(dms(4,9,57,36),204),'Jupiter':(dms(5,21,0),900),'Saturn':(dms(7,26,36,36),39)}
P={'Mercury':(30,28,133,132),'Venus':(12,11,262,260),'Mars':(75,72,235,232),'Jupiter':(33,32,70,72),'Saturn':(49,48,39,40)}
def angle(x):return (x+180)%360-180
def solve(p,n,adj=0):
    inner=p in ['Mercury','Venus']
    x=mean('Sun' if inner else p,n,0 if inner else adj)
    u=mean(p if inner else 'Sun',n,adj if inner else 0)
    w=(aps[p][0]+360*n*aps[p][1]/(1000*T))%360
    me,mo,se,so=P[p]
    def rad(a,b,z):return (a+(b-a)*abs(math.sin(z)))/360
    def M(x):
        a=math.radians(w-x)
        return math.degrees(math.asin(rad(me,mo,a)*math.sin(a)))
    def S(x):
        a=math.radians(u-x);r=rad(se,so,a)
        return math.degrees(math.atan2(r*math.sin(a),1+r*math.cos(a)))
    d1=S(x);x1=x+d1/2;d2=M(x1);x2=x1+d2/2;d3=M(x2);x3=x+d3;d4=S(x3)
    return np.array([x,u,w,d1,d2,d3,d4,(x3+d4)%360])
n=N+(10*3600+11*60+19)/86400
refs={'Mercury':[-21-12/60,-2-7/60,-2-2/60,-21-20/60,dms(7,24,51)],'Venus':[26+7/60,22/60,23/60,25+59/60,dms(9,14,35)],'Mars':[31+1/60,-10-2/60,-9-30/60,33+44/60,dms(6,18,45)],'Jupiter':[1+53/60,5+5/60,5+4/60,3+5/60,dms(3,4,11)],'Saturn':[3+40/60,6+20/60,6+33/60,4+17/60,dms(4,1,2)]}
for p in P:
    a=solve(p,n)
    print(p,a,'residual arcmin',60*(a[3:]-refs[p]))
s.set_sid_mode(s.SIDM_LAHIRI)
sids={'Mercury':s.MERCURY,'Venus':s.VENUS,'Mars':s.MARS,'Jupiter':s.JUPITER,'Saturn':s.SATURN}
adj={'Mercury':-16,'Venus':-12,'Mars':0,'Jupiter':-8,'Saturn':12}
epoch=j0-(5*3600+3*60+8)/86400
jds=[s.julday(y,m,15,12,s.JUL_CAL) for y in range(1000,1501,25) for m in range(1,13)]
assert len(jds)==252
for p,k in sids.items():
    a=[];b=[]
    for jd in jds:
        true=s.calc_ut(jd,k,s.FLG_MOSEPH|s.FLG_SIDEREAL)[0][0]
        a.append(angle(solve(p,jd-epoch)[-1]-true))
        b.append(angle(solve(p,jd-epoch,adj[p])[-1]-true))
    print(p,len(a),[(np.mean(np.abs(z)),max(np.abs(z)),np.mean(z)) for z in [a,b]])
