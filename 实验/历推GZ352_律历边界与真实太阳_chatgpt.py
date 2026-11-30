# GZ352, Python / pyswisseph 2.10.03 Moshier, scipy/numpy
from fractions import Fraction as F
from collections import Counter
import swisseph as swe
from scipy.optimize import brentq
import numpy as np
C=[34,27,34,27,34,27,27,34,27,34,27,28]
S=[F(j,12)+F(k,12*c) for j,c in enumerate(C) for k in range(c)]
for n in [5,6,12,24,60,72,360]:
    m=Counter((x*n)%1 for x in S)
    print(n,m[0],max(m.values()),len(m),sum(v==max(m.values()) for v in m.values()))
print('shift 1/24',[(n,len(set(S)&{(F(k,n)+F(1,24))%1 for k in range(n)})) for n in [5,6,12,24,60,72,360]])
print('six qi shift 1/12',len(set(S)&{(F(1,12)+F(k,6))%1 for k in range(6)}))
def lon(t): return swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
def diff(t,a): return (lon(t)-a+180)%360-180
def run(y):
    t=swe.julday(y-1,12,21,12,swe.GREG_CAL)
    a=brentq(lambda x:diff(x,270),t-7,t+7,xtol=1e-8)
    def grid(n):
        return np.array([a]+[brentq(lambda x:diff(x,(270+360*k/n)%360),a+365.25*k/n-7,a+365.25*k/n+7,xtol=1e-8) for k in range(1,n+1)])
    g=grid(72); b=g[::6]; Y=b[-1]-b[0]
    r=np.array([b[j]+(b[j+1]-b[j])*k/c for j,c in enumerate(C) for k in range(c)])
    p=np.array([a+Y*float(s) for s in S])
    q=grid(360)[:-1]
    nearest=np.array([min(abs(r-v)) for v in g[:-1]])
    return dict(year=y,year_days=Y,month_min=min(np.diff(b)),month_max=max(np.diff(b)),law_hours_min=24*min((b[j+1]-b[j])/c for j,c in enumerate(C)),law_hours_max=24*max((b[j+1]-b[j])/c for j,c in enumerate(C)),max_vs_equal_time=float(max(abs(r-p))),max_boundary_drift=float(max(abs(b-(a+np.arange(13)*Y/12)))),max_vs_uniform_angle_same_index=float(max(abs(r-q))),actual_72_near_1min=int(sum(nearest<1/1440)),actual_72_near_1h=int(sum(nearest<1/24)),actual_72_max_nearest=float(max(nearest)))
for y in [1000,1500,2025]: print(run(y))
