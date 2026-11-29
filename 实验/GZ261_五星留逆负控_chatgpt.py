import swisseph as swe, numpy as np
from scipy.optimize import brentq
import json
def run_gz261():
    t0=swe.julday(100,1,1,0,swe.JUL_CAL); t1=swe.julday(125,1,1,0,swe.JUL_CAL)
    ts=np.arange(t0,t1,1.)
    flags=swe.FLG_MOSEPH|swe.FLG_SPEED
    def calc(t,p): return swe.calc_ut(float(t),p,flags)[0]
    sun=np.array([calc(t,swe.SUN)[0] for t in ts])
    res={}
    for name,p in [('Mercury',swe.MERCURY),('Venus',swe.VENUS),('Mars',swe.MARS),('Jupiter',swe.JUPITER),('Saturn',swe.SATURN)]:
        a=np.array([calc(t,p) for t in ts]); dif=(a[:,0]-sun+180)%360-180; d=abs(dif); v=a[:,3]; retro=v<0; st=abs(v)<=.01
        sign_diff=(np.floor(a[:,0]/30).astype(int)-np.floor(sun/30).astype(int))%12
        def measure(pred,truth):
            return dict(pred=int(pred.sum()),truth=int(truth.sum()),tp=int((pred&truth).sum()),fp=int((pred&~truth).sum()),fn=int((~pred&truth).sum()))
        def vel(t): return calc(t,p)[3]
        roots=[brentq(vel,ts[i],ts[i+1],xtol=1e-7) for i in np.flatnonzero(v[:-1]*v[1:]<0)]
        sd=[abs((calc(t,p)[0]-calc(t,swe.SUN)[0]+180)%360-180) for t in roots]
        res[name]=dict(n=len(ts),max_elong=float(d.max()),station_n=len(sd),station_min=float(min(sd)),station_max=float(max(sd)),station_within_5deg_trine=int(sum(abs(x-120)<=5 for x in sd)),whole_sign_trine=measure(np.isin(sign_diff,[4,8]),st),whole_sign_opposition=measure(sign_diff==6,retro),angle_trine=measure(abs(d-120)<=5,st),angle_opposition=measure(d>=175,retro))
    return res
print(json.dumps(run_gz261(),ensure_ascii=False,indent=2))
