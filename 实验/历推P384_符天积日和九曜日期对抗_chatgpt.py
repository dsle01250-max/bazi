# P384 | ChatGPT-Web | no historical coordinate fitting
import swisseph as s
from scipy.optimize import brentq
import numpy as np
def jd(y,m,d,h=0): return s.julday(y,m,d,h,s.JUL_CAL)
def lon(t,p): return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0][0]
def jdate(j): return s.revjul(j,s.JUL_CAL)[:3]
for e in [1962169,1962171]:
    for inc in [True,False]:
        for n in [165428,212105,222245]:
            j=e+n-int(inc)
            print(e,inc,n,j,jdate(j),(j+49)%60,j%7)
assert 1962169+212105-1==2174273
assert ((2174273+49)%60,2174273%7)==(42,3)
assert ((2127596+49)%60,2127596%7)==(45,2)
start=jd(660,2,14)
rain=brentq(lambda t:lon(t,s.SUN)-330,start,start+5)
new=brentq(lambda t:(lon(t,s.MOON)-lon(t,s.SUN)+180)%360-180,start,start+5)
for t in [rain,new]:
    print(t,[s.revjul(t+z/24,s.JUL_CAL) for z in [0,8,9]])
assert int(rain+8/24+.5)==int(new+8/24+.5)==1962169
print('hours',24*(new-rain))
obs=np.array([302.64,245.08,103.79,153.96,342.28,307.33,321.38,.97,181.16])
ps=[s.SUN,s.MOON,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY,s.MEAN_NODE,s.MEAN_APOG]
for day in range(14,19):
    v=np.array([lon(jd(1113,1,day,2)-9/24,p) for p in ps])
    residual=(v-obs+180)%360-180
    print(day,v,residual,np.mean(abs(residual)),np.mean(abs(residual[:7])))
