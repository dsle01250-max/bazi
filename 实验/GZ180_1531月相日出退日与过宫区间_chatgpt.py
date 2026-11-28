# GZ180 archival standalone script constructed from actually executed Python cells.
# The cells ran with Swiss 2.10.03 Moshier; this standalone file itself was not run.
import swisseph as swe
from scipy.optimize import brentq
import math
LON=116.5
D=[1,8,15,23,1,8,15,23,1,7,14]
S=[2280273]*4+[2280303]*4+[2280333]*3
def elong(j):
    return (swe.calc_ut(j,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0])%360
def roots(a,b):
    rr=[]
    j=a
    while j<b:
        for k in (0,90,180,270):
            w=lambda t:(elong(t)-k+180)%360-180
            if w(j)<0<=w(j+.25) and w(j+.25)-w(j)<10:
                rr.append((k,brentq(w,j,j+.25,xtol=1e-9)))
        j+=.25
    return rr
R=roots(2280270,2280358)[:11]
assert [k for k,t in R]==[0,90,180,270]*2+[0,90,180]
interval=[]
for (k,t),d,s in zip(R,D,S):
    lo=(s+d-1-.5-(t+LON/360))*24
    interval.append((lo,lo+24))
print('common shift hours',max(a for a,b in interval),min(b for a,b in interval))
print('non-new only',max(a for i,(a,b) in enumerate(interval) if i%4),min(b for i,(a,b) in enumerate(interval) if i%4))
for lat in (39.9,32.1):
    scores=[0,0]
    for (k,t),d,s in zip(R,D,S):
        day=math.floor(t+LON/360+.5)
        midnight=day-.5-LON/360
        rise=swe.rise_trans(midnight,swe.SUN,swe.CALC_RISE,(LON,lat,0),0,15,swe.FLG_MOSEPH)[1][0]
        p=day-s+1
        q=p-(k!=0 and t<=rise)
        scores[0]+=p==d;scores[1]+=q==d
        print(lat,k,t,d,p,q,(t-rise)*1440)
    print('scores',lat,scores)
events=[(S[0],d,i) for d,i in [(1,0),(4,1),(6,2),(8,3),(10,4),(12,5),(14,6)]]+[(S[4],d,i) for d,i in [(1,1),(3,2),(6,3),(8,4),(10,5),(12,6),(14,7)]]
def coord(t,kind):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0]
    if kind=='ecliptic':return m[0]
    if kind=='ra_true':return swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][0]
    e=swe.calc_ut(t,swe.ECL_NUT,swe.FLG_MOSEPH)[0][0]
    return math.degrees(math.atan2(math.sin(math.radians(m[0]))*math.cos(math.radians(e)),math.cos(math.radians(m[0]))))%360
for margin in (0,10,15,30):
    for kind in ('ecliptic','ra_zero','ra_true'):
        ints=[]
        for s,d,i in events:
            t=s+d-1-.5-LON/360
            l,r=t-margin/1440,t+1+margin/1440
            a=(coord(l,kind)-i*30)%360
            b=a+(coord(r,kind)-coord(l,kind))%360
            if ints:
                adj=360*round((ints[0][0]-a)/360);a+=adj;b+=adj
            ints.append((a,b))
        lo,hi=max(a for a,b in ints),min(b for a,b in ints)
        print(margin,kind,lo,hi,hi-lo)
