import swisseph as swe
from scipy.optimize import brentq
import json
def pos(t,p):
    return swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0]
def root(t,fn):
    return brentq(lambda x:(fn(x)+180)%360-180,t-2,t+2,xtol=1e-9)
base=swe.julday(1810,2,4,0)
lichun=root(base,lambda x:pos(x,swe.SUN)-315)
newmoon=root(base,lambda x:pos(x,swe.MOON)-pos(x,swe.SUN))
rain=root(base+15,lambda x:pos(x,swe.SUN)-330)
print(json.dumps(dict(version=swe.version,base=base,lichun=lichun,newmoon=newmoon,rain=rain,longitude=116.4)))
