# P360 numerical core run in Python; consolidated file not independently rerun.
import swisseph as s
import numpy as np
from scipy.optimize import brentq
s.set_sid_mode(s.SIDM_LAHIRI)
F=s.FLG_MOSEPH
def lon(t,p,flag): return s.calc_ut(float(t),p,flag)[0][0]
def events(start,end,p,flag,width,anchor,step):
    ts=np.arange(start,end+step,step)
    angles=np.array([(lon(t,p,flag)-anchor)%360 for t in ts])
    un=np.rad2deg(np.unwrap(np.deg2rad(angles)))
    assert np.all(np.diff(un)>0)
    out=[]
    for i in range(len(ts)-1):
        for k in range(int(np.floor(un[i]/width))+1,int(np.floor(un[i+1]/width))+1):
            target=(anchor+k*width)%360
            root=brentq(lambda t:(lon(t,p,flag)-target+180)%360-180,ts[i],ts[i+1],xtol=1e-8)
            out.append((root,k%round(360/width),target))
    return out
years=[1987,2000,2024,2025]
w=360/27
W=[7,20,6,10,7,18,16,19,17]
sr=[];mr=[];si=[];mi=[]
for y in years:
    a=s.julday(y,1,1,0); b=s.julday(y+1,1,1,0)
    for p,flag,width,anchor,step,rr,ii in [(s.SUN,F,30,315,.5,sr,si),(s.MOON,F|s.FLG_SIDEREAL,w,0,.25,mr,mi)]:
        ev=events(a-35,b+35,p,flag,width,anchor,step)
        for (t0,k,target),(t1,k1,target1) in zip(ev,ev[1:]):
            if not a<=t0<b: continue
            D=t1-t0
            ii.append((y,k,t0,t1,D))
            for f in np.arange(1,10)/10:
                t=t0+f*D
                g=((lon(t,p,flag)-target)%360)/width
                if p==s.SUN:
                    rr.append((y,k,t,D,f,g,(D/3)*(1-f),10*(1-g),10*(1-f),D*f/3,10*g))
                else:
                    Y=W[k%9]
                    rr.append((y,k,t,D,f,g,Y*(1-f),Y*(1-g),Y))
print(s.version,len(si),len(mi),len(sr),len(mr))
def st(x):
    x=np.array(x);return (float(np.mean(np.abs(x))),float(np.max(np.abs(x))),float(np.mean(x)))
for arr in [si,mi]:
    print(min(x[-1] for x in arr),max(x[-1] for x in arr))
for y in years:
    a=np.array([r for r in sr if r[0]==y]);b=np.array([r for r in mr if r[0]==y])
    print(y,len(a),len(b),'solar fixed',st((a[:,6]-a[:,8])*365.2422),'solar angle',st((a[:,6]-a[:,7])*365.2422),'solar reverse',st((a[:,9]-a[:,10])*365.2422),'moon',st((b[:,6]-b[:,7])*365.2422))
a=np.array(sr);b=np.array(mr)
print("all solar",st((a[:,6]-a[:,8])*365.2422),st((a[:,6]-a[:,7])*365.2422),st((a[:,9]-a[:,10])*365.2422),st((a[:,8]-a[:,7])*365.2422))
err=np.abs(b[:,6]-b[:,7])*365.2422
print("all moon",st((b[:,6]-b[:,7])*365.2422),np.quantile(err,[.5,.9,.95,.99]))
i=np.argmax(err);print("max moon",b[i],s.revjul(b[i,2]))
i=np.argmax(np.abs(a[:,6]-a[:,7]));print("max solar",a[i],s.revjul(a[i,2]))
print("thresholds",[(v,int((err>v).sum()),float((err>v).mean())) for v in [1,7,14,30]])
print("moon per phase",[(f,float(np.mean(err[np.isclose(b[:,4],f)]))) for f in np.arange(1,10)/10])
print("year-scale",[(y,(365.2422-360)*y,(365.25-365.2422)*y) for y in [1,10,20,75,120]])
