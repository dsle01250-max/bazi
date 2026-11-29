# GZ270. Python 3, pyswisseph 2.10.03, scipy. Modern Lahiri proxy, not historical coordinates.
import swisseph as s
from scipy.optimize import brentq
s.set_sid_mode(s.SIDM_LAHIRI)
def moon(j,side=False):
    return s.calc_ut(j,s.MOON,s.FLG_MOSEPH|(s.FLG_SIDEREAL if side else 0))[0][0]
for h in [0,6,12,18,24]:
    jd=s.julday(926,7,14,h-9,s.JUL_CAL)
    print(h,jd,moon(jd),moon(jd,True),int(moon(jd,True)/(360/27)))
r=brentq(lambda h:moon(s.julday(926,7,14,h-9,s.JUL_CAL),True)-120,6,12)
print("cross",r)
for day in (14,15):
    jd=s.julday(1113,1,day,2-9,s.JUL_CAL)
    print(day,jd,moon(jd),moon(jd,True),int(moon(jd,True)/(360/27)))
