# P481L8F2ad. Python core executed, saved CLI NOT_RUN.
# python script.py ancient-audit.json
import sys,json,math,statistics as st
import numpy as np
import swisseph as swe
from scipy.optimize import brentq,minimize_scalar
assert swe.version=="2.10.03"
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
lon=113+8/60+44/3600
geo=(lon,34+23/60+52/3600,0)
inputs=json.load(open(sys.argv[1],encoding="utf-8"))["rows"]
def pos(t,flag):
    return swe.calc_ut(t,swe.MOON,flag)[0],swe.calc_ut(t,swe.SUN,flag)[0]
def diff(t,flag):
    m,s=pos(t,flag)
    return (m[0]-s[0]+180)%360-180
def roots(fn,a,b,step=.025):
    ts=np.linspace(a,b,math.ceil((b-a)/step)+1)
    v=[fn(t) for t in ts]
    return [brentq(fn,x,y,xtol=1e-9) for x,y,p,q in zip(ts,ts[1:],v,v[1:]) if p*q<=0 and abs(p-q)<180]
def sep(t,flag):
    m,s=pos(t,flag)
    a,b,c,d=map(math.radians,[m[0],m[1],s[0],s[1]])
    return math.degrees(math.acos(max(-1,min(1,math.sin(b)*math.sin(d)+math.cos(b)*math.cos(d)*math.cos(a-c)))))
out=[]
for j,u,p,x,side,phase,y,M,g in inputs:
    f=swe.FLG_MOSEPH
    g0=roots(lambda t:diff(t,f),j-2,j+1)
    assert len(g0)==1
    gc=g0[0]
    swe.set_topo(*geo)
    ft=f|swe.FLG_TOPOCTR
    tc=roots(lambda t:diff(t,ft),gc-.65,gc+.65)
    assert len(tc)==1
    tc=tc[0]
    grid=np.linspace(gc-.5,gc+.5,145)
    idx=int(np.argmin([sep(t,ft) for t in grid]))
    assert 0<idx<len(grid)-1
    mn=minimize_scalar(lambda t:sep(tc+t,ft),bounds=(grid[idx-1]-tc,grid[idx+1]-tc),method="bounded",options={"xatol":1e-10})
    sc=tc+mn.x
    beta=pos(gc,f)[0][1]
    db=(pos(gc+.005,f)[0][1]-pos(gc-.005,f)[0][1])/.01
    old=j+u/100-lon/360
    peak=j+p/100-lon/360
    mx=None
    if g:
        fl,t,a=swe.sol_eclipse_when_loc(j-1.5,geo,f)
        assert abs(t[0]-gc)<1
        mx=t[0]
    out.append(dict(j=j,truth=g,side=side,phase=phase,beta=beta,db=db,geoUT=gc,topoUT=tc,minUT=float(sc),swissUT=mx,oldGeo=(old-gc)*1440,oldPeakTopo=(peak-tc)*1440,oldPeakMin=(peak-sc)*1440,geoToTopo=(tc-gc)*1440,topoToMin=(sc-tc)*1440,ancShift=(peak-old)*1440,oldPeakSwiss=(peak-mx)*1440 if mx else None))
assert len(out)==37
print(json.dumps(out,ensure_ascii=False,indent=2))
