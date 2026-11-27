# GZ118: actual Swiss Ephemeris Moshier computation, conditional comparison
import numpy as np, swisseph as swe
from scipy.optimize import brentq
D=np.array([7,9,10,9,9,10,12,13,12,8,5,5],float)
def sun(j): return swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
def wrap(x): return (x+180)%360-180
def calc(y,ds=D):
    t0=swe.julday(y,3,20,0)
    ts=np.array([brentq(lambda t:wrap(sun(t)-30*i),t0+i*365.2422/12-6,t0+i*365.2422/12+6) for i in range(12)])
    offsets=np.array([wrap(sun(t+d)-i*30) for i,(t,d) in enumerate(zip(ts,ds))])
    widths=30+np.roll(offsets,-1)-offsets
    rmse=np.sqrt(np.mean((offsets-offsets.mean())**2))
    loo=np.array([offsets[i]-np.delete(offsets,i).mean() for i in range(12)])
    return ts,offsets,widths,rmse,np.sqrt(np.mean(loo**2))
print(swe.version)
for y in [1300,1600,2026]:
    ts,a,w,r,l=calc(y)
    print(y,np.round(a,4),np.round(w,4),"mean",a.mean(),"RMSE",r,"range",np.ptp(a),"loo",l,"mismatch days",D.sum(),"rate",(a/D).min(),(a/D).max())
    assert np.isclose(w.sum(),360)
d2=D.copy();d2[10]=6
print("variant",calc(1600,d2)[1:],"dmean",d2.mean())
g54=np.array([5.322526,2.214320,1.362590,4.809985,6.727197,6.922845,6.842658,2.069724,0.720436,3.428253,6.976483,6.724882])
g=np.roll(g54,-3); diff=D-g
print("g54 aligned",g,"diff",diff,"mean",diff.mean(),"rmse after shift",np.std(diff),"range",np.ptp(diff))
print("mismatch fraction",D.sum()/365.2422)
ts=calc(1600)[0]
for half in [.5,1]:
    lo=np.array([wrap(sun(t+d-half)-i*30) for i,(t,d) in enumerate(zip(ts,D))])
    hi=np.array([wrap(sun(t+d+half)-i*30) for i,(t,d) in enumerate(zip(ts,D))])
    print("allow",half,"maxlo",lo.max(),"minhi",hi.min(),"gap",lo.max()-hi.min())
    assert lo.max()>hi.min()
