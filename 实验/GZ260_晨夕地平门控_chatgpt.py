# GZ260 actual Python experiment; pyswisseph 2.10.03, numpy, scipy
import math,json
import numpy as np, swisseph as swe
from scipy.optimize import brentq
def run():
    start=swe.julday(100,1,1,0,swe.JUL_CAL); end=swe.julday(125,1,1,0,swe.JUL_CAL)
    flags=swe.FLG_MOSEPH|swe.FLG_SPEED; eqflags=flags|swe.FLG_EQUATORIAL
    def pos(t,p,f=flags): return swe.calc_ut(float(t),p,f)[0]
    def delta(t,p): return (pos(t,p)[0]-pos(t,swe.SUN)[0]+180)%360-180
    grid=np.arange(start,end,.5)
    sun=np.array([pos(t,swe.SUN)[0] for t in grid])
    data={}
    for name,p in [('Mercury',swe.MERCURY),('Venus',swe.VENUS)]:
        diff=(np.array([pos(t,p)[0] for t in grid])-sun+180)%360-180
        ii=np.where(diff[:-1]*diff[1:]<0)[0]
        conj=[(brentq(lambda t:delta(t,p),grid[i],grid[i+1],xtol=1e-7),'I' if diff[i]>0 else 'S') for i in ii]
        pairs=[(a[0],b[0],a[1]) for a,b in zip(conj,conj[1:])]
        data[name]=(p,pairs)
    def alt(t,p,lat,lon):
        ra,dec,*_=pos(t,p,eqflags)
        H=math.radians((swe.sidtime(t)*15+lon-ra+180)%360-180); D=math.radians(dec); L=math.radians(lat)
        return math.degrees(math.asin(math.sin(L)*math.sin(D)+math.cos(L)*math.cos(D)*math.cos(H)))
    result={}
    days=np.arange(start+.5,end-.5,1)
    for label,lat,lon in [('Equator',0,44.4),('Babylon',32.55,44.4),('HighLat',45,44.4),('Changan',34.26,108.94)]:
        rec={}
        noon=days-lon/360
        for hsun in [-6,-12]:
            ts={}
            for kind,a,b in [('I',-.5,0),('S',0,.5)]:
                ts[kind]=np.array([brentq(lambda t:alt(t,swe.SUN,lat,lon)-hsun,n+a,n+b,xtol=1e-7) for n in noon])
            for name,(p,pairs) in data.items():
                heights={kind:np.array([alt(t,p,lat,lon) for t in times]) for kind,times in ts.items()}
                maxima={kind:[] for kind in ts}
                for a,b,kind in pairs:
                    times=ts[kind]; mask=(times>a)&(times<b)
                    if mask.any():
                        ind=np.where(mask)[0]; j=ind[np.argmax(heights[kind][ind])]
                        maxima[kind].append((float(heights[kind][j]),float(pos((a+b)/2,swe.SUN)[0])))
                for hp in [3,5,10]:
                    key=f'{name}|sun{hsun}|planet{hp}'
                    rec[key]={kind:{'n':len(x),'omitted':sum(m<hp for m,s in x),'minmax':round(min(m for m,s in x),3),'omitted_solar_longitudes':[round(s,2) for m,s in x if m<hp]} for kind,x in maxima.items()}
        result[label]=rec
    return result
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
