# GZ194 actual Python cell core, standalone not run
import swisseph as s, numpy as np
from scipy.optimize import brentq
def calc(t,p): return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0]
def v(t): return calc(t,s.JUPITER)[3]
def elong(t): return (calc(t,s.JUPITER)[0]-calc(t,s.SUN)[0]+180)%360-180
for label,fn in [('station',v),('conj',elong)]:
    out=[]
    for x in np.arange(2280273-40,2280657+40,.5):
        if fn(x)*fn(x+.5)<0:
            r=brentq(fn,x,x+.5,xtol=1e-8)
            if abs(fn(r))<1e-4:out.append((r,r+.5+116.5/360,s.revjul(r,s.JUL_CAL)[:3],v(r)))
    print(label,out)
