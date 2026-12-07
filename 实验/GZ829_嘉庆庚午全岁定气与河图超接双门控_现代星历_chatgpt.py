import swisseph as swe
from scipy.optimize import brentq
import json
base=2382182.5
def sun(t): return swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
old=[2382182.908885043,2382197.755150429]
roots=old+[brentq(lambda x: (sun(x)-(315+15*k)%360+180)%360-180,base+365.2422*k/24-4,base+365.2422*k/24+4,xtol=1e-9) for k in range(2,25)]
print(swe.version, json.dumps(roots))
