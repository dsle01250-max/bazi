# GZ257, ChatGPT-Web, 2026-11-29
# Executed arithmetic with fractions, and Moshier 2.10.03 geocentric apparent ecliptic longitudes of date.
from fractions import Fraction as F
import swisseph as swe
import numpy as np
from scipy.optimize import brentq
import json
Y3=F(562120,1539); Y4=F(1461,4)
T3=Y3*F(1728,1583); T4=Y4*F(4725,4327)
D3=7308711; D4=17308
vis3=365+F(1828365,D3); visarc3=30+F(1661286,D3)
invis3=33+F(3334737,D3); invisarc3=3+F(1673451,D3)
stage3=[(F(121),F(22)),(F(25),F(0)),(F(84),F(-12)),(24+F(3,D3),F(0)),(111+F(1828362,D3),(111+F(1828362,D3))*2/11)]
f4=16+F(14641,2*D4); a4=2+F(13811,D4)
stage4=[(f4,a4),(F(58),F(11)),(F(58),F(9)),(F(25),F(0)),(F(84),F(-12)),(F(25),F(0)),(F(58),F(9)),(F(58),F(11)),(f4,a4)]
assert sum(t for t,a in stage3)==vis3==Y3
assert sum(a for t,a in stage3)==visarc3
assert vis3+invis3==T3==398+F(5163102,D3)
assert visarc3+invisarc3==T3-Y3==33+F(3333737,D3)
assert sum(t for t,a in stage4)==T4==398+F(14641,D4)
assert sum(a for t,a in stage4)==T4-Y4==33+F(10314,D4)
assert T3/(Y3/12)==13+F(157,1583)
assert T3/F(2392,81)==13+F(15079,30077)
assert T4/F(27759,940)==13+F(41606,82213)
assert F(145,1728)*12==F(145,144)
flag=swe.FLG_MOSEPH|swe.FLG_SPEED
def lon(t,p): return swe.calc_ut(t,p,flag)[0][0]
def vel(t): return swe.calc_ut(t,swe.JUPITER,flag)[0][3]
def rel(t): return (lon(t,swe.JUPITER)-lon(t,swe.SUN)+180)%360-180
def roots(fun,a,b,step=2,maxjump=180):
    ts=np.arange(a,b+step,step)
    out=[]
    for t,u in zip(ts[:-1],ts[1:]):
        x,z=fun(t),fun(u)
        if x*z<0 and abs(x-z)<maxjump: out.append(brentq(fun,t,u,xtol=1e-8))
    return out
start=swe.julday(100,1,1,0,swe.JUL_CAL); end=swe.julday(125,1,1,0,swe.JUL_CAL)
conjs=roots(rel,start,end,2)
rr=[]
for a,b in zip(conjs[:-1],conjs[1:]):
    st=roots(vel,a,b,2)
    assert len(st)==2
    th=13.625*360/365.25
    rise=brentq(lambda t:rel(t)+th,a+0.01,a+45)
    set_=brentq(lambda t:rel(t)-th,b-45,b-0.01)
    delta=(lon(st[1],swe.JUPITER)-lon(st[0],swe.JUPITER)+180)%360-180
    rr.append(dict(startJD=a,endJD=b,period=b-a,first=st[0]-a,second=st[1]-a,retro=st[1]-st[0],arc=delta,visibility=set_-rise,rise=rise-a,set=b-set_))
stats={k:[min(r[k] for r in rr),sum(r[k] for r in rr)/len(rr),max(r[k] for r in rr)] for k in ['period','first','second','retro','arc','visibility','rise','set']}
windows={}
for name,a,p,l1,l2 in [('four',float(f4),116,25,25),('three_symmetric_proxy',float(invis3/2),121,25,24+3/D3)]:
    i=a+p; j=i+l1+84
    windows[name]={'first':[i,i+l1],'second':[j,j+l2],'first_hits':sum(i<=r['first']<=i+l1 for r in rr),'second_hits':sum(j<=r['second']<=j+l2 for r in rr)}
print(json.dumps(dict(version=swe.version,count=len(rr),periods=[float(T3),float(T4)],stats=stats,windows=windows,rows=rr),indent=2))
