# 现代对照，非原生古历；pyswisseph 2.10.03
import swisseph as swe
from scipy.optimize import brentq
jd=swe.julday(1094,2,16,3.5,swe.JUL_CAL)
def mars(t): return swe.calc_ut(t,swe.MARS,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
print(swe.version,jd)
for d in [-1,0,1]:
 for h in [-2,0,2]:
  p=mars(jd+d+h/24); print(d,h,p[0],p[3])
for i in range(-180,181):
 a,b=jd+i,jd+i+1
 f,g=mars(a)[0]-90,mars(b)[0]-90
 if f*g<0 and abs(f-g)<5:
  t=brentq(lambda t:mars(t)[0]-90,a,b); print(t,t-jd,swe.revjul(t,swe.JUL_CAL))
