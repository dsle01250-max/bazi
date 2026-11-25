"""P453 Swiss 2.10.03 modern independent event roots and 19-point normalized shapes.
The executed notebook copied P452 JD and retro D values rounded to 9 decimals.
This standalone packaging uses the same frozen P452 JSON inputs and was not independently run.
"""
import json,sys, numpy as np, swisseph as swe
from scipy.optimize import brentq
rows=json.load(open(sys.argv[1],encoding='utf-8'))['rows']
flags=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
def mp(t):return swe.calc_ut(float(t),swe.MARS,flags)[0]
def sp(t):return swe.calc_ut(float(t),swe.SUN,flags)[0]
def wrap(x):return (x+180)%360-180
def roots(f,a,b,step=1,angular=False):
    xs=np.r_[np.arange(a,b,step),b]; ys=[f(x) for x in xs]
    return [brentq(f,l,r,xtol=1e-8) for l,r,fl,fr in zip(xs[:-1],xs[1:],ys[:-1],ys[1:]) if fl*fr<0 and (not angular or abs(fl-fr)<180)]
modern=[]
for row in rows:
    a,b=row['cnStart'],row['cnNext']
    sr=roots(lambda t:mp(t)[3],a,b)
    op=roots(lambda t:wrap(mp(t)[0]-sp(t)[0]-180),a,b,2,True)
    assert len(sr)==2 and len(op)==1 and sr[0]<op[0]<sr[1]
    l,r=sr
    modern.append([l,r,op[0],-wrap(mp(r)[0]-mp(l)[0])])
m=np.array(modern)
print('n',len(m),'duration',np.mean(m[:,1]-m[:,0]),'arc',np.mean(m[:,3]),'corr',np.corrcoef(m[:,1]-m[:,0],m[:,3])[0,1])
d=np.array([r['D'][4:6] for r in rows])
a=8+473/760-(d-31);u=np.arange(1,20)/20
truth=np.array([[-wrap(mp(l+(r-l)*x)[0]-mp(l)[0])/arc for x in u] for l,r,o,arc in m])
def profiles(D,A,mode):
    out=[]
    for ds,aa in zip(D,A):
        t=u*sum(ds); j=t>=ds[0]; h=np.where(j,(t-ds[0])/ds[1],t/ds[0]); b=np.where(j,aa[0],0)
        if mode=='linear': p=h
        elif mode=='nominal':
            s=np.where(j,-5/(6*760),5/(6*760))
            p=h+s*ds[j.astype(int)]**2*(h*h-h)/(2*aa[j.astype(int)])
        elif mode=='zero_outer':p=np.where(j,2*h-h*h,h*h)
        out.append((b+aa[j.astype(int)]*p)/sum(aa))
    return np.array(out)
for n,D in [('P452',d),('flip',62-d),('freeze',np.full_like(d,31))]:
    print(n,{mode:float(np.mean(abs(profiles(D,a,mode)-truth))) for mode in ('linear','nominal','zero_outer')})
print('modern uniform/triangle/smoothstep',*[float(np.mean(abs(truth-x))) for x in [u,np.where(u<=.5,2*u*u,1-2*(1-u)**2),3*u*u-2*u**3]])
