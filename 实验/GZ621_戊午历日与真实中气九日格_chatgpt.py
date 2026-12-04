# GZ621: consolidation of actual Python blocks; not independently CLI-rerun
import swisseph as s
import numpy as np
from scipy.optimize import brentq

def root(y,deg,month,day,cal):
 j=s.julday(y,month,day,12,cal)
 return brentq(lambda t:(s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]-deg+180)%360-180,j-5,j+5)
def phase(t):return (s.calc_ut(t,s.MOON,s.FLG_MOSEPH)[0][0]-s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]+180)%360-180
def moons(t):
 j=np.arange(t-38,t+1,.5)
 return [brentq(phase,a,b) for a,b in zip(j,j[1:]) if phase(a)<0<phase(b) and phase(b)-phase(a)<30]
def civil(t):return int(t+.5+8/24)
for y in range(1018,1700,60):
 cal=s.JUL_CAL if y<1582 else s.GREG_CAL
 h=root(y,195,10,2,cal) if y<1378 else root(y,195,9,30,cal) if cal==s.JUL_CAL else root(y,195,10,8,cal)
 f=root(y,210,10,17,cal) if y<1378 else root(y,210,10,15,cal) if cal==s.JUL_CAL else root(y,210,10,23,cal)
 m=moons(h)[-1]; nm=moons(f)[-1]
 print(y,civil(h)-civil(m)+1,civil(f)-civil(nm)+1,abs(m-nm)<1e-6)
 if y>=1378:
  ds=[civil(root(y,30,4,12 if cal==0 else 20,cal)),civil(root(y,120,7,15 if cal==0 else 23,cal)),civil(f),civil(root(y+1,300,1,12 if cal==0 else 20,cal))]
  err=[sum(min((d-p)%9,(p-d)%9) for d in ds) for p in range(9)]
  print(ds,err,min(err))
 if y==1258:
  w=root(y-1,270,12,14,cal)
  print([civil(t) for t in (m,h,f,w)],[civil(w+n*365.25/24) for n in (19,20)])
