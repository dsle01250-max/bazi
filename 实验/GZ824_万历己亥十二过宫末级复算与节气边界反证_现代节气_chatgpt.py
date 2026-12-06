import json
import swisseph as swe
from scipy.optimize import brentq
jd0=swe.julday(1598,12,22,0)
def lon(j):
    x,flag=swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)
    assert flag & swe.FLG_MOSEPH
    return x[0]
def root(target,guess):
    return brentq(lambda x:(lon(x)-target+180)%360-180,guess-4,guess+4,xtol=1e-9)
roots=[root((270+15*k)%360,jd0+365.2422*k/24) for k in range(25)]
print(json.dumps(roots))
