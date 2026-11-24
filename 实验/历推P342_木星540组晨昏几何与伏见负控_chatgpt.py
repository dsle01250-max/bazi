# P342 core calculation actually executed; saved consolidation not independently rerun
import numpy as np
import swisseph as s
from scipy.optimize import brentq
Y=365.2425; C=365.2575
def E(q):
    u=q%C; z=min(u%(C/2),C/2-u%(C/2))
    return (1 if u<C/2 else -1)*z*(10897000-25912*z-236*z*z)/1e8
def pos(j,p): return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def angle(x): return (x+180)%360-180
def alt_at_twilight(j,phi,sign,dep):
    ra,dec=s.calc_ut(j,s.SUN,s.FLG_MOSEPH|s.FLG_EQUATORIAL)[0][:2]
    rp,dp=s.calc_ut(j,s.JUPITER,s.FLG_MOSEPH|s.FLG_EQUATORIAL)[0][:2]
    ph,d,d2=np.deg2rad([phi,dec,dp])
    c=(np.sin(np.deg2rad(-dep))-np.sin(ph)*np.sin(d))/(np.cos(ph)*np.cos(d))
    if abs(c)>1:return np.nan
    Hp=-sign*np.arccos(c)+np.deg2rad(ra-rp)
    return np.rad2deg(np.arcsin(np.sin(ph)*np.sin(d2)+np.cos(ph)*np.cos(d2)*np.cos(Hp)))
rows=[]
for k in range(20,40):
    D=k*Y;t=398.88-(D+117.9726)%398.88
    if t>=Y:continue
    q=(D+1899.9481+t)%4331.2964865/11.8582
    j0=2188925.56+D-116.4/360
    root=brentq(lambda j:angle(pos(j0+j,s.JUPITER)-pos(j0+j,s.SUN)),t-25,t+25)
    for sign in [-1,1]:
        u=t+sign*16.86+E(q+sign*2.93)
        phase=(u+sign*91.3106)%Y;x=min(phase,Y-phase)
        delta=x*x/7500*(13/15)/.77
        fixed=brentq(lambda j:angle(pos(j0+j,s.JUPITER)-pos(j0+j,s.SUN))+sign*13*360/C,*sorted([root,root+sign*55]))
        rows.append((k+1281,sign,j0,root,u,u+sign*delta,fixed,delta))
assert len(rows)==36
ar=np.array(rows)
print('fixed control',np.mean(abs(ar[:,4]-ar[:,6])),np.mean(abs(ar[:,5]-ar[:,6])),ar[:,7].min(),ar[:,7].max())
outall={}
for phi in [0,20,34.8,39.9,55]:
    for dep in [6,9,12]:
        out=[]; fail=[]
        for year,sg,j0,r,u,p,f,d in rows:
            fun=lambda x:alt_at_twilight(j0+x,phi,sg,dep)-5
            grid=r+sg*np.arange(71)
            vals=[fun(x) for x in grid]
            roots=[]
            for i in range(70):
                if np.isfinite(vals[i]) and np.isfinite(vals[i+1]) and vals[i]<=0<=vals[i+1]:
                    try:roots.append(brentq(fun,*sorted(grid[i:i+2])))
                    except ValueError:pass
            if not roots:
                fail.append((year,sg));continue
            target=roots[0]
            out.append([year,sg,u-target,p-target,f-target,sg*(target-f),d])
        ar=np.array(out);outall[phi,dep]=ar
        print(phi,dep,len(ar),np.mean(abs(ar[:,2:5]),axis=0),ar[:,5].min(),ar[:,5].max(),sum(ar[:,5]>0),len(fail))
        print('missing',fail)
for phi in [0,20,34.8,39.9,55]:
    ar=outall[phi,6]
    print(phi,'corr',np.corrcoef(ar[:,5],ar[:,6])[0,1],'improved',sum(abs(ar[:,3])<abs(ar[:,2])),'positive',sum(ar[:,5]>0))
    for sg in [-1,1]:
        a=ar[ar[:,1]==sg]
        print(sg,len(a),np.mean(abs(a[:,2:5]),axis=0))
assert sum(len(a) for a in outall.values())==515
