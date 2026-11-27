# ChatGPT-Web, GZ123, 2026-11-28. E1 conditional counterexamples.
# Gregorian calendar, fixed UTC+8, tropical apparent geocentric Moshier.
# JDN+49 inherited (not independently anchored); day boundary 0 or 23.
# For ASC use fixed 35N 110E; civil time is not historical local solar time.
import swisseph as swe
import numpy as np
from scipy.optimize import brentq
from math import floor
Y=365.2425
FLAG=swe.FLG_MOSEPH
def lon(t,p=swe.SUN):return swe.calc_ut(t,p,FLAG)[0][0]
def wrap(x):return (x+180)%360-180
def root(l,c):return brentq(lambda t:wrap(lon(t)-l),c-8,c+8,xtol=1e-8)
def pillars(t,rule=0):
    local=t+8/24
    j=floor(local+.5)
    yr,mo,da,hr=swe.revjul(local)
    h=floor((hr+1)/2)%12
    if rule==23 and hr>=23:j+=1
    m=floor((lon(t)-315)%360/30)
    y=(yr-1984-(mo<=2 and 270<lon(t)<315))%60
    b=(m+2)%12;s=(2*(y%10)+2+m)%10
    mp=next(i for i in range(60) if i%10==s and i%12==b)
    d=(j+49)%60
    hs=(2*(d%10)+h)%10
    hp=next(i for i in range(60) if i%10==hs and i%12==h)
    return y,mp,d,hp
def genyear(y):
    w=root(270,swe.julday(y-1,12,22,12))
    return w,[root((270+30*k)%360,w+k*Y/12) for k in range(12)]
def pair(t):
    hour=(t+8/24+.5)%1*24
    dt=min(10/1440,min(abs(hour-e) for e in [0,24]+list(range(1,24,2)))/48)
    return t-dt,t+dt,dt
def g(t):return (10-floor(lon(t)/30))%12
def asc(t):return swe.houses_ex(t,35,110,b'P')[1][0]
def asc_diff(a,b):return abs(wrap(asc(b)-asc(a)))
def stats(a):return np.vstack([np.min(a,axis=0),np.median(a,axis=0),np.max(a,axis=0)])
def stamp(t):
    y,m,d,h=swe.revjul(t+8/24)
    sec=round(h*3600)
    return f'{y:04d}-{m:02d}-{d:02d} {sec//3600:02d}:{sec%3600//60:02d}:{sec%60:02d}'
def jdloc(y,m,d,h=6):return swe.julday(y,m,d,h-8)
def days(y):
    a=jdloc(y,1,1);b=jdloc(y+1,1,1)
    return [a+i for i in range(round(b-a))]
def matchyears(y):
    A={pillars(t):t for t in days(y)}
    B={pillars(t):t for t in days(y+60)}
    assert len(A)==len(days(y)) and len(B)==len(days(y+60))
    return [(t,B[k],k) for k,t in A.items() if k in B]
ps=[swe.SUN,swe.MOON,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN,swe.MEAN_NODE]
if __name__=='__main__':
    print('Swiss',swe.version)
    for y in [1600,1966,2026]:
        w,ts=genyear(y)
        pairs=[pair(t)[:2] for t in ts]
        flags=[(pillars(a)==pillars(b),g(a)!=g(b),pillars(a,23)==pillars(b,23)) for a,b in pairs]
        print('D',y,np.sum(flags,axis=0),stats([asc_diff(a,b) for a,b in pairs]).ravel(),sum(floor(asc(a)/30)!=floor(asc(b)/30) for a,b in pairs))
        for a,b in pairs:print(stamp(a),stamp(b),pillars(a),pillars(b),lon(a),lon(b),g(a),g(b),asc(a),asc(b))
    D=np.array([8.237709,5.362337,4.921030,7.030738,9.318675,9.886904,9.077712,8.418363,9.376648,11.770983,13.071199,11.670783])
    w,ts=genyear(1600);H=w+np.arange(12)*Y/12+D
    def pflat(t):
        k=floor((t-w+Y/24)/(Y/12))
        m=(k+10)%12
        y=35 if t<w+3*Y/24 else 36
        b=(m+2)%12;s=(2*(y%10)+2+m)%10
        return y,next(i for i in range(60) if i%10==s and i%12==b),*pillars(t)[2:]
    def branchh(t):return (2-np.searchsorted(H,t,side='right'))%12
    for t in H:
        a,b,_=pair(t)
        print('H',stamp(a),stamp(b),pillars(a)==pillars(b),pflat(a)==pflat(b),g(a)==g(b),branchh(a),branchh(b),pillars(a),lon(a),lon(b))
    for y in [1600,1966]:
        matches=matchyears(y)
        delta=np.array([[abs(wrap(lon(b,p)-lon(a,p))) for p in ps] for a,b,k in matches])
        print('60Y',y,len(matches),np.unique([b-a for a,b,k in matches],return_counts=True),stats(delta))
        print('same solar palace',sum(g(a)==g(b) for a,b,k in matches),'all seven <1deg',sum(np.all(row[:7]<1) for row in delta))
        print('ASC',stats([asc_diff(a,b) for a,b,k in matches]).ravel(),sum(floor(asc(a)/30)!=floor(asc(b)/30) for a,b,k in matches))
        a,b,k=matches[0]
        print('first',stamp(a),stamp(b),k,[(lon(a,p),lon(b,p),abs(wrap(lon(b,p)-lon(a,p)))) for p in ps])
        for a,b,k in matches:print('pair',stamp(a),stamp(b),k,[lon(a,p) for p in ps],[lon(b,p) for p in ps],asc(a),asc(b))
