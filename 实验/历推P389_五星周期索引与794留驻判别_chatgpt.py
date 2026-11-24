# P389 ChatGPT-Web | Python 3, Swiss Ephemeris 2.10.03, scipy, numpy
import swisseph as s
from scipy.optimize import brentq
import numpy as np
def jd(y,m,d,h=0):return s.julday(y,m,d,h,s.JUL_CAL)
def lng(t,p=s.SUN):return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0][0]
def speed(t,p):return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0][3]
def w(x):return (x+180)%360-180
def root(y,a):
    near=jd(y,2,7 if a==315 else 22)
    return brentq(lambda t:w(lng(t)-a),near-12,near+12)
periods=(83,79,59,8,33)
def row(y,p):return (y-794)%p+1
assert [row(y,8) for y in (1069,1119,1122)]==[4,6,1]
t0=jd(794,1,1)
ts=np.arange(t0,t0+120)
vroot=next(brentq(lambda t:speed(t,s.VENUS),a,b) for a,b in zip(ts,ts[1:]) if speed(a,s.VENUS)>0>speed(b,s.VENUS))
print('station',s.revjul(vroot,s.JUL_CAL),lng(vroot,s.VENUS))
for a in (315,330):
    t=root(794,a)
    print(a,s.revjul(t,s.JUL_CAL),vroot-t)
    for d in (18,19):
        print(d,s.revjul(t+d,s.JUL_CAL),abs(vroot-t-d),speed(t+d,s.VENUS))
    print('civil days', [int(vroot+z/24+.5)-int(t+z/24+.5)+1 for z in (0,8,9)])
assert max(abs(vroot-root(794,315)-d) for d in (18,19))<min(abs(vroot-root(794,330)-d) for d in (18,19))
def month(L,a):return int((L-a)%360//30)+1
assert sum(month(i+.5,315)!=month(i+.5,330) for i in range(360))==180
def ingress_near(t,a):
    near=t-(lng(t)-a)%360/.9856
    return brentq(lambda u:w(lng(u)-a),near-6,near+6)
for y,m,d,h,z in [(930,10,3,16,7),(1113,1,15,2,9),(1268,8,6,12,9)]:
    t=jd(y,m,d,h)-z/24
    L=lng(t)
    for a in (315,330):
        yy=y-int(t<root(y,a)); mm=month(L,a); B=(a+(mm-1)*30)%360
        u=ingress_near(t,B)
        print(y,L,a,yy,mm,[row(yy,p) for p in periods],s.revjul(u,s.JUL_CAL),t-u,int(t+z/24+.5)-int(u+z/24+.5)+1)
