# P388 ChatGPT-Web; Python 3, Swiss Ephemeris 2.10.03, scipy
import swisseph as s
from scipy.optimize import brentq
from fractions import Fraction as F
qr=[226,8,10,12,10,8,226,84] # 12,10 missing in QR, Yano reconstruction
wu=[226,8,10,12,10,8,226,F(83)+F(225,335)]
arc=[249,0,-5,-10,-5,0,249,F(105)+F(225,335)]
assert sum(qr)==584 and sum(wu)==sum(arc)
print('periods',sum(qr),sum(wu),float(sum(wu)))
def lon(t,p): return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0][0]
def wrap(x): return (x+180)%360-180
def jd(y,m,d,h): return s.julday(y,m,d,h,s.JUL_CAL)
for y,m,d,h,z,k,old in [(930,10,3,16,7,17,197.79),(1113,1,15,2,9,39,306.9349)]:
    t=jd(y,m,d,h)-z/24
    near=jd(y-8*k,m,d,h)-z/24
    u=brentq(lambda u:wrap(lon(u,s.SUN)-lon(t,s.SUN)),near-5,near+5)
    v=lon(t,s.VENUS)
    print(y,'target',v,'old',old,'matched solar',s.revjul(u,s.JUL_CAL),'k',k)
    for shift in [0,5*k,-5*k]: # shifted whole ephemeris: wrong-interface controls, not QR correction
        p=lon(u+shift,s.VENUS)
        print(shift,p,wrap(p-v),wrap(p-old))
    assert wrap(lon(u,s.VENUS)-v)<0 and wrap(old-v)>0
    for name,p in [('584',584),('8Y/5',8*365.2422/5),('8Y-5/5',(8*365.2422-5)/5),('Wu',583+225/335)]:
        print(name,5*k*(p-583.92))
