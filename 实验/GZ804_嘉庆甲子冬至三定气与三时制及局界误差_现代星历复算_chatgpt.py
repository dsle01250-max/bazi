# GZ804 modern ephemeris, actually executed Swiss Ephemeris 2.10.03
import swisseph as s
from scipy.optimize import brentq
print(s.version)
for y,m,d,l in [(1796,12,21,270),(1797,1,5,285),(1797,1,19,300)]:
    j=s.julday(y,m,d)
    root=brentq(lambda j:(s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]-l+180)%360-180,j-2,j+2,xtol=1e-10)
    print(l,root,s.revjul(root),s.calc_ut(root,s.SUN,s.FLG_MOSEPH),s.time_equ(root)*86400)
