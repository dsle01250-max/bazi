import swisseph as swe, numpy as np
from scipy.optimize import brentq
from datetime import datetime,date
print(swe.version)
def jd(d): return swe.julday(d.year,d.month,d.day,d.hour+d.minute/60+d.second/3600)-8/24
def sun(t): return swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
def rt(y,m,d,ang):
    t=jd(datetime(y,m,d))
    return brentq(lambda x:(sun(x)-ang+180)%360-180,t-3,t+3,xtol=1e-9)
roots=[rt(2025,m,d,a) for m,d,a in [(1,5,285),(2,3,315),(3,5,345),(4,4,15),(5,5,45),(6,5,75),(7,7,105),(8,7,135),(9,7,165),(10,8,195),(11,7,225),(12,7,255)]]+[rt(2026,1,5,285)]
lengths=np.diff(roots)
print('roots',[swe.revjul(t+8/24) for t in roots])
print('range',lengths.min(),lengths.max(),lengths.min()/3,lengths.max()/3)
samples=[]
for a,b in zip(roots,roots[1:]):
    for u in (np.arange(96)+.5)/96:
        t=a+(b-a)*u
        for delta in [t-a,b-t]:
            A=delta/3
            samples.append((A,abs(A*365.2422-A*360),abs(A-round(A)),A-np.floor(A)))
v=np.array(samples)
print('grid',len(v),v.min(0),v.max(0),v.mean(0))
r25=roots[1];r26=rt(2026,2,4,315)
for y,r,cny in [(2025,r25,datetime(2025,1,29)),(2026,r26,datetime(2026,2,17))]:
    t0=jd(datetime(y,1,1));t1=jd(datetime(y,3,1))
    ts=t0+np.arange(round((t1-t0)*12))/12
    print(y,swe.revjul(r+8/24),abs(r-jd(cny)),sum((ts>=r)!=(ts>=jd(cny))),len(ts))
age=(np.arange(480)+.5)/4
for rounder in [np.floor,np.rint,np.ceil]:
    counts=0
    for A in v[:,0]:
        def stage(a): return np.where(age<a,-1,np.floor((age-a)/10).astype(int))
        counts+=np.sum(stage(A)!=stage(rounder(A)))
    print(rounder.__name__,counts,len(v)*len(age))
print("60 cycle",sum((q+12*s)%12==q%12 for q in range(60) for s in (-1,1)),sum((q+12*s)%60==q for q in range(60) for s in (-1,1)))
dur=np.array([15,10,11,15,8,7,11,4.5,4.5,4.5,5,5])
print(dur.sum(),np.cumsum(dur))
for day in [date(2025,1,28),date(2025,1,29),date(2025,2,4),date(2025,7,25),date(2025,7,26),date(2026,2,4),date(2026,2,17)]:
    by=1987
    cny=date(2025,1,29) if day.year==2025 else date(2026,2,17)
    lunar_age=day.year-by+1-int(day<cny)
    age=day.year-by-int((day.month,day.day)<(7,26))
    print(day,lunar_age,age)
