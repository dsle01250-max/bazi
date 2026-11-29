# GZ259 actual Python calculation; deps pyswisseph numpy scipy
import numpy as np, swisseph as swe
from scipy.optimize import brentq
import json
def run():
    start=swe.julday(100,1,1,0,swe.JUL_CAL); end=swe.julday(125,1,1,0,swe.JUL_CAL)
    grid=np.arange(start,end,0.5); flags=swe.FLG_MOSEPH|swe.FLG_SPEED
    def pos(t,p): return swe.calc_ut(float(t),p,flags)[0]
    sun=np.array([pos(t,swe.SUN)[0] for t in grid])
    def summary(v):
        x=np.array(v); return dict(n=len(x),mean=float(x.mean()),min=float(x.min()),max=float(x.max()))
    results={}
    for name,p,thresholds in [('Venus',swe.VENUS,[9,15]),('Mercury',swe.MERCURY,[15,16])]:
        planet=np.array([pos(t,p)[0] for t in grid])
        diff=(planet-sun+180)%360-180
        def d(t): return (pos(t,p)[0]-pos(t,swe.SUN)[0]+180)%360-180
        cross=np.where(diff[:-1]*diff[1:]<0)[0]
        conj=[(brentq(d,grid[i],grid[i+1],xtol=1e-7), 'I' if diff[i]>0 else 'S') for i in cross]
        pairs=[(a[0],b[0],c[0]) for a,b,c in zip(conj,conj[1:],conj[2:]) if (a[1],b[1],c[1])==('I','S','I')]
        rec={'conjunction_count':len(conj),'IS':summary([s-i for i,s,j in pairs]),'SI':summary([j-s for i,s,j in pairs]),'cycle':summary([j-i for i,s,j in pairs]),'ratio':summary([(s-i)/(j-i) for i,s,j in pairs]),'thresholds':{}}
        for deg in thresholds:
            h=deg*360/365.25
            def roots(level):
                idx=np.where((diff[:-1]-level)*(diff[1:]-level)<0)[0]
                return [brentq(lambda t:d(t)-level,grid[i],grid[i+1],xtol=1e-7) for i in idx]
            west=roots(-h); east=roots(h)
            complete=[]
            for i,s,j in pairs:
                if not any(t>j for t in west): continue
                w=[t for t in west if i<t<s]; e=[t for t in east if s<t<j]; nw=[t for t in west if t>j]
                if len(w)==2 and len(e)==2 and nw:
                    mf,ml=w; ef,el=e; nmf=nw[0]
                    complete.append((mf-i,s-ml,ef-s,j-el,ef-mf,nmf-ef,nmf-mf,(ef-mf)/(nmf-mf)))
            rec['thresholds'][str(deg)]={'modern_deg':h,'complete':len(complete),'of':len(pairs),'stats':{k:summary([r[ix] for r in complete]) for ix,k in enumerate(['I_MF','ML_S','S_EF','EL_I','MF_EF','EF_MF','MF_MF','ratio'])}}
        results[name]=rec
    return results
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
