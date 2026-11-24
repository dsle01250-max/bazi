# P391 ChatGPT-Web | Python 3, Swiss Ephemeris 2.10.03, numpy, scipy
import swisseph as s
import numpy as np
from scipy.optimize import brentq
def jd(y,m,d,h=0):return s.julday(y,m,d,h,s.JUL_CAL)
def wrap(x,c=360):return (np.asarray(x)+c/2)%c-c/2
def polar(ra,eps):
    a,e=np.deg2rad(ra),np.deg2rad(eps)
    return np.rad2deg(np.arctan2(np.sin(a)/np.cos(e),np.cos(a)))%360
C=365+328/1340
ra=np.array([356.35,12.54,23.87,39.53,49.99,67.41,67.79,77.64,110.49,113.36,127.10,133.45,150.46,168.78,185.76,197.53,206.53,222.07,227.52,233.22,252.34,262.64,288.17,295.46,306.89,315.90,331.36,348.09])
pol=np.array([356.01,13.64,25.78,42.00,52.43,69.13,69.49,78.65,108.90,111.59,124.72,130.96,148.27,167.79,186.28,199.02,208.58,224.57,230.00,235.59,253.74,263.25,286.74,293.57,304.52,313.40,329.21,347.04])
eps=s.calc_ut(jd(800,1,1),s.ECL_NUT)[0][1]
err=wrap(polar(ra,eps)-pol)
print('28',eps,np.mean(abs(err)),max(abs(err)))
assert max(abs(err))<.01
def coords(t,p):
    f=s.FLG_MOSEPH|s.FLG_SPEED
    l,b,*_=s.calc_ut(t,p,f)[0]
    a=s.calc_ut(t,p,f|s.FLG_EQUATORIAL)[0][0]
    e=s.calc_ut(t,s.ECL_NUT)[0][0]
    q=polar(a,e)
    return l,b,a,q,q*C/360
ps=[s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY]
tab=np.array([[143.23,143.72,146.1],[308.74,309.03,311.5],[47.66,48.20,45.7],[4.19,1.53,1.4],[329.98,330.64,332.7]])
v=np.array([coords(jd(794,2,14),p) for p in ps])
print('794',v, 'table errors',v[:,[0,3,4]]-tab,'internal scale',tab[:,1]*C/360-tab[:,2])
def lng(t,p):return s.calc_ut(t,p,s.FLG_MOSEPH|s.FLG_SPEED)[0][0]
a,b=[brentq(lambda t:float(wrap(lng(t,s.SUN)-l)),jd(794,1,20),jd(794,3,1)) for l in (315,330)]
for p,d,old in [(s.MARS,29,327.0),(s.MARS,29,331.97),(s.VENUS,19,4.9),(s.MERCURY,22,360.1)]:
    for q in (a,b):
        print(s.get_planet_name(p),old,s.revjul(q,s.JUL_CAL),[(off,coords(q+off,p)[4],wrap(coords(q+off,p)[4]-old,C)) for off in (d-1,d)])
p9=[s.SUN,s.MOON,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY,s.MEAN_NODE,s.MEAN_APOG]
old1268=np.array([139.5,91,146.5,71.8,107.8,175.2,136.4,232.3,30.3])
old1113=np.array([302.64,245.08,103.79,153.96,342.28,307.33,321.38,.97,181.16])
for y,mo,d,h,old in [(1113,1,15,2,old1113),(1268,8,6,22,old1268)]:
    t=jd(y,mo,d,h)-9/24
    l=np.array([lng(t,p) for p in p9]);res=wrap(old-l)
    print(y,t,l,res,np.mean(abs(res)), 'K desc err',wrap(old[-1]-(l[-2]+180)), 'K apog err',res[-1])
    if y==1268:
        for h in (21,23):
            t1=jd(y,mo,d,h)-9/24
            print(h,[round(float(wrap(old[i]-lng(t1,p9[i]))),4) for i in range(9)])
assert 1962169+222245-1==int(jd(1268,8,6,12))==2184413
