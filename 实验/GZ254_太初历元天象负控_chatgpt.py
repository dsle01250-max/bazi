# GZ254 actually run with pyswisseph 2.10.03 Moshier and scipy
import swisseph as s
from scipy.optimize import brentq
a=s.julday(-104,12,20,0,s.JUL_CAL)
b=s.julday(-104,12,28,0,s.JUL_CAL)
def lon(j,p): return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def ang(x): return (x+180)%360-180
w=brentq(lambda j:ang(lon(j,s.SUN)-270),a,b)
m=brentq(lambda j:ang(lon(j,s.MOON)-lon(j,s.SUN)),a,b)
anchor=s.julday(-104,12,25,0,s.JUL_CAL)
print(w,m,anchor,s.revjul(w,s.JUL_CAL),s.revjul(m,s.JUL_CAL),s.revjul(w+8/24,s.JUL_CAL),s.revjul(m+8/24,s.JUL_CAL),s.version)
