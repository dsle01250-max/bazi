# P390 ChatGPT-Web; Python 3, Swiss Ephemeris 2.10.03, numpy, scipy
import swisseph as s
import numpy as np
from scipy.optimize import brentq
def jd(y,m,d,h=0):return s.julday(y,m,d,h,s.JUL_CAL)
def pos(t,p):return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0]
def wrap(x):return (x+180)%360-180
def rev(t):return s.revjul(t,s.JUL_CAL)
t0=jd(794,1,1)
a,b=[brentq(lambda t:wrap(pos(t,s.SUN)[0]-l),t0+20,t0+65) for l in (315,330)]
print(s.version,rev(a),rev(b))
def alt(t,p,lon,lat):
    x=pos(t,p)
    return s.azalt(t,s.ECL2HOR,(lon,lat,0),0,10,x[:3])[1]
def sep(t,p):
    x,y=pos(t,p),pos(t,s.SUN)
    l,b1,l2,b2=np.deg2rad([x[0],x[1],y[0],y[1]])
    return np.rad2deg(np.arccos(np.clip(np.sin(b1)*np.sin(b2)+np.cos(b1)*np.cos(b2)*np.cos(l-l2),-1,1)))
sites=[(108.94,34.26),(135.77,35.01)]
for q in [a,b]:
    c=brentq(lambda t:wrap(pos(t,s.SUN)[0]-(pos(q,s.SUN)[0]+30)%360),q+25,q+35)
    ts=np.linspace(q,c,121,endpoint=False)
    print("month",rev(q),rev(c),[(s.get_planet_name(p),min(pos(t,p)[3] for t in ts),max(pos(t,p)[3] for t in ts)) for p in [s.JUPITER,s.SATURN]])
for p,d,morn in [(s.MARS,29,True),(s.MERCURY,22,False)]:
    for q in [a,b]:
        for off in [d-1,d]:
            t=q+off
            print(s.get_planet_name(p),rev(q),off,rev(t),"sep",sep(t,p),"signed",wrap(pos(t,p)[0]-pos(t,s.SUN)[0]))
            for lon,lat in sites:
                base=np.floor(t+lon/360+.5)-.5-lon/360
                hh=(2,8) if morn else (16,23)
                vals=[]
                for dep in [6,9,12]:
                    tw=brentq(lambda x:alt(x,s.SUN,lon,lat)+dep,base+hh[0]/24,base+hh[1]/24)
                    vals.append(round(alt(tw,p,lon,lat),3))
                print(lon,lat,vals)
for p,morn in [(s.MARS,True),(s.MERCURY,False)]:
    for lon,lat in sites:
        rec=[]
        for j in range(int(jd(794,1,20)+.5),int(jd(794,3,21)+.5)):
            base=j-.5-lon/360
            hh=(2,8) if morn else (16,23)
            tw=brentq(lambda x:alt(x,s.SUN,lon,lat)+6,base+hh[0]/24,base+hh[1]/24)
            rec.append((j,alt(tw,p,lon,lat)))
        print(s.get_planet_name(p),lon,[(thr,next(((rev(j)[1:3],round(v,2)) for j,v in rec if v>=thr),None)) for thr in [3,5,8,10]])
