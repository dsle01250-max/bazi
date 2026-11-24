# P361 Python core run; saved script not independently rerun.
import swisseph as s
import numpy as np
from scipy.optimize import brentq
s.set_sid_mode(s.SIDM_LAHIRI)
F=s.FLG_MOSEPH
def lon(t,p,flag):return s.calc_ut(float(t),p,flag)[0][0]
def events(start,end,p,flag,width,anchor,step):
    ts=np.arange(start,end+step,step)
    a=np.array([(lon(t,p,flag)-anchor)%360 for t in ts])
    u=np.rad2deg(np.unwrap(np.deg2rad(a)))
    assert np.all(np.diff(u)>0)
    out=[]
    for i in range(len(ts)-1):
        for k in range(int(np.floor(u[i]/width))+1,int(np.floor(u[i+1]/width))+1):
            target=(anchor+k*width)%360
            root=brentq(lambda t:(lon(t,p,flag)-target+180)%360-180,ts[i],ts[i+1],xtol=1e-8)
            out.append((root,k%round(360/width),target))
    return out
W=[7,20,6,10,7,18,16,19,17]
solar=[]; moon=[]
eps=1/86400; yr=365.2422
for y in [1987,2000,2024,2025]:
    a=s.julday(y,1,1,0);b=s.julday(y+1,1,1,0)
    for p,flag,width,anchor,step,rr in [(s.SUN,F,30,315,.5,solar),(s.MOON,F|s.FLG_SIDEREAL,360/27,0,.25,moon)]:
        ev=events(a-35,b+35,p,flag,width,anchor,step)
        for (t0,k0,l0),(t,k,l),(t1,k1,l1) in zip(ev,ev[1:],ev[2:]):
            if not a<=t<b:continue
            left=t-eps; right=t+eps
            assert (int(((lon(left,p,flag)-anchor)%360)/width),int(((lon(right,p,flag)-anchor)%360)/width))==(k0,k)
            d0=t-t0;d1=t1-t
            if p==s.SUN:
                forward=(right+(t1-right)/3*yr)-(left+((t-left)/3+10)*yr)
                reverse=(right+((right-t)/3+10)*yr)-(left+(left-t0)/3*yr)
                rr.append((y,k,d0,d1,forward,reverse))
            else:
                L=W[k0%9];R=W[k%9]
                time0=L*(t-left)/d0;time1=R*(right-t)/d1
                arc0=L*((l-lon(left,p,flag))%360)/width
                arc1=R*((lon(right,p,flag)-l)%360)/width
                dt= (right+(R-time1)*yr)-(left+(time0+R)*yr)
                da= (right+(R-arc1)*yr)-(left+(arc0+R)*yr)
                rr.append((y,k,d0,d1,dt,da,time0*yr,time1*yr))
def stats(a):
    a=np.array(a);return np.mean(abs(a)),np.max(abs(a)),np.min(a),np.max(a)
S=np.array(solar);M=np.array(moon)
print(s.version,len(S),len(M))
print("solar forward reverse days",stats(S[:,4]),stats(S[:,5]))
print("moon same endpoint days",stats(M[:,4]),stats(M[:,5]))
print("moon small residual before/elapsed after minutes",stats(M[:,6]*1440),stats(M[:,7]*1440))
print("solar eps year scale minutes",eps*yr/3*1440)
